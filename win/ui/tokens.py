"""UI_DESIGN.md ile uyumlu, platformdan bağımsız görsel sabitler."""

SPACING = (4, 8, 12, 16, 24, 32)
SIDEBAR_WIDTH = 220
CORNER_RADIUS = 10
TRANSITION_MS = 150
WINDOW_SIZE = "1100x700"
MIN_WINDOW_SIZE = (760, 520)

PALETTES = {
    "light": {
        "window": "#f3f7fb", "surface": "#ffffff", "surface_alt": "#edf4fa",
        "text": "#173041", "muted": "#5f7483", "border": "#cfdae4",
        "accent": "#e6b800", "accent_text": "#211b00", "success": "#41b86f",
        "danger": "#d9534f", "input": "#ffffff",
    },
    "dark": {
        "window": "#1f262d", "surface": "#26313a", "surface_alt": "#2d3944",
        "text": "#e8f1f7", "muted": "#9fb0bc", "border": "#364651",
        "accent": "#f0c419", "accent_text": "#211b00", "success": "#59d38c",
        "danger": "#ff7f7f", "input": "#182026",
    },
}


def palette(name: str) -> dict[str, str]:
    """Return a copy so a host backend cannot mutate global UI tokens."""
    return dict(PALETTES.get(name, PALETTES["light"]))
