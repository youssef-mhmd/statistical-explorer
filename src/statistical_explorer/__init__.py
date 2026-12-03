"""Statistical Explorer: browse, chart and summarise student grade data with a Tkinter GUI."""


def main() -> None:
    """Start the desktop app (entry point for `uv run statistical-explorer`)."""
    import sys

    from .gui.app import StatsExplorerApp

    if sys.platform == "win32":
        try:  # crisp text on high-DPI Windows screens
            import ctypes

            ctypes.windll.shcore.SetProcessDpiAwareness(1)
        except (AttributeError, OSError):
            pass

    StatsExplorerApp().mainloop()
