# SourceDock Windows Forms backend

Bu klasör, Windows Forms arayüzünden bağımsız winget entegrasyonunu içerir.

`WingetService`, `ProcessStartInfo` ile `UseShellExecute = false` kullanır; komut satırı metni birleştirmek yerine `ArgumentList` kullanıldığı için paket kimlikleri shell tarafından yorumlanmaz. Tüm çağrılar asenkron ve iptal edilebilirdir. JSON çıktısı `WingetCommandResult.Packages` alanında ayrıştırılır; tablo çıktısı ham `StandardOutput` olarak korunur. `StandardError`, exit code ve UTF-8 encoding bilgisi de sonuçta saklanır.

## Kullanım

```csharp
IWingetService winget = new WingetService(new ProcessRunner());
var result = await winget.SearchAsync("7zip", WingetOutputFormat.Json, cancellationToken);
if (!result.IsSuccess)
    MessageBox.Show(result.ErrorMessage);
```

UI olay işleyicileri `await` etmeli ve sonucu UI thread'ine döndükten sonra göstermelidir; `.Wait()` veya `.Result` kullanmayın. `IProcessRunner` sayesinde servis, gerçek winget çalıştırmadan test edilebilir.

## Derleme ve temel test

```powershell
dotnet build .\SourceDock.WindowsForms.csproj
dotnet run --project .\Backend\Tests\SourceDock.WindowsForms.Backend.Tests.csproj
```

Testler gerçek winget çağrısı yapmaz; argüman güvenliği, JSON ayrıştırma ve hata sonucu sözleşmesini doğrular.
