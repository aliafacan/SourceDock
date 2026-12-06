namespace SourceDock.WindowsForms.Forms;

public sealed class MainForm : Form
{
    private static readonly Color Window = Color.FromArgb(244, 247, 250);
    private static readonly Color Sidebar = Color.FromArgb(232, 238, 243);
    private static readonly Color Surface = Color.White;
    private static readonly Color Ink = Color.FromArgb(38, 45, 50);
    private static readonly Color Muted = Color.FromArgb(92, 108, 119);
    private static readonly Color Selected = Color.FromArgb(215, 233, 245);
    private static readonly Color Border = Color.FromArgb(207, 218, 228);

    private readonly IAppCatalogService _service;
    private readonly TextBox _search = new();
    private readonly Label _pageTitle = new();
    private readonly Label _headerTitle = new();
    private readonly Label _count = new();
    private readonly Label _status = new();
    private readonly Label _empty = new();
    private readonly ComboBox _category = new();
    private readonly DataGridView _table = new();
    private readonly Dictionary<AppPage, Button> _nav = new();
    private readonly List<Button> _filters = new();
    private readonly List<Button> _actions = new();
    private AppPage _page = AppPage.Installed;
    private string _source = "All";

    public MainForm(IAppCatalogService service)
    {
        _service = service ?? throw new ArgumentNullException(nameof(service));
        _service.OperationRequested += (_, e) => _status.Text = $"{e.Operation} işlemi başlatıldı.";
        Text = "SourceDock";
        MinimumSize = new Size(900, 620);
        StartPosition = FormStartPosition.CenterScreen;
        BackColor = Window;
        Font = new Font("Segoe UI", 10F);
        BuildShell();
        Shown += async (_, _) => await RefreshItemsAsync();
    }

    private void BuildShell()
    {
        var root = new TableLayoutPanel { Dock = DockStyle.Fill, ColumnCount = 2, RowCount = 2, BackColor = Window };
        root.ColumnStyles.Add(new ColumnStyle(SizeType.Absolute, 220));
        root.ColumnStyles.Add(new ColumnStyle(SizeType.Percent, 100));
        root.RowStyles.Add(new RowStyle(SizeType.Absolute, 66));
        root.RowStyles.Add(new RowStyle(SizeType.Percent, 100));
        Controls.Add(root);
        var header = BuildHeader();
        root.Controls.Add(header, 0, 0); root.SetColumnSpan(header, 2);
        root.Controls.Add(BuildSidebar(), 0, 1);
        root.Controls.Add(BuildContent(), 1, 1);
    }

    private Control BuildHeader()
    {
        var header = new Panel { Dock = DockStyle.Fill, BackColor = Surface, Padding = new Padding(10, 10, 10, 8) };
        _search.PlaceholderText = "Search applications or packages";
        _search.Width = 285; _search.Anchor = AnchorStyles.Left | AnchorStyles.Top;
        _search.KeyDown += async (_, e) => { if (e.KeyCode == Keys.Enter) await RefreshItemsAsync(); };
        header.Controls.Add(_search);
        _headerTitle.Text = "Installed"; _headerTitle.AutoSize = true; _headerTitle.Font = new Font(Font, FontStyle.Bold);
        header.Controls.Add(_headerTitle);
        header.Resize += (_, _) => _headerTitle.Left = Math.Max(300, (header.ClientSize.Width - _headerTitle.Width) / 2);
        var actions = new FlowLayoutPanel { Dock = DockStyle.Right, Width = 270, WrapContents = false, BackColor = Surface };
        foreach (var label in new[] { "ⓘ", "⟳", "⚙", "−", "□", "×" }) actions.Controls.Add(Button(label, 38));
        header.Controls.Add(actions); return header;
    }

    private Control BuildSidebar()
    {
        var side = new Panel { Dock = DockStyle.Fill, BackColor = Sidebar, Padding = new Padding(12, 26, 10, 12) };
        var brand = new Label { Text = "▣  SourceDock", AutoSize = true, ForeColor = Ink, BackColor = Sidebar, Font = new Font(Font, FontStyle.Bold), Location = new Point(12, 18) };
        side.Controls.Add(brand);
        var nav = new FlowLayoutPanel { Dock = DockStyle.Fill, FlowDirection = FlowDirection.TopDown, WrapContents = false, Padding = new Padding(0, 62, 0, 0), BackColor = Sidebar };
        AddNav(nav, AppPage.Discover, "⌕  Discover"); AddNav(nav, AppPage.Installed, "▦  Installed"); AddNav(nav, AppPage.Updates, "♙  Updates"); AddNav(nav, AppPage.Operations, "☷  Operations"); AddNav(nav, AppPage.SystemPackages, "⬡  System Packages");
        side.Controls.Add(nav);
        var bottom = new FlowLayoutPanel { Dock = DockStyle.Bottom, Height = 120, FlowDirection = FlowDirection.TopDown, WrapContents = false, BackColor = Sidebar };
        foreach (var text in new[] { "+  Install Package", "⚙  Settings", "?  Help" }) bottom.Controls.Add(new Label { Text = text, AutoSize = true, ForeColor = Ink, Padding = new Padding(8, 5, 0, 5), Cursor = Cursors.Hand });
        side.Controls.Add(bottom); return side;
    }

    private void AddNav(Control host, AppPage page, string text)
    {
        var button = new Button { Text = text, Width = 190, Height = 42, FlatStyle = FlatStyle.Flat, FlatAppearance = { BorderSize = 0 }, BackColor = page == _page ? Selected : Sidebar, ForeColor = Ink, TextAlign = ContentAlignment.MiddleLeft, Padding = new Padding(12, 0, 0, 0), Cursor = Cursors.Hand };
        button.Click += async (_, _) => { _page = page; _headerTitle.Text = page.ToString(); _pageTitle.Text = page == AppPage.Installed ? "Installed Applications" : page.ToString(); UpdateNav(); await RefreshItemsAsync(); };
        _nav[page] = button; host.Controls.Add(button);
    }

    private Control BuildContent()
    {
        var content = new Panel { Dock = DockStyle.Fill, BackColor = Window, Padding = new Padding(20, 18, 20, 10) };
        _pageTitle.Text = "Installed Applications"; _pageTitle.AutoSize = true; _pageTitle.ForeColor = Ink; _pageTitle.Font = new Font(Font.FontFamily, 16, FontStyle.Bold); _pageTitle.Location = new Point(20, 18); content.Controls.Add(_pageTitle);
        var refresh = Button("⟳", 38); refresh.Location = new Point(20, 58); refresh.Click += async (_, _) => await RefreshItemsAsync(); content.Controls.Add(refresh);
        var settings = Button("⚙", 38); settings.Location = new Point(64, 58); content.Controls.Add(settings);
        var x = 20; foreach (var name in new[] { "All", "Updates", "Winget", "Other sources" }) { var b = Button(name, name == "Other sources" ? 120 : 92); b.Location = new Point(x, 102); b.Click += async (_, _) => { _source = name; UpdateFilters(); await RefreshItemsAsync(); }; _filters.Add(b); content.Controls.Add(b); x += b.Width + 6; }
        _category.Items.AddRange(new object[] { "All", "Audio", "Development", "Graphics", "Internet" }); _category.SelectedIndex = 0; _category.DropDownStyle = ComboBoxStyle.DropDownList; _category.Location = new Point(20, 142); _category.Width = 160; _category.SelectedIndexChanged += async (_, _) => await RefreshItemsAsync(); content.Controls.Add(_category);
        _count.ForeColor = Muted; _count.AutoSize = true; _count.Location = new Point(20, 180); content.Controls.Add(_count);
        ConfigureTable(); content.Controls.Add(_table);
        _empty.Text = "No applications found. Search winget or refresh the list."; _empty.ForeColor = Muted; _empty.AutoSize = true; _empty.Visible = false; content.Controls.Add(_empty);
        var bar = new FlowLayoutPanel { Name = "ActionBar", Dock = DockStyle.Bottom, Height = 42, BackColor = Window, FlowDirection = FlowDirection.LeftToRight };
        foreach (var text in new[] { "▶ Launch", "⚙ Details", "⚙ Update", "▣ Remove", "More" }) { var b = Button(text, 92); b.Enabled = false; if (text.Contains("Update")) b.Click += (_, _) => RequestOperation("upgrade"); if (text.Contains("Remove")) b.Click += (_, _) => RequestOperation("uninstall"); _actions.Add(b); bar.Controls.Add(b); }
        content.Controls.Add(bar); _status.Text = "Select an application from the list to perform an action."; _status.AutoSize = true; _status.ForeColor = Muted; _status.Dock = DockStyle.Bottom; content.Controls.Add(_status);
        content.Resize += (_, _) => { _table.Location = new Point(20, 205); _table.Size = new Size(Math.Max(400, content.ClientSize.Width - 40), Math.Max(150, content.ClientSize.Height - 300)); _empty.Location = new Point(40, 250); };
        return content;
    }

    private void ConfigureTable()
    {
        _table.Location = new Point(20, 205); _table.Size = new Size(800, 300); _table.Anchor = AnchorStyles.Top | AnchorStyles.Bottom | AnchorStyles.Left | AnchorStyles.Right;
        _table.BackgroundColor = Surface; _table.BorderStyle = BorderStyle.None; _table.RowHeadersVisible = false; _table.AllowUserToAddRows = false; _table.AutoGenerateColumns = false; _table.SelectionMode = DataGridViewSelectionMode.FullRowSelect; _table.RowTemplate.Height = 38; _table.EnableHeadersVisualStyles = false; _table.ColumnHeadersDefaultCellStyle = new DataGridViewCellStyle { BackColor = Window, ForeColor = Muted, Font = new Font(Font, FontStyle.Bold) }; _table.DefaultCellStyle = new DataGridViewCellStyle { BackColor = Surface, ForeColor = Ink, SelectionBackColor = Selected, SelectionForeColor = Ink };
        foreach (var title in new[] { "Application", "Source", "Version", "Size", "Install Date", "Last Updated", "Location" }) _table.Columns.Add(new DataGridViewTextBoxColumn { HeaderText = title, Width = title == "Application" ? 240 : 110, AutoSizeMode = title == "Location" ? DataGridViewAutoSizeColumnMode.Fill : DataGridViewAutoSizeColumnMode.None });
        _table.SelectionChanged += (_, _) => { var selected = _table.CurrentRow is not null; foreach (var action in _actions) action.Enabled = selected; _status.Text = selected ? "Application selected. Choose an action below." : "Select an application from the list to perform an action."; };
    }

    private Button Button(string text, int width) => new() { Text = text, Width = width, Height = 34, FlatStyle = FlatStyle.Flat, FlatAppearance = { BorderColor = Border, BorderSize = 1 }, BackColor = Surface, ForeColor = Ink, Cursor = Cursors.Hand };
    private void UpdateNav() { foreach (var pair in _nav) pair.Value.BackColor = pair.Key == _page ? Selected : Sidebar; }
    private void UpdateFilters() { foreach (var b in _filters) b.BackColor = b.Text == _source ? Selected : Surface; }
    private void RequestOperation(string operation) => _service.RequestOperation(operation, _table.CurrentRow?.Tag as AppListItem);

    private async Task RefreshItemsAsync()
    {
        try
        {
            _count.Text = "Loading..."; _empty.Visible = false;
            var query = _search.Text.Trim(); var items = await _service.GetItemsAsync(_page, query, _source, _category.SelectedItem?.ToString() ?? "All");
            _table.Rows.Clear(); foreach (var item in items) { var row = _table.Rows[_table.Rows.Add(item.Name, item.Source, item.Version, item.Size, item.InstallDate, item.Updated, item.Location)]; row.Tag = item; }
            _count.Text = $"{items.Count} applications shown"; _empty.Visible = items.Count == 0;
        }
        catch (Exception ex) { _count.Text = "Unable to load applications"; _status.Text = ex.Message; _empty.Visible = true; }
    }
}
