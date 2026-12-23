"""Test without opening a camera or placing windows on the desktop."""
import os
os.environ["QT_QPA_PLATFORM"] = "offscreen"

import unittest
from tempfile import TemporaryDirectory
import samples
from hashlib import sha256
from pathlib import Path
from time import monotonic
from unittest.mock import Mock, patch

import cv2
import numpy as np
from PySide6.QtCore import Qt
from PySide6.QtWidgets import QApplication
from PySide6.QtTest import QTest

from camera import Camera, Detector
from guard import Guard
from ghostscreen import Dashboard


class Logic(unittest.TestCase):
    def test_samples_without_capture(self):
        with patch("cv2.VideoCapture", side_effect=AssertionError("unexpected camera use")):
            rows = list(samples.run())
        self.assertEqual([row[0:2] for row in rows],
                         [("Balanced", 0.72), ("Sensitive", 0.60), ("Strict", 0.85)])
        for mode, _, solo, pair, states in rows:
            with self.subTest(mode=mode):
                self.assertEqual((solo, pair), (1, 2))
                self.assertEqual(states, [(False, True, True), (False, True, False)])

    def test_unreadable_sample(self):
        with TemporaryDirectory() as directory:
            path = Path(directory) / "solo.jpg"
            path.write_bytes(b"invalid jpeg")
            with self.assertRaisesRegex(ValueError, "solo.jpg"):
                samples.load_frame(path)
            with self.assertRaises(FileNotFoundError):
                samples.load_frame(path.parent / "missing.jpg")

    def test_manual(self):
        g = Guard(False, 0)
        for count in (0, 1, 1):
            g.observe(count, 0.1)
            self.assertFalse(g.covered)
        g.observe(2, 0.2)
        self.assertTrue(g.covered)
        for i in range(3, 50):
            g.observe(1, i/10)
        self.assertTrue(g.covered)
        self.assertFalse(g.failed)

    def test_reveal(self):
        g = Guard(True, 0)
        g.observe(3, 0.1)
        for i in range(2, 22):
            g.observe(1, i/10)
        self.assertTrue(g.covered)
        g.observe(0, 2.2)
        g.observe(1, 2.3)
        g.observe(1, 4.5)
        self.assertTrue(g.covered)
        for i in range(46, 66):
            g.observe(1, i/10)
        self.assertFalse(g.covered)

    def test_stall(self):
        g = Guard(True, 0)
        g.watchdog(3)
        for i in range(31, 60):
            g.observe(1, i/10)
        self.assertTrue(g.covered and g.failed)

    def test_model(self):
        self.assertEqual(Detector().count(np.zeros((480, 640, 3), dtype=np.uint8)), 0)

    def test_model_matches_opencv_zoo(self):
        model = (Path(__file__).parent / "models" / "yunet" / "yunet.onnx").read_bytes()
        self.assertEqual(sha256(model).hexdigest(),
                         "8f2383e4dd3cfbb4553ea8718107fc0423210dc964f9f4280604804ed2552fa4")

    def test_gap_restarts_reveal(self):
        g = Guard(True, 10)
        g.observe(2, 10)
        for t in [10.1, 10.5, 10.9, 11.3, 12.2, 12.6]:
            g.observe(1, t)
        self.assertTrue(g.covered)
        for t in [13, 13.4, 13.8, 14.3]:
            g.observe(1, t)
        self.assertFalse(g.covered)

    def test_stale_detection_does_not_reset_the_clock(self):
        g = Guard(True, 10)
        g.observe(2, 10)
        g.observe(1, 10.4)
        g.observe(0, 10.1)
        self.assertEqual((g.last, g.solo_since), (10.4, 10.4))
        self.assertTrue(g.covered)


class Interface(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.app = QApplication.instance() or QApplication([])

    def setUp(self):
        self.ui = Dashboard()
        self.ui.register = Mock()
        self.ui.show()
        self.addCleanup(self.ui.close)

    def test_demo(self):
        self.ui.demo.click()
        self.assertIsNone(self.ui.worker)
        self.assertTrue(self.ui.covers)
        self.ui.test_end = 0
        self.ui.poll()
        self.assertFalse(self.ui.covers)

    def test_camera_closed_until_explicit_start(self):
        with patch.object(cv2, "VideoCapture") as open_camera:
            self.ui.demo.click()
            self.ui.stop()
            self.app.processEvents()
            open_camera.assert_not_called()
            self.assertFalse(self.ui.auto.isChecked())
            self.assertIsNone(self.ui.worker)

    def test_initial_failure_allows_retry(self):
        worker = Camera(0, 0.72)
        with patch.object(worker.thread, "start"), patch("ghostscreen.Camera", return_value=worker):
            self.ui.start.click()
        worker.error.emit("Access denied")
        self.app.processEvents()
        self.assertFalse(self.ui.timer.isActive())
        self.assertFalse(self.ui.covers)
        self.assertTrue(self.ui.cam.isEnabled())
        self.assertEqual(self.ui.detail.text(), "Access denied")

    def test_manual_mode_stays_hidden_on_return(self):
        worker = Camera(0, 0.72)
        with patch.object(worker.thread, "start"), patch("ghostscreen.Camera", return_value=worker):
            self.ui.start.click()
        t = monotonic()
        worker.result.emit(2, t)
        for i in range(1, 27):
            worker.result.emit(1, t + i / 10)
        self.app.processEvents()
        self.assertTrue(self.ui.covers)
        self.ui.stop()
        self.assertFalse(self.ui.covers)

    def test_recovery(self):
        worker = Camera(0, 0.72)
        with patch.object(worker.thread, "start"), patch("ghostscreen.Camera", return_value=worker):
            self.ui.start.click()
        worker.result.emit(2, monotonic())
        self.app.processEvents()
        self.assertEqual(len(self.ui.covers), len(self.app.screens()))
        QTest.mouseDClick(self.ui.covers[0], Qt.LeftButton)
        self.assertFalse(self.ui.covers)
        self.assertTrue(worker.cancel.is_set())
        worker.result.emit(2, monotonic())
        self.app.processEvents()
        self.assertFalse(self.ui.covers)

    def test_camera_lost(self):
        worker = Camera(0, 0.72)
        with patch.object(worker.thread, "start"), patch("ghostscreen.Camera", return_value=worker):
            self.ui.toggle()
        worker.result.emit(1, monotonic())
        worker.error.emit("Camera lost")
        self.app.processEvents()
        self.assertTrue(self.ui.covers)
        self.ui.stop()
        self.assertEqual(self.ui.detail.text(), "Camera lost")

    def test_thread(self):
        cap = Mock()
        cap.read.side_effect = [(True, np.zeros((300, 400, 3), np.uint8)), (False, None)]
        with patch.object(cv2, "VideoCapture", return_value=cap):
            self.ui.start.click()
            self.ui.worker.thread.join(timeout=5)
            self.app.processEvents()
            self.assertTrue(self.ui.covers)
            cap.release.assert_called_once()


if __name__ == "__main__":
    unittest.main()
