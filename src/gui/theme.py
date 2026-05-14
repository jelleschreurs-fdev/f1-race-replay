"""Shared dark F1 theme stylesheet for all Qt GUI windows."""

F1_DARK = """
/* ── Base ── */
QMainWindow, QDialog {
    background-color: #0f0f0f;
    color: #ffffff;
}
QWidget {
    background-color: #0f0f0f;
    color: #ffffff;
    font-family: Arial, sans-serif;
    font-size: 13px;
}

/* ── Labels ── */
QLabel {
    color: #ffffff;
    background: transparent;
}

/* ── Buttons ── */
QPushButton {
    background-color: #1a1a1a;
    color: #ffffff;
    border: 1px solid #2a2a2a;
    border-radius: 4px;
    padding: 6px 14px;
    font-size: 13px;
}
QPushButton:hover {
    background-color: #e10600;
    border-color: #e10600;
    color: #ffffff;
}
QPushButton:pressed {
    background-color: #b00000;
    border-color: #b00000;
}
QPushButton:disabled {
    background-color: #111111;
    color: #444444;
    border-color: #222222;
}

/* ── Combo Boxes ── */
QComboBox {
    background-color: #1a1a1a;
    color: #ffffff;
    border: 1px solid #2a2a2a;
    border-radius: 4px;
    padding: 4px 8px;
    min-height: 26px;
}
QComboBox:hover {
    border-color: #e10600;
}
QComboBox:focus {
    border-color: #e10600;
}
QComboBox::drop-down {
    border: none;
    width: 20px;
}
QComboBox::down-arrow {
    image: none;
    border-left: 4px solid transparent;
    border-right: 4px solid transparent;
    border-top: 6px solid #888888;
    width: 0;
    height: 0;
}
QComboBox QAbstractItemView {
    background-color: #1a1a1a;
    color: #ffffff;
    selection-background-color: #e10600;
    selection-color: #ffffff;
    border: 1px solid #2a2a2a;
    outline: none;
}

/* ── Tree Widget ── */
QTreeWidget {
    background-color: #111111;
    color: #ffffff;
    border: 1px solid #2a2a2a;
    alternate-background-color: #161616;
    gridline-color: #1e1e1e;
    outline: none;
}
QTreeWidget::item {
    padding: 4px 2px;
    border-bottom: 1px solid #1e1e1e;
}
QTreeWidget::item:selected {
    background-color: #e10600;
    color: #ffffff;
}
QTreeWidget::item:hover:!selected {
    background-color: #222222;
}
QHeaderView::section {
    background-color: #0f0f0f;
    color: #888888;
    border: none;
    border-bottom: 1px solid #2a2a2a;
    padding: 6px 8px;
    font-weight: bold;
    font-size: 11px;
    letter-spacing: 1px;
    text-transform: uppercase;
}
QHeaderView {
    background-color: #0f0f0f;
}

/* ── Scroll Bars ── */
QScrollBar:vertical {
    background-color: #111111;
    width: 8px;
    border: none;
    margin: 0;
}
QScrollBar::handle:vertical {
    background-color: #333333;
    border-radius: 4px;
    min-height: 24px;
}
QScrollBar::handle:vertical:hover {
    background-color: #e10600;
}
QScrollBar::add-line:vertical,
QScrollBar::sub-line:vertical {
    height: 0;
    background: none;
}
QScrollBar:horizontal {
    background-color: #111111;
    height: 8px;
    border: none;
    margin: 0;
}
QScrollBar::handle:horizontal {
    background-color: #333333;
    border-radius: 4px;
    min-width: 24px;
}
QScrollBar::handle:horizontal:hover {
    background-color: #e10600;
}
QScrollBar::add-line:horizontal,
QScrollBar::sub-line:horizontal {
    width: 0;
    background: none;
}

/* ── Scroll Area ── */
QScrollArea {
    border: none;
    background-color: #0f0f0f;
}

/* ── Group Box ── */
QGroupBox {
    color: #888888;
    border: 1px solid #2a2a2a;
    border-radius: 4px;
    margin-top: 12px;
    padding-top: 8px;
    font-weight: bold;
    font-size: 11px;
    letter-spacing: 1px;
}
QGroupBox::title {
    subcontrol-origin: margin;
    subcontrol-position: top left;
    padding: 0 6px;
    color: #888888;
}

/* ── Line Edit ── */
QLineEdit {
    background-color: #1a1a1a;
    color: #ffffff;
    border: 1px solid #2a2a2a;
    border-radius: 4px;
    padding: 4px 8px;
    min-height: 26px;
}
QLineEdit:focus {
    border-color: #e10600;
}
QLineEdit::placeholder {
    color: #555555;
}

/* ── Dialog Button Box ── */
QDialogButtonBox QPushButton {
    min-width: 80px;
}

/* ── Status Bar ── */
QStatusBar {
    background-color: #111111;
    color: #888888;
    border-top: 1px solid #2a2a2a;
    font-size: 12px;
}
QStatusBar QLabel {
    color: #888888;
    padding: 0 8px;
}

/* ── Message Box ── */
QMessageBox {
    background-color: #1a1a1a;
}
QMessageBox QLabel {
    color: #ffffff;
}

/* ── Progress Dialog ── */
QProgressDialog {
    background-color: #1a1a1a;
    color: #ffffff;
}
QProgressBar {
    background-color: #111111;
    border: 1px solid #2a2a2a;
    border-radius: 3px;
    text-align: center;
    color: #ffffff;
}
QProgressBar::chunk {
    background-color: #e10600;
    border-radius: 3px;
}

/* ── Frame ── */
QFrame[frameShape="4"],
QFrame[frameShape="5"] {
    color: #2a2a2a;
}
"""
