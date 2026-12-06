from win.ui.backend import EmptyBackend
from win.ui.tokens import CORNER_RADIUS, SIDEBAR_WIDTH, palette
from win.ui.window import PAGES


def test_design_tokens_match_ui_contract():
    assert SIDEBAR_WIDTH == 220
    assert CORNER_RADIUS == 10
    assert palette("dark")["accent"] == "#f0c419"
    assert palette("light")["surface"] == "#ffffff"


def test_empty_backend_is_safe_and_isolated():
    backend = EmptyBackend()
    assert backend.discover() == []
    assert backend.installed() == []
    assert backend.updates() == []
    assert backend.packages() == []
    assert backend.operations() == []


def test_navigation_contract():
    assert PAGES == ("Discover", "Installed", "Updates", "Operations", "System Packages")
