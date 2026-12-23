"""GhostScreen for Windows. The camera starts only after a user action."""
import ctypes
import sys
from ctypes import wintypes
from time import monotonic

from PySide6.QtCore import Qt, QTimer, QRect
from PySide6.QtGui import QColor, QIcon, QPainter, QPixmap, QPen
from PySide6.QtWidgets import (QApplication, QMainWindow, QWidget, QLabel, QComboBox,
                               QCheckBox, QPushButton, QVBoxLayout, QHBoxLayout, QFrame)
from camera import Camera
from guard import Guard

MINT = "#85f5c1"
HOTKEY = 0x4748


def ghost():
    pix = QPixmap(44, 44)
    pix.fill(Qt.transparent)
    p = QPainter(pix)
    for y, row in enumerate(("00111100", "01111110", "11111111", "11011011",
                             "11011011", "11111111", "11111111", "11011011", "10000001")):
        for x, c in enumerate(row):
            if c == "1":
                p.fillRect(2+x*5, y*5, 5, 5, QColor(MINT))
    p.end()
    return pix


class Sensor(QWidget):
    """Count indicator only. No live video or biometric landmarks."""
    def __init__(self):
        super().__init__()
        self.setFixedSize(108, 92)
        self.faces = None

    def paintEvent(self, event):
        p = QPainter(self)
        p.setRenderHint(QPainter.Antialiasing)
        col = QColor("#65717c" if self.faces is None else MINT)
        p.setPen(QPen(col, 2))
        for x, dx in [(10, 1), (98, -1)]:
            for y, dy in [(8, 1), (84, -1)]:
                p.drawLine(x, y, x+dx*12, y)
                p.drawLine(x, y, x, y+dy*12)
        for x in ([54] if not self.faces or self.faces == 1 else [34, 74]):
            p.drawEllipse(QRect(x-10, 25, 20, 20))
            p.drawArc(QRect(x-17, 52, 34, 30), 0, 180*16)
        p.end()


class Curtain(QWidget):
    def __init__(self, screen, stop, test=False):
        super().__init__(None, Qt.FramelessWindowHint | Qt.WindowStaysOnTopHint | Qt.Tool)
        self.stop = stop
        self.setStyleSheet("background: black; color: #aaa;")
        self.setCursor(Qt.BlankCursor)
        self.setScreen(screen)
        self.setGeometry(screen.geometry())
        if test:
            layout = QVBoxLayout(self)
            layout.addWidget(QLabel("GhostScreen    /    3 second test"), alignment=Qt.AlignCenter)

    def mouseDoubleClickEvent(self, event):
        self.stop()

    def keyPressEvent(self, event):
        if event.key() == Qt.Key_Escape:
            self.stop()

    def closeEvent(self, event):
        event.ignore()
        QTimer.singleShot(0, self.stop)


def label(text, style):
    item = QLabel(text)
    item.setStyleSheet(style)
    return item


class Dashboard(QMainWindow):
    def __init__(self):
        super().__init__()
        self.worker = self.policy = None
        self.covers = []
        self.error_text = ""
        self.test_end = None
        self.hotkey = False
        self.setWindowTitle("GhostScreen")
        self.setWindowIcon(QIcon(ghost()))
        self.setWindowFlags(self.windowFlags() & ~Qt.WindowMaximizeButtonHint)
        self.setStyleSheet("""
            QMainWindow, QWidget#body {background:#101216;}
            QWidget {color:#f5f7fc; font: 14px 'Segoe UI';}
            QCheckBox {spacing:9px; font-weight:600;}
            QCheckBox::indicator {width:16px;height:16px;border:1px solid #677382;border-radius:4px;}
            QCheckBox::indicator:checked {background:#85f5c1;border-color:#85f5c1;}
            QPushButton, QComboBox {background:#23272e;border:1px solid #343943;
                padding:10px;border-radius:8px;font-weight:600;}
            QComboBox QAbstractItemView {background:#23272e;selection-background-color:#3a4845;}
            QPushButton:hover, QComboBox:hover {border-color:#85f5c1;}
            QPushButton:disabled, QComboBox:disabled, QCheckBox:disabled {color:#86909b;}
            QPushButton#start {background:#85f5c1;color:#0a1c16;border:none;font-size:16px;}
            QPushButton#start:hover {background:#aeffdb;}
            QFrame#panel {background:#1b2026;border-radius:13px;}
        """)
        body = QWidget(objectName="body")
        self.setCentralWidget(body)
        col = QVBoxLayout(body)
        col.setContentsMargins(26, 24, 26, 24)
        col.setSpacing(0)
        header = QHBoxLayout()
        icon = QLabel()
        icon.setPixmap(ghost())
        header.addWidget(icon)
        header.addSpacing(6)
        header.addWidget(label("GhostScreen", "font-size:27px;font-weight:700;"))
        header.addStretch()
        header.addWidget(label("ON DEVICE", "font-size:11px;letter-spacing:2px;color:#85f5c1;font-weight:700;"))
        col.addLayout(header)
        col.addSpacing(24)
        panel = QFrame(objectName="panel")
        info = QHBoxLayout(panel)
        info.setContentsMargins(15, 19, 16, 19)
        self.sensor = Sensor()
        info.addWidget(self.sensor)
        info.addSpacing(13)
        copy = QVBoxLayout()
        self.status = label("Camera off", "font-size:22px;font-weight:650;")
        self.detail = label("Two faces in view will turn all your displays black.", "color:#b7c0ca;")
        self.detail.setWordWrap(True)
        self.detail.setFixedWidth(270)
        self.detail.setMinimumHeight(57)
        copy.addStretch()
        copy.addWidget(self.status)
        copy.addWidget(self.detail)
        copy.addStretch()
        info.addLayout(copy)
        col.addWidget(panel)
        col.addSpacing(22)
        settings = QHBoxLayout()
        settings.setSpacing(12)
        self.cam = QComboBox()
        self.cam.addItems(["Default (0)", "Camera 1", "Camera 2", "Camera 3"])
        self.mode = QComboBox()
        self.mode.addItems(["Balanced", "Sensitive", "Strict"])
        for name, combo in (("CAMERA", self.cam), ("DETECTION", self.mode)):
            box = QVBoxLayout()
            box.setSpacing(7)
            box.addWidget(label(name, "font-size:11px;font-weight:700;letter-spacing:1.5px;color:#a6b2c1;"))
            combo.setAccessibleName(name)
            box.addWidget(combo)
            settings.addLayout(box, 1)
        col.addLayout(settings)
        col.addSpacing(21)
        self.auto = QCheckBox("Auto-reveal after 2 seconds with one face")
        col.addWidget(self.auto)
        col.addSpacing(5)
        col.addWidget(label("       Any single face can restore the screen in this mode.", "font-size:13px;color:#afb8c4;"))
        col.addSpacing(24)
        actions = QHBoxLayout()
        actions.setSpacing(12)
        self.start = QPushButton("Start protection", objectName="start")
        self.demo = QPushButton("Test 3 sec")
        self.start.clicked.connect(self.toggle)
        self.demo.clicked.connect(self.test)
        for btn, stretch in ((self.start, 2), (self.demo, 1)):
            btn.setFixedHeight(49)
            btn.setCursor(Qt.PointingHandCursor)
            actions.addWidget(btn, stretch)
        col.addLayout(actions)
        col.addSpacing(17)
        self.hint = label("Double-click the black screen to stop.", "font-size:13px;color:#dae0e7;")
        col.addWidget(self.hint)
        col.addSpacing(6)
        col.addWidget(label("No recording    /    No uploads    /    No face identification", "font-size:13px;color:#9daab9;"))
        self.setFixedWidth(498)
        self.setFixedHeight(self.sizeHint().height())
        self.timer = QTimer(self)
        self.timer.setInterval(100)
        self.timer.timeout.connect(self.poll)
        QApplication.instance().screenAdded.connect(self.refresh)
        QApplication.instance().screenRemoved.connect(self.refresh)

    def register(self, enabled):
        if sys.platform == "win32":
            handle = wintypes.HWND(int(self.winId()))
            api = ctypes.windll.user32
            if enabled and not self.hotkey:
                self.hotkey = bool(api.RegisterHotKey(handle, HOTKEY, 0x4006, 0x7A))
            elif self.hotkey and not enabled:
                api.UnregisterHotKey(handle, HOTKEY)
                self.hotkey = False
        self.hint.setText("Stop   /   Ctrl + Shift + F11 or double-click the black screen"
                          if self.hotkey else "Double-click the black screen to stop.")

    def nativeEvent(self, typ, message):
        if sys.platform == "win32" and typ == b"windows_generic_MSG":
            msg = wintypes.MSG.from_address(int(message))
            if msg.message == 0x0312 and msg.wParam == HOTKEY:
                self.stop()
                return True, 0
        return super().nativeEvent(typ, message)

    def controls(self, active):
        for widget in (self.cam, self.mode, self.auto, self.demo):
            widget.setEnabled(not active)
        self.start.setText("Stop protection" if active else "Start protection")
        self.register(active)
        self.timer.start() if active else self.timer.stop()

    def toggle(self):
        if self.timer.isActive():
            self.stop()
            return
        self.controls(True)
        self.status.setText("Starting camera")
        self.detail.setText("Allow camera access if Windows asks.")
        self.deadline = monotonic() + 12
        self.worker = Camera(self.cam.currentIndex(), (0.72, 0.60, 0.85)[self.mode.currentIndex()])
        self.worker.result.connect(self.observed, Qt.QueuedConnection)
        self.worker.error.connect(self.error, Qt.QueuedConnection)
        self.worker.thread.start()

    def observed(self, count, when):
        if self.worker is None or self.sender() != self.worker:
            return
        if self.policy is None:
            self.policy = Guard(self.auto.isChecked(), when)
        self.policy.observe(count, when)
        if self.policy.failed or monotonic() - when >= 3:
            self.fail("Camera stalled. Protection stopped.")
            return
        self.sensor.faces = count
        self.sensor.update()
        self.status.setText("Screen hidden" if self.policy.covered else
                            ("One face in view" if count else "No face in view"))
        self.detail.setText("Camera on. Minimize to keep running. Closing stops protection." if count else
                            "Camera on. Check your position. Two visible faces trigger the cover.")
        if self.policy.covered:
            self.cover()
        else:
            self.clear()

    def poll(self):
        now = monotonic()
        if self.test_end is not None:
            if now >= self.test_end:
                self.stop()
        elif self.policy is not None:
            self.policy.watchdog(now)
            if self.policy.failed and not self.error_text:
                self.fail("Camera stalled. Check your webcam before restarting.")
        elif now > self.deadline:
            self.fail("Timed out. Check camera permissions and try again.")

    def test(self):
        self.controls(True)
        self.test_end = monotonic() + 3
        self.cover()

    def error(self, message):
        if self.worker is not None and self.sender() == self.worker:
            self.fail(message)

    def fail(self, message):
        self.error_text = message
        if self.policy is None:
            self.stop()
            return
        self.policy.fail()
        self.release()
        self.cover()

    def refresh(self, *_):
        if self.covers:
            self.cover(force=True)

    def cover(self, force=False):
        if self.covers and not force:
            return
        old, self.covers = self.covers, []
        for screen in QApplication.screens():
            window = Curtain(screen, self.stop, self.test_end is not None)
            self.covers.append(window)
            screen.geometryChanged.connect(window.setGeometry)
            window.showFullScreen()
            window.raise_()
        for window in old:
            window.hide()
            window.deleteLater()

    def clear(self):
        for window in self.covers:
            window.hide()
            window.deleteLater()
        self.covers.clear()

    def release(self):
        if self.worker:
            self.worker.cancel.set()
            self.worker = None

    def stop(self):
        self.controls(False)
        self.test_end = self.policy = None
        self.release()
        self.clear()
        self.sensor.faces = None
        self.sensor.update()
        self.status.setText("Camera unavailable" if self.error_text else "Camera off")
        self.detail.setText(self.error_text or "Two faces in view will turn all your displays black.")
        self.error_text = ""

    def closeEvent(self, event):
        self.stop()
        event.accept()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = Dashboard()
    window.show()
    sys.exit(app.exec())
