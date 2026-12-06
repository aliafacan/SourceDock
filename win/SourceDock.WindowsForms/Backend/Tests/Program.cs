using SourceDock.WindowsForms.Backend;

Func<Task>[] tests = [ParsePackageJson, ArgumentsAreNotRewritten, FailureIsReturned];
var names = new[] { "Paket JSON ayrıştırma", "Argüman güvenliği", "Hata sonucu" };

for (var index = 0; index < tests.Length; index++)
{
    await tests[index]();
    Console.WriteLine($"PASS: {names[index]}");
}

static Task ParsePackageJson()
{
    var packages = WingetService.ParsePackages("[{\"Name\":\"7-Zip\",\"Id\":\"7zip.7zip\",\"Version\":\"24.0\"}]");
    Assert(packages.Count == 1 && packages[0].Id == "7zip.7zip", "JSON paketi bulunamadı.");
    return Task.CompletedTask;
}

static async Task ArgumentsAreNotRewritten()
{
    var runner = new FakeRunner();
    await new WingetService(runner).SearchAsync("name & unsafe", WingetOutputFormat.Table);
    Assert(runner.Arguments.Contains("name & unsafe"), "Arama ifadesi tek argüman olarak korunmadı.");
    Assert(!runner.Arguments.Contains("--id") && !runner.Arguments.Contains("--exact"), "Arama sorgusu paket kimliği olarak işlendi.");
    Assert(!runner.Arguments.Contains("--output"), "Tablo çıktısına JSON argümanı eklendi.");
}

static async Task FailureIsReturned()
{
    var result = await new WingetService(new FakeRunner { Result = new(17, "", "yetki reddedildi") })
        .ListInstalledAsync(WingetOutputFormat.Table);
    Assert(!result.IsSuccess && result.ExitCode == 17 && result.ErrorMessage.Contains("yetki"), "Hata sonucu doğru taşınmadı.");
}

static void Assert(bool condition, string message)
{
    if (!condition) throw new InvalidOperationException(message);
}

file sealed class FakeRunner : IProcessRunner
{
    public IReadOnlyList<string> Arguments { get; private set; } = Array.Empty<string>();
    public ProcessExecutionResult Result { get; set; } = new(0, "", "");

    public Task<ProcessExecutionResult> RunAsync(string fileName, IReadOnlyList<string> arguments, CancellationToken cancellationToken = default)
    {
        Arguments = arguments.ToArray();
        return Task.FromResult(Result);
    }
}
