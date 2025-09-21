# src/gui/styles.py
def get_dark_style():
    """Return dark theme CSS"""
    return """
    QMainWindow {
        background-color: #2d2d30;
        color: #cccccc;
    }
    QTabWidget::pane {
        border: 1px solid #444444;
        background-color: #2d2d30;
    }
    QTabBar::tab {
        background-color: #3e3e42;
        color: #cccccc;
        padding: 8px 12px;
        margin-right: 2px;
    }
    QTabBar::tab:selected {
        background-color: #007acc;
        color: #ffffff;
    }
    /* Add more styles as needed */
    """