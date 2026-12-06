using SourceDock.WindowsForms.Forms;

namespace SourceDock.WindowsForms.Backend;

/// <summary>
/// WinForms katalog sözleşmesini winget işlemlerine bağlayan adaptördür.
/// UI katmanının winget komut satırı ayrıntılarını bilmesini gerektirmez.
/// </summary>
public sealed class WingetAppCatalogService : IAppCatalogService
{
    private readonly IWingetService _winget;
    private readonly SynchronizationContext? _uiContext;
    private readonly Dictionary<AppListItem, string> _packageIds = new();

    public WingetAppCatalogService(IWingetService winget)
    {
        _winget = winget ?? throw new ArgumentNullException(nameof(winget));
        _uiContext = SynchronizationContext.Current;
    }

    public event EventHandler<OperationRequestedEventArgs>? OperationRequested;

    public async Task<IReadOnlyList<AppListItem>> GetItemsAsync(
        AppPage page,
        string query,
        string source,
        string category,
        CancellationToken cancellationToken = default)
    {
        var result = page switch
        {
            AppPage.Updates => await _winget.ListUpgradesAsync(WingetOutputFormat.Json, cancellationToken),
            AppPage.Discover when !string.IsNullOrWhiteSpace(query) => await _winget.SearchAsync(query, WingetOutputFormat.Json, cancellationToken),
            _ => await _winget.ListInstalledAsync(WingetOutputFormat.Json, cancellationToken)
        };

        EnsureSuccess(result);

        var items = result.Packages
            .Where(package => !string.IsNullOrWhiteSpace(package.Name) && !string.IsNullOrWhiteSpace(package.Id))
            .Select(package => ToAppListItem(package, page == AppPage.Updates))
            .Where(item => MatchesFilter(item, source, category))
            .ToArray();

        return items;
    }

    public void RequestOperation(string operation, AppListItem? item)
    {
        var request = new OperationRequestedEventArgs(operation, item);
        OperationRequested?.Invoke(this, request);
        _ = ExecuteOperationAsync(request);
    }

    private async Task ExecuteOperationAsync(OperationRequestedEventArgs request)
    {
        try
        {
            var operation = request.Operation.Trim().ToLowerInvariant();
            if (operation is "update all" or "upgrade all")
            {
                EnsureSuccess(await _winget.UpgradeAllAsync(WingetOutputFormat.Table));
                return;
            }

            if (operation is not ("install" or "upgrade" or "update" or "uninstall" or "remove"))
                return;

            if (request.Item is null || !_packageIds.TryGetValue(request.Item, out var packageId))
                throw new InvalidOperationException("İşlem için listeden bir uygulama seçin.");

            var result = operation switch
            {
                "install" => await _winget.InstallAsync(packageId),
                "upgrade" or "update" => await _winget.UpgradeAsync(packageId),
                _ => await _winget.UninstallAsync(packageId)
            };
            EnsureSuccess(result);
        }
        catch (OperationCanceledException)
        {
            // İptal, kullanıcıya hata olarak gösterilmez.
        }
        catch (Exception exception)
        {
            ShowError(exception.Message);
        }
    }

    private AppListItem ToAppListItem(WingetPackage package, bool isUpgrade)
    {
        var version = package.Version ?? "-";
        var item = new AppListItem(
            package.Name!,
            package.Source ?? "winget",
            isUpgrade && !string.IsNullOrWhiteSpace(package.AvailableVersion)
                ? $"{version} → {package.AvailableVersion}"
                : version,
            "-",
            "-",
            isUpgrade ? (package.AvailableVersion ?? "-") : "-",
            package.Id!);
        _packageIds[item] = package.Id!;
        return item;
    }

    private static bool MatchesFilter(AppListItem item, string source, string category)
    {
        var sourceMatches = string.IsNullOrWhiteSpace(source) || source.Equals("All", StringComparison.OrdinalIgnoreCase)
            || (source.Equals("Other sources", StringComparison.OrdinalIgnoreCase)
                ? !item.Source.Equals("winget", StringComparison.OrdinalIgnoreCase)
                : item.Source.Contains(source, StringComparison.OrdinalIgnoreCase));
        var categoryMatches = string.IsNullOrWhiteSpace(category) || category.Equals("All", StringComparison.OrdinalIgnoreCase)
            || item.Name.Contains(category, StringComparison.OrdinalIgnoreCase);
        return sourceMatches && categoryMatches;
    }

    private static void EnsureSuccess(WingetCommandResult result)
    {
        if (!result.IsSuccess)
            throw new WingetException($"Winget işlemi başarısız oldu (kod {result.ExitCode}): {result.ErrorMessage}");
    }

    private void ShowError(string message)
    {
        void Show(object? _) => MessageBox.Show(message, "SourceDock - Winget", MessageBoxButtons.OK, MessageBoxIcon.Error);
        if (_uiContext is null)
            Show(null);
        else
            _uiContext.Post(Show, null);
    }
}
