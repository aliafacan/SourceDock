using System.ComponentModel;
using System.Text.Json;

namespace SourceDock.WindowsForms.Backend;

public enum WingetOutputFormat
{
    Table,
    Json
}

public sealed record WingetCommandResult(
    bool IsSuccess,
    int ExitCode,
    string StandardOutput,
    string StandardError,
    IReadOnlyList<WingetPackage> Packages)
{
    public string ErrorMessage => string.IsNullOrWhiteSpace(StandardError)
        ? $"winget işlemi {ExitCode} koduyla başarısız oldu."
        : StandardError.Trim();
}

public sealed record WingetPackage(
    string? Name,
    string? Id,
    string? Version,
    string? AvailableVersion,
    string? Source);

public interface IWingetService
{
    Task<WingetCommandResult> SearchAsync(string query, WingetOutputFormat format = WingetOutputFormat.Json, CancellationToken cancellationToken = default);
    Task<WingetCommandResult> ListInstalledAsync(WingetOutputFormat format = WingetOutputFormat.Json, CancellationToken cancellationToken = default);
    Task<WingetCommandResult> ListUpgradesAsync(WingetOutputFormat format = WingetOutputFormat.Json, CancellationToken cancellationToken = default);
    Task<WingetCommandResult> InstallAsync(string packageId, WingetOutputFormat format = WingetOutputFormat.Table, CancellationToken cancellationToken = default);
    Task<WingetCommandResult> UpgradeAsync(string packageId, WingetOutputFormat format = WingetOutputFormat.Table, CancellationToken cancellationToken = default);
    Task<WingetCommandResult> UninstallAsync(string packageId, WingetOutputFormat format = WingetOutputFormat.Table, CancellationToken cancellationToken = default);
    Task<WingetCommandResult> UpgradeAllAsync(WingetOutputFormat format = WingetOutputFormat.Table, CancellationToken cancellationToken = default);
}

public sealed class WingetService : IWingetService
{
    private readonly IProcessRunner processRunner;
    private readonly string executablePath;

    public WingetService(IProcessRunner processRunner, string executablePath = "winget.exe")
    {
        this.processRunner = processRunner ?? throw new ArgumentNullException(nameof(processRunner));
        this.executablePath = string.IsNullOrWhiteSpace(executablePath) ? "winget.exe" : executablePath;
    }

    public Task<WingetCommandResult> SearchAsync(string query, WingetOutputFormat format = WingetOutputFormat.Json, CancellationToken cancellationToken = default)
    {
        if (string.IsNullOrWhiteSpace(query))
            throw new ArgumentException("Arama sorgusu boş olamaz.", nameof(query));

        return RunAsync("search", null, format, cancellationToken, searchQuery: query.Trim());
    }

    public Task<WingetCommandResult> ListInstalledAsync(WingetOutputFormat format = WingetOutputFormat.Json, CancellationToken cancellationToken = default)
        => RunAsync("list", null, format, cancellationToken);

    public Task<WingetCommandResult> ListUpgradesAsync(WingetOutputFormat format = WingetOutputFormat.Json, CancellationToken cancellationToken = default)
        => RunAsync("upgrade", null, format, cancellationToken);

    public Task<WingetCommandResult> InstallAsync(string packageId, WingetOutputFormat format = WingetOutputFormat.Table, CancellationToken cancellationToken = default)
        => RunAsync("install", packageId, format, cancellationToken, requiresAgreement: true);

    public Task<WingetCommandResult> UpgradeAsync(string packageId, WingetOutputFormat format = WingetOutputFormat.Table, CancellationToken cancellationToken = default)
        => RunAsync("upgrade", packageId, format, cancellationToken, requiresAgreement: true);

    public Task<WingetCommandResult> UninstallAsync(string packageId, WingetOutputFormat format = WingetOutputFormat.Table, CancellationToken cancellationToken = default)
        => RunAsync("uninstall", packageId, format, cancellationToken);

    public Task<WingetCommandResult> UpgradeAllAsync(WingetOutputFormat format = WingetOutputFormat.Table, CancellationToken cancellationToken = default)
        => RunAsync("upgrade", null, format, cancellationToken, requiresAgreement: true, all: true);

    private async Task<WingetCommandResult> RunAsync(
        string command,
        string? packageId,
        WingetOutputFormat format,
        CancellationToken cancellationToken,
        bool requiresAgreement = false,
        bool all = false,
        string? searchQuery = null)
    {
        if (packageId is not null && string.IsNullOrWhiteSpace(packageId))
            throw new ArgumentException("Paket kimliği boş olamaz.", nameof(packageId));

        var arguments = new List<string> { command };
        if (all) arguments.Add("--all");
        if (searchQuery is not null)
        {
            arguments.Add(searchQuery);
        }
        else if (packageId is not null)
        {
            arguments.Add("--id");
            arguments.Add(packageId.Trim());
            arguments.Add("--exact");
        }

        arguments.Add("--disable-interactivity");
        arguments.Add("--accept-source-agreements");
        if (requiresAgreement) arguments.Add("--accept-package-agreements");
        if (format == WingetOutputFormat.Json)
        {
            arguments.Add("--output");
            arguments.Add("json");
        }

        var result = await processRunner.RunAsync(executablePath, arguments, cancellationToken).ConfigureAwait(false);
        return new WingetCommandResult(
            result.ExitCode == 0,
            result.ExitCode,
            result.StandardOutput,
            result.StandardError,
            format == WingetOutputFormat.Json ? ParsePackages(result.StandardOutput) : Array.Empty<WingetPackage>());
    }

    public static IReadOnlyList<WingetPackage> ParsePackages(string json)
    {
        if (string.IsNullOrWhiteSpace(json)) return Array.Empty<WingetPackage>();
        try
        {
            using var document = JsonDocument.Parse(json);
            var root = document.RootElement;
            var rows = root.ValueKind == JsonValueKind.Array
                ? root.EnumerateArray()
                : root.TryGetProperty("Data", out var data) && data.ValueKind == JsonValueKind.Array
                    ? data.EnumerateArray()
                    : Enumerable.Empty<JsonElement>();

            return rows.Where(row => row.ValueKind == JsonValueKind.Object)
                .Select(row => new WingetPackage(
                    GetString(row, "Name"), GetString(row, "Id"), GetString(row, "Version"),
                    GetString(row, "AvailableVersion"), GetString(row, "Source")))
                .ToArray();
        }
        catch (JsonException)
        {
            return Array.Empty<WingetPackage>();
        }
    }

    private static string? GetString(JsonElement row, string propertyName)
        => row.TryGetProperty(propertyName, out var value) && value.ValueKind == JsonValueKind.String ? value.GetString() : null;
}

public sealed class WingetException : Exception
{
    public WingetException(string message, Exception? innerException = null) : base(message, innerException) { }
}
