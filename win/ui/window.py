"""Windows UI shell matching the SourceDock desktop layout."""
from __future__ import annotations

import tkinter as tk
from tkinter import ttk
from typing import Any

from .backend import AppBackend, EmptyBackend
from .tokens import MIN_WINDOW_SIZE, SIDEBAR_WIDTH, WINDOW_SIZE, palette

PAGES = ("Discover", "Installed", "Updates", "Operations", "System Packages")
NAV_ICONS = {"Discover": "⌕", "Installed": "▦", "Updates": "♙", "Operations": "☷", "System Packages": "⬡"}


class WindowsAppWindow:
    """Native Tk shell preserving SourceDock's information hierarchy."""

    def __init__(self, backend: AppBackend | None = None, *, theme: str = "light", root: tk.Tk | None = None):
        self.backend = backend or EmptyBackend()
        self.colors = palette(theme)
        self.root = root or tk.Tk()
        self.root.title("SourceDock")
        self.root.geometry(WINDOW_SIZE)
        self.root.minsize(*MIN_WINDOW_SIZE)
        self.page = "Installed"
        self._build()

    def _build(self) -> None:
        c = self.colors
        self.root.configure(bg=c["window"])
        self.root.columnconfigure(1, weight=1)
        self.root.rowconfigure(1, weight=1)
        style = ttk.Style(self.root)
        style.theme_use("clam")
        style.configure("Top.TFrame", background=c["surface"])
        style.configure("Side.TFrame", background="#e9eef2")
        style.configure("Main.TFrame", background=c["window"])
        style.configure("Title.TLabel", background=c["window"], foreground=c["text"], font=("Segoe UI", 16, "bold"))
        style.configure("Brand.TLabel", background="#e9eef2", foreground=c["text"], font=("Segoe UI", 16, "bold"))
        style.configure("Side.TLabel", background="#e9eef2", foreground=c["text"], font=("Segoe UI", 10))
        style.configure("Muted.TLabel", background=c["window"], foreground=c["muted"], font=("Segoe UI", 9))
        style.configure("Flat.TButton", padding=(9, 7), background=c["surface"], foreground=c["text"], borderwidth=1)
        style.map("Flat.TButton", background=[("active", c["surface_alt"])])
        style.configure("Nav.TButton", anchor="w", padding=(12, 8), background="#e9eef2", foreground=c["text"], borderwidth=0)
        style.map("Nav.TButton", background=[("active", "#d9e9f5")])
        style.configure("Chip.TButton", padding=(15, 5), background=c["surface"], foreground=c["text"], borderwidth=1)
        style.configure("Treeview", background=c["surface"], fieldbackground=c["surface"], foreground=c["text"], rowheight=38, borderwidth=0, font=("Segoe UI", 10))
        style.configure("Treeview.Heading", background=c["window"], foreground=c["muted"], font=("Segoe UI", 9, "bold"), relief="flat")
        style.map("Treeview", background=[("selected", "#d9e9f5")], foreground=[("selected", c["text"])])
        self._build_topbar()
        self._build_sidebar()
        self.main = ttk.Frame(self.root, style="Main.TFrame", padding=(20, 20, 20, 12))
        self.main.grid(row=1, column=1, sticky="nsew")
        self.main.columnconfigure(0, weight=1)
        self.main.rowconfigure(4, weight=1)
        self._build_content()

    def _build_topbar(self) -> None:
        c = self.colors
        top = ttk.Frame(self.root, style="Top.TFrame", padding=(10, 8))
        top.grid(row=0, column=0, columnspan=2, sticky="ew")
        top.columnconfigure(1, weight=1)
        self.search = ttk.Entry(top, width=30, font=("Segoe UI", 10))
        self.search.insert(0, "⌕  Search applications or packages")
        self.search.configure(foreground=c["muted"])
        self.search.grid(row=0, column=0, sticky="w", ipady=7)
        self.search.bind("<FocusIn>", self._clear_search_hint)
        self.search.bind("<Return>", lambda _event: self.refresh())
        self.top_title = tk.Label(top, text=self.page, bg=c["surface"], fg=c["text"], font=("Segoe UI", 10, "bold"))
        self.top_title.grid(row=0, column=1)
        actions = ttk.Frame(top, style="Top.TFrame")
        actions.grid(row=0, column=2, sticky="e")
        for label in ("ⓘ", "⟳", "⚙ 36", "−", "□", "×"):
            ttk.Button(actions, text=label, style="Flat.TButton").pack(side="left", padx=3)

    def _build_sidebar(self) -> None:
        self.sidebar = ttk.Frame(self.root, style="Side.TFrame", width=SIDEBAR_WIDTH, padding=(12, 28, 10, 12))
        self.sidebar.grid(row=1, column=0, sticky="nsew")
        self.sidebar.grid_propagate(False)
        brand = ttk.Frame(self.sidebar, style="Side.TFrame")
        brand.pack(fill="x", pady=(0, 28))
        tk.Label(brand, text="●", bg="#242b2f", fg="#f0c419", font=("Segoe UI", 18, "bold"), width=2).pack(side="left", padx=(2, 10))
        ttk.Label(brand, text="SourceDock", style="Brand.TLabel").pack(side="left")
        self.nav_buttons: dict[str, ttk.Button] = {}
        for name in PAGES:
            button = ttk.Button(self.sidebar, text=f"  {NAV_ICONS[name]}   {name}", style="Nav.TButton", command=lambda n=name: self.show_page(n))
            button.pack(fill="x", pady=2)
            self.nav_buttons[name] = button
        ttk.Frame(self.sidebar, style="Side.TFrame").pack(fill="both", expand=True)
        for label in ("＋  Install Package", "⚙  Settings", "?  Help"):
            ttk.Button(self.sidebar, text=label, style="Nav.TButton").pack(fill="x", pady=2)
        ttk.Label(self.sidebar, text="1.4.6  ⟳", style="Side.TLabel").pack(anchor="e", pady=(20, 0))

    def _build_content(self) -> None:
        self.title_label = ttk.Label(self.main, text=self.page, style="Title.TLabel")
        self.title_label.grid(row=0, column=0, sticky="w", pady=(0, 16))
        toolbar = ttk.Frame(self.main, style="Main.TFrame")
        toolbar.grid(row=1, column=0, sticky="ew", pady=(0, 8))
        for label in ("⟳", "⚙"):
            ttk.Button(toolbar, text=label, style="Flat.TButton", width=3, command=self.refresh).pack(side="left", padx=(0, 7))
        for label in ("▦", "☷"):
            ttk.Button(toolbar, text=label, style="Flat.TButton", width=3).pack(side="right", padx=(7, 0))
        chips = ttk.Frame(self.main, style="Main.TFrame")
        chips.grid(row=2, column=0, sticky="ew", pady=(0, 10))
        for label in ("All", "Updates", "Winget", "Other sources"):
            ttk.Button(chips, text=label, style="Chip.TButton").pack(side="left", padx=(0, 5))
        self.category = ttk.Combobox(chips, values=("All", "Audio", "Development", "Graphics", "Internet"), state="readonly", width=14)
        self.category.set("All")
        self.category.pack(side="left", padx=10)
        self.count_label = ttk.Label(self.main, text="", style="Muted.TLabel")
        self.count_label.grid(row=3, column=0, sticky="nw", pady=(0, 8))
        self.table = ttk.Treeview(self.main, columns=("app", "source", "version", "size", "date", "updated", "location"), show="headings", selectmode="browse")
        for key, title, width in (("app", "Application", 250), ("source", "Source", 100), ("version", "Version", 135), ("size", "Size", 90), ("date", "Install Date", 110), ("updated", "Last Updated", 115), ("location", "Location", 180)):
            self.table.heading(key, text=title)
            self.table.column(key, width=width, anchor="w", stretch=key in ("app", "location"))
        self.table.grid(row=4, column=0, sticky="nsew")
        self._build_bottom_actions()
        self.refresh()

    def _build_bottom_actions(self) -> None:
        bar = ttk.Frame(self.main, style="Main.TFrame", padding=(0, 10, 0, 0))
        bar.grid(row=5, column=0, sticky="ew")
        for label in ("▶ Launch", "⚙ Details", "⚙ Update", "▣ Remove"):
            ttk.Button(bar, text=label, style="Flat.TButton", state="disabled").pack(side="left", padx=(0, 8))
        ttk.Button(bar, text="More", style="Flat.TButton").pack(side="left")
        self.status_label = ttk.Label(self.main, text="Select an application from the list to perform an action.", style="Muted.TLabel")
        self.status_label.grid(row=6, column=0, sticky="w", pady=(2, 0))

    def _clear_search_hint(self, _event: object) -> None:
        if self.search.get().startswith("⌕"):
            self.search.delete(0, tk.END)
            self.search.configure(foreground=self.colors["text"])

    def _items(self) -> list[dict[str, Any]]:
        query = self.search.get().strip() if not self.search.get().startswith("⌕") else ""
        method = {"Discover": "discover", "Installed": "installed", "Updates": "updates", "Operations": "operations", "System Packages": "packages"}[self.page]
        return list(getattr(self.backend, method)(query) if method in ("discover", "packages") else getattr(self.backend, method)())

    def refresh(self) -> None:
        for item in self.table.get_children():
            self.table.delete(item)
        items = self._items()
        self.count_label.configure(text=f"{len(items)} applications shown")
        for item in items:
            self.table.insert("", "end", values=(item.get("name", item.get("description", "")), item.get("source", "winget"), item.get("version", ""), item.get("size", ""), item.get("installed_date", ""), item.get("last_updated", ""), item.get("location", "")))

    def show_page(self, page: str) -> None:
        if page not in PAGES:
            raise ValueError(f"Unknown page: {page}")
        self.page = page
        self.title_label.configure(text=page)
        self.top_title.configure(text=page)
        self.refresh()

    def run(self) -> None:
        self.root.mainloop()
