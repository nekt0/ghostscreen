"""Exercise the desktop detector and its two recovery policies without a camera."""
from pathlib import Path

import cv2
import numpy as np

from camera import Detector, MODES
from guard import Guard

SAMPLES = Path(__file__).parent / "assets" / "samples"


def load_frame(path):
    # Reading bytes first also works when the Windows path contains Unicode.
    image = cv2.imdecode(np.frombuffer(path.read_bytes(), dtype=np.uint8), cv2.IMREAD_COLOR)
    if image is None:
        raise ValueError(f"Cannot decode {path.name}")
    return image


def run(folder=SAMPLES):
    frames = [load_frame(folder / name) for name in ("solo.jpg", "pair.jpg")]
    for mode, threshold in MODES:
        detector = Detector(threshold)
        solo, pair = (detector.count(frame) for frame in frames)
        states = []
        for automatic in (False, True):
            guard = Guard(automatic, 0)
            guard.observe(solo, 0)
            before = guard.covered
            guard.observe(pair, 0.1)
            triggered = guard.covered
            # Repeat the single-face count every 100 ms for two seconds.
            for tick in range(2, 23):
                guard.observe(solo, tick / 10)
            states.append((before, triggered, guard.covered))
        yield mode, threshold, solo, pair, states


def main():
    print("GhostScreen  /  Local image check  /  Camera off")
    print("Mode          Cutoff    Solo   Pair    Manual +2s   Auto +2s")
    ok = True
    try:
        for mode, threshold, solo, pair, states in run():
            manual, auto = ["covered" if end else "visible" for _, _, end in states]
            print(f"{mode:<13} {threshold:.2f}      {solo:>2}     {pair:>2}    {manual:<13}{auto}")
            ok &= (solo, pair) == (1, 2) and states == [
                (False, True, True), (False, True, False)]
    except (OSError, ValueError, cv2.error) as exc:
        print(f"Unable to run samples. Check the image files and YuNet model. {exc}")
        return 1
    if not ok:
        print("Unexpected counts or screen states. Run Start.cmd --check for details.")
        return 1
    print("PASS  /  Both images and both recovery modes matched in all three presets.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
