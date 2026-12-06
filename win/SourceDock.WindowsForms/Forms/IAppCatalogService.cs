namespace SourceDock.WindowsForms.Forms;

/// <summary>WinForms'un backend'e bağlanması için UI sınırı. Komut çalıştırmaz.</summary>
public interface IAppCatalogService
{
    Task<IReadOnlyList<AppListItem>> GetItemsAsync(AppPage page, string query, string source, string category, CancellationToken cancellationToken = default);
    void RequestOperation(string operation, AppListItem? item);
    event EventHandler<OperationRequestedEventArgs>? OperationRequested;
}

public sealed record AppListItem(string Name, string Source, string Version, string Size, string InstallDate, string Updated, string Location);

public sealed class OperationRequestedEventArgs(string operation, AppListItem? item) : EventArgs
{
    public string Operation { get; } = operation;
    public AppListItem? Item { get; } = item;
}

public enum AppPage
{
    Discover,
    Installed,
    Updates,
    Operations,
    SystemPackages
}

public sealed class EmptyAppCatalogService : IAppCatalogService
{
    public event EventHandler<OperationRequestedEventArgs>? OperationRequested;

    public Task<IReadOnlyList<AppListItem>> GetItemsAsync(AppPage page, string query, string source, string category, CancellationToken cancellationToken = default)
        => Task.FromResult<IReadOnlyList<AppListItem>>(Array.Empty<AppListItem>());

    public void RequestOperation(string operation, AppListItem? item) => OperationRequested?.Invoke(this, new(operation, item));
}
