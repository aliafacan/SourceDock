using SourceDock.WindowsForms.Backend;

namespace SourceDock.WindowsForms;

internal static class Program
{
    [STAThread]
    private static void Main()
    {
        ApplicationConfiguration.Initialize();
        var winget = new WingetService(new ProcessRunner());
        var catalog = new WingetAppCatalogService(winget);
        Application.Run(new Forms.MainForm(catalog));
    }
}
