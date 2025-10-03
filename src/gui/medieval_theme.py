"""
Medieval Theme for Squire Optimizer
Makes your app look like a ancient wizard's tome! 🏰
"""

def get_medieval_theme():
    """Return the complete medieval theme CSS"""
    return """
    /* ===== MAIN WINDOW ===== */
    QMainWindow {
        background: qlineargradient(x1: 0, y1: 0, x2: 1, y2: 1,
                                    stop: 0 #2c1b0f, stop: 0.5 #1a1007, stop: 1 #0d0803);
        color: #d4af37;
        font-family: "Georgia", "Times New Roman", serif;
    }
    
    /* ===== HEADERS AND TITLES ===== */
    QLabel {
        color: #d4af37;
        font-weight: bold;
    }
    
    QLabel[class="header"] {
        background: qlineargradient(x1: 0, y1: 0, x2: 1, y2: 0,
                                    stop: 0 #8b4513, stop: 0.5 #a0522d, stop: 1 #8b4513);
        color: #ffd700;
        font-size: 16px;
        font-weight: bold;
        padding: 12px;
        border: 2px solid #5d4037;
        border-radius: 8px;
        text-align: center;
    }
    
    /* ===== BUTTONS - MEDIEVAL STYLE ===== */
    QPushButton {
        background: qlineargradient(x1: 0, y1: 0, x2: 0, y2: 1,
                                    stop: 0 #8b4513, stop: 0.3 #a0522d, stop: 1 #654321);
        color: #ffd700;
        border: 2px solid #5d4037;
        border-radius: 6px;
        padding: 8px 16px;
        font-weight: bold;
        font-size: 11px;
        min-height: 25px;
    }
    
    QPushButton:hover {
        background: qlineargradient(x1: 0, y1: 0, x2: 0, y2: 1,
                                    stop: 0 #a0522d, stop: 0.3 #b8860b, stop: 1 #8b4513);
        border: 2px solid #d4af37;
        color: #fff8dc;
    }
    
    QPushButton:pressed {
        background: qlineargradient(x1: 0, y1: 0, x2: 0, y2: 1,
                                    stop: 0 #654321, stop: 0.7 #8b4513, stop: 1 #a0522d);
    }
    
    /* Special Gaming Buttons */
    QPushButton[special="gaming"] {
        background: qlineargradient(x1: 0, y1: 0, x2: 0, y2: 1,
                                    stop: 0 #b8860b, stop: 0.5 #daa520, stop: 1 #ffd700);
        color: #2c1b0f;
        font-size: 12px;
        font-weight: bold;
        border: 3px solid #ffec8b;
        border-radius: 8px;
    }
    
    QPushButton[special="gaming"]:hover {
        background: qlineargradient(x1: 0, y1: 0, x2: 0, y2: 1,
                                    stop: 0 #daa520, stop: 0.5 #ffd700, stop: 1 #ffec8b);
        border: 3px solid #fffacd;
    }
    
    /* ===== GROUP BOXES - PARCHMENT STYLE ===== */
    QGroupBox {
        background-color: #f5e6c8;
        border: 3px solid #8b4513;
        border-radius: 10px;
        margin-top: 10px;
        padding-top: 15px;
        color: #5d4037;
        font-weight: bold;
        font-size: 12px;
    }
    
    QGroupBox::title {
        subcontrol-origin: margin;
        subcontrol-position: top center;
        padding: 4px 12px;
        background-color: #8b4513;
        color: #ffd700;
        border-radius: 6px;
        font-weight: bold;
    }
    
    /* ===== PROGRESS BARS - HEALTH/MANA BARS ===== */
    QProgressBar {
        border: 2px solid #5d4037;
        border-radius: 6px;
        text-align: center;
        color: #d4af37;
        background-color: #2c1b0f;
        font-weight: bold;
    }
    
    QProgressBar::chunk {
        background: qlineargradient(x1: 0, y1: 0, x2: 1, y2: 0,
                                    stop: 0 #ff6b6b, stop: 0.3 #ffd93d, stop: 1 #6bcf7f);
        border-radius: 4px;
        border: 1px solid #8b4513;
    }
    
    /* ===== COMBO BOXES - ANCIENT SCROLLS ===== */
    QComboBox {
        background-color: #f5e6c8;
        border: 2px solid #8b4513;
        border-radius: 6px;
        padding: 6px;
        color: #5d4037;
        min-width: 120px;
        font-weight: bold;
    }
    
    QComboBox:hover {
        border: 2px solid #d4af37;
    }
    
    QComboBox::drop-down {
        border: none;
        width: 25px;
    }
    
    QComboBox::down-arrow {
        image: none;
        border-left: 6px solid transparent;
        border-right: 6px solid transparent;
        border-top: 6px solid #8b4513;
        width: 0px;
        height: 0px;
    }
    
    QComboBox QAbstractItemView {
        background-color: #f5e6c8;
        border: 2px solid #8b4513;
        color: #5d4037;
        selection-background-color: #d4af37;
        selection-color: #2c1b0f;
    }
    
    /* ===== TAB WIDGET - ANCIENT TOME ===== */
    QTabWidget::pane {
        border: 3px solid #8b4513;
        border-radius: 10px;
        background-color: #f5e6c8;
        margin-top: 5px;
    }
    
    QTabWidget::tab-bar {
        alignment: center;
    }
    
    QTabBar::tab {
        background: qlineargradient(x1: 0, y1: 0, x2: 0, y2: 1,
                                    stop: 0 #8b4513, stop: 0.7 #654321, stop: 1 #8b4513);
        color: #d4af37;
        padding: 10px 20px;
        margin-right: 3px;
        border-top-left-radius: 8px;
        border-top-right-radius: 8px;
        font-weight: bold;
        min-width: 80px;
    }
    
    QTabBar::tab:selected {
        background: qlineargradient(x1: 0, y1: 0, x2: 0, y2: 1,
                                    stop: 0 #b8860b, stop: 0.5 #daa520, stop: 1 #b8860b);
        color: #2c1b0f;
        border-bottom: 3px solid #ffd700;
    }
    
    QTabBar::tab:hover:!selected {
        background: qlineargradient(x1: 0, y1: 0, x2: 0, y2: 1,
                                    stop: 0 #a0522d, stop: 0.7 #8b4513, stop: 1 #a0522d);
        color: #ffd700;
    }
    
    /* ===== TEXT BOXES - SCROLLS ===== */
    QTextEdit, QTextBrowser {
        background-color: #f5e6c8;
        border: 2px solid #8b4513;
        border-radius: 6px;
        color: #5d4037;
        padding: 8px;
        font-family: "Georgia", serif;
    }
    
    /* ===== CHECKBOXES - WAX SEALS ===== */
    QCheckBox {
        color: #d4af37;
        spacing: 8px;
        font-weight: bold;
    }
    
    QCheckBox::indicator {
        width: 20px;
        height: 20px;
        border: 2px solid #8b4513;
        border-radius: 4px;
        background-color: #f5e6c8;
    }
    
    QCheckBox::indicator:checked {
        background-color: #b8860b;
        border: 2px solid #d4af37;
        image: url(none);
    }
    
    QCheckBox::indicator:checked:hover {
        background-color: #daa520;
    }
    
    /* ===== MESSAGE BOXES - ROYAL DECREES ===== */
    QMessageBox {
        background-color: #f5e6c8;
        border: 3px solid #8b4513;
        border-radius: 10px;
    }
    
    QMessageBox QLabel {
        color: #5d4037;
    }
    
    QMessageBox QPushButton {
        min-width: 80px;
    }
    
    /* ===== SCROLL BARS ===== */
    QScrollBar:vertical {
        background: #2c1b0f;
        width: 15px;
        margin: 0px;
    }
    
    QScrollBar::handle:vertical {
        background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                                    stop: 0 #8b4513, stop: 0.5 #a0522d, stop: 1 #8b4513);
        border-radius: 7px;
        min-height: 20px;
    }
    
    QScrollBar::handle:vertical:hover {
        background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                                    stop: 0 #a0522d, stop: 0.5 #b8860b, stop: 1 #a0522d);
    }
    """
