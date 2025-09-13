from PySide6.QtWidgets import QWidget, QVBoxLayout, QPushButton, QLabel, QApplication
from PySide6.QtCore import Qt, QTimer
from src.utils.paste import copy_and_paste

CARD_STYLE = """
QWidget { background: #101316; color: #E6E8EA; border: 1px solid #2A2F34; border-radius: 12px; }
QPushButton { background: #1F242A; color: #E6E8EA; padding: 10px; border-radius: 8px; text-align: left; }
QPushButton:hover { background: #2A3036; }
QLabel { color: #9AA4AF; }
"""


class SuggestionOverlay(QWidget):
    def __init__(self, settings):
        super().__init__()
        self.settings = settings
        self.setWindowFlags(
            Qt.Tool | Qt.FramelessWindowHint | Qt.WindowStaysOnTopHint | Qt.NoDropShadowWindowHint
        )
        self.setAttribute(Qt.WA_TranslucentBackground)
        self.setStyleSheet(CARD_STYLE)

        self.v = QVBoxLayout(self)
        self.title = QLabel("Teams 對話建議（點擊可貼上）")
        self.v.addWidget(self.title)

        self.btns = []
        for _ in range(3):
            b = QPushButton("...")
            b.clicked.connect(lambda _, idx=len(self.btns): self.on_click(idx))
            self.v.addWidget(b)
            self.btns.append(b)

        self.resize(520, 260)
        self.move_to_bottom_right()
        self.hide()

    def move_to_bottom_right(self):
        screen = QApplication.primaryScreen().geometry()
        x = screen.width() - self.width() - 24
        y = screen.height() - self.height() - 24
        self.move(x, y)

    def show_suggestions(self, suggestions):
        for i, item in enumerate(suggestions[:3]):
            tone = item.get("tone", "建議")
            risk = item.get("risk_level", "low")
            text = item.get("reply", "...")
            self.btns[i].setText(f"[{tone} / {risk}]\n{text}")
        self.show()
        self.raise_()
        self.activateWindow()
        QTimer.singleShot(10000, self.hide)
        self._current = suggestions

    def on_click(self, idx):
        if not hasattr(self, "_current"):
            return
        if idx >= len(self._current):
            return
        text = self._current[idx].get("reply", "")
        copy_and_paste(text, auto_send=self.settings.AUTO_SEND)
        self.hide()
