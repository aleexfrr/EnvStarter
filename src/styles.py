QSS_MAIN = """
QWidget {
    background-color: #0b1220;
    color: #e2e8f0;
    font-family: "Segoe UI", sans-serif;
    font-size: 10pt;
}

QFrame#Card {
    background-color: #111c2e;
    border: 1px solid #243247;
    border-radius: 10px;
}

QLabel#AppTitle {
    font-size: 13pt;
    font-weight: 700;
    color: #ffffff;
    background: transparent;
}

QLabel#AppSubtitle {
    color: #8aa0bd;
    font-size: 9pt;
    background: transparent;
}

QLabel#SectionTitle {
    font-size: 10pt;
    font-weight: 700;
    color: #ffffff;
    background: transparent;
}

QLabel#SectionHint {
    font-size: 8.5pt;
    color: #7c93b3;
    background: transparent;
}

QLabel#Counter {
    color: #8aa0bd;
    font-size: 9pt;
    background: transparent;
}

QPushButton {
    background-color: #1e293b;
    border: 1px solid #334155;
    border-radius: 8px;
    padding: 8px 14px;
    color: #e2e8f0;
    font-size: 9pt;
    font-weight: 600;
}

QPushButton:hover {
    background-color: #273449;
    border-color: #475569;
}

QPushButton:disabled {
    background-color: #131c2b;
    color: #4b5d78;
    border-color: #1f2d42;
}

QPushButton#Primary {
    background-color: #2563eb;
    border: 1px solid #3b82f6;
    color: #ffffff;
    font-size: 11pt;
    font-weight: 700;
    padding: 11px 16px;
}

QPushButton#Primary:hover {
    background-color: #3b82f6;
}

QPushButton#Success {
    background-color: #059669;
    border: 1px solid #10b981;
    color: #ffffff;
}

QPushButton#Success:hover {
    background-color: #10b981;
}

QPushButton#Danger {
    background-color: #7f1d1d;
    border: 1px solid #dc2626;
    color: #fecaca;
}

QPushButton#Danger:hover {
    background-color: #991b1b;
}

QPushButton#Ghost {
    background-color: transparent;
    border: 1px solid #243247;
    color: #8aa0bd;
    padding: 5px 10px;
    font-size: 8.5pt;
}

QPushButton#Ghost:hover {
    background-color: #17243a;
    color: #e2e8f0;
}

QComboBox {
    background-color: #0f1a2b;
    border: 1px solid #2b3b52;
    border-radius: 6px;
    padding: 6px 10px;
    color: #e2e8f0;
    font-size: 10pt;
}

QComboBox::drop-down {
    border: none;
    width: 24px;
}

QComboBox QAbstractItemView {
    background-color: #0f1a2b;
    border: 1px solid #2b3b52;
    selection-background-color: #1b2a42;
    color: #e2e8f0;
    font-size: 10pt;
    outline: none;
}

QScrollArea {
    border: none;
    background: transparent;
}

QWidget#ScrollContent {
    background: transparent;
}

QFrame#AppRow {
    background-color: #0f1a2b;
    border: 1px solid #1f2d42;
    border-radius: 8px;
}

QFrame#AppRow:hover {
    background-color: #132033;
    border-color: #2b3b52;
}

QCheckBox {
    background: transparent;
    spacing: 10px;
    color: #e2e8f0;
    font-size: 10pt;
    font-weight: 500;
    padding: 2px 0;
}

QCheckBox:hover {
    color: #ffffff;
}

QCheckBox::indicator {
    width: 18px;
    height: 18px;
    border-radius: 5px;
    border: 1.5px solid #3b4d68;
    background-color: #0b1220;
}

QCheckBox::indicator:hover {
    border-color: #60a5fa;
    background-color: #12203a;
}

QCheckBox::indicator:checked {
    background-color: #2563eb;
    border: 1.5px solid #60a5fa;
}

QCheckBox::indicator:checked:hover {
    background-color: #3b82f6;
    border-color: #93c5fd;
}

QScrollBar:vertical {
    background: transparent;
    width: 8px;
    margin: 4px 2px 4px 2px;
}

QScrollBar::handle:vertical {
    background: #2b3b52;
    min-height: 28px;
    border-radius: 4px;
}

QScrollBar::handle:vertical:hover {
    background: #3f5678;
}

QScrollBar::handle:vertical:pressed {
    background: #2563eb;
}

QScrollBar::add-line:vertical,
QScrollBar::sub-line:vertical {
    height: 0px;
    background: none;
    border: none;
}

QScrollBar::add-page:vertical,
QScrollBar::sub-page:vertical {
    background: transparent;
}

QScrollBar:horizontal {
    background: transparent;
    height: 8px;
    margin: 2px 4px 2px 4px;
}

QScrollBar::handle:horizontal {
    background: #2b3b52;
    min-width: 28px;
    border-radius: 4px;
}

QScrollBar::handle:horizontal:hover {
    background: #3f5678;
}

QScrollBar::add-line:horizontal,
QScrollBar::sub-line:horizontal {
    width: 0px;
    background: none;
    border: none;
}

QScrollBar::add-page:horizontal,
QScrollBar::sub-page:horizontal {
    background: transparent;
}
"""


# Estilos específicos para el diálogo de añadir/editar (ConfigDialog)
QSS_DIALOG = """
QDialog {
    background-color: #0b1220;
    color: #e2e8f0;
    font-family: "Segoe UI", sans-serif;
    font-size: 10pt;
}

QLabel {
    color: #cbd5e1;
    background: transparent;
    font-weight: 600;
}

QLineEdit {
    background-color: #0f1a2b;
    border: 1px solid #2b3b52;
    border-radius: 6px;
    padding: 6px 10px;
    color: #e2e8f0;
    font-size: 10pt;
    selection-background-color: #2563eb;
}

QLineEdit:hover {
    border-color: #3b4d68;
}

QLineEdit:focus {
    border-color: #3b82f6;
}

QPushButton {
    background-color: #1e293b;
    border: 1px solid #334155;
    border-radius: 8px;
    padding: 8px 14px;
    color: #e2e8f0;
    font-size: 9pt;
    font-weight: 600;
}

QPushButton:hover {
    background-color: #273449;
    border-color: #475569;
}

QPushButton#Primary {
    background-color: #2563eb;
    border: 1px solid #3b82f6;
    color: #ffffff;
}

QPushButton#Primary:hover {
    background-color: #3b82f6;
}

QPushButton#Danger {
    background-color: #7f1d1d;
    border: 1px solid #dc2626;
    color: #fecaca;
}

QPushButton#Danger:hover {
    background-color: #991b1b;
}

QComboBox {
    background-color: #0f1a2b;
    border: 1px solid #2b3b52;
    border-radius: 6px;
    padding: 6px 10px;
    color: #e2e8f0;
    font-size: 10pt;
}

QComboBox QAbstractItemView {
    background-color: #0f1a2b;
    border: 1px solid #2b3b52;
    selection-background-color: #1b2a42;
    color: #e2e8f0;
    font-size: 10pt;
    outline: none;
}
"""