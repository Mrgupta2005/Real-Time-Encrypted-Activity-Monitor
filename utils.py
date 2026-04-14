import sys

def get_active_window():
    try:
        # Windows / Linux / Mac (best effort)
        import pygetwindow as gw
        window = gw.getActiveWindow()
        if window:
            return window.title
        return "No Active Window"
    except:
        return "Unknown Window"