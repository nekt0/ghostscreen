<p align="center">
  <a href="#quick-start"><img src="assets/ghostscreen.png" width="100%" alt="GhostScreen — Two faces. Lights out. A desktop privacy curtain by @Nekt_0."></a>
</p>

<p align="center">
  <strong>When your webcam spots a second face, GhostScreen covers every monitor in black.</strong><br>
  Runs locally on Windows. No account, video recording or uploads.
</p>

<p align="center">
  <a href="https://github.com/nekt0/ghostscreen/archive/refs/heads/main.zip"><img alt="Download ZIP" src="assets/download.svg" height="42"></a>
  &nbsp;
  <a href="#watch-the-tour"><img alt="Watch tour" src="assets/watch.svg" height="42"></a>
  &nbsp;
  <a href="https://x.com/intent/follow?screen_name=Nekt_0"><img alt="Follow @Nekt_0 on X" src="assets/follow.svg" height="42"></a>
</p>

<p align="center">
  <a href="#quick-start">Quick start</a> &nbsp; · &nbsp;
  <a href="#try-the-detector">Try the detector</a> &nbsp; · &nbsp;
  <a href="#controls">Controls</a> &nbsp; · &nbsp;
  <a href="#camera-placement">Camera placement</a> &nbsp; · &nbsp;
  <a href="#how-it-works">How it works</a> &nbsp; · &nbsp;
  <a href="#privacy">Privacy</a> &nbsp; · &nbsp;
  <a href="docs/troubleshooting.md">Help</a>
</p>

<img src="assets/curtain.gif" width="100%" alt="Illustrated sequence. One person works at two displays. A second face enters view and both screens go black. The screens stay covered until a double-click stops protection.">

## Watch the tour

**52 seconds · 1080p · Sound off** &nbsp; [Four individual clips](docs/videos.md) &nbsp; · &nbsp; [Open the full MP4](https://github.com/user-attachments/assets/78aecb5e-d33f-4d8c-a286-b749397bac10)

https://github.com/user-attachments/assets/78aecb5e-d33f-4d8c-a286-b749397bac10

| Start | Watch a chapter | What to look for |
| ---: | --- | --- |
| 0:00 | [First run](docs/videos.md#first-run) · 14 s | Test every display before granting camera access. |
| 0:14 | [A second face](docs/videos.md#a-second-face) · 13 s | See the boxes YuNet found on two sample photos. |
| 0:27 | [Two ways back](docs/videos.md#two-ways-back) · 14 s | Watch a second face interrupt the two-second timer. |
| 0:41 | [Camera loss](docs/videos.md#camera-loss) · 11 s | Get the desktop back and restart after a disconnect. |

The tour uses the app’s interface, generated photos and illustrated monitors. [Open the offline clips](assets/video) for a copy you can play locally.

## Quick start

You'll need Windows 10 or 11 on x64 and [64-bit Python](https://www.python.org/downloads/windows/) 3.11, 3.12 or 3.13. You can test the displays and [run the detector](#try-the-detector) before connecting a webcam.

1. **[Download GhostScreen](https://github.com/nekt0/ghostscreen/archive/refs/heads/main.zip)** and extract the entire ZIP. Double-click **Start.cmd**. The first run installs [four packages](requirements.txt) in a local `.venv`. The face detector is included. Later launches work offline.
2. **Try it without the camera.** Click **Test 3 sec**. Check that every monitor goes black. Wait three seconds or double-click a covered screen to return.
3. **Click Start protection.** Grant camera access if prompted. Wait for **One face in view** before minimizing. Closing GhostScreen stops monitoring.

> [!TIP]
> **Double-click any black screen to stop protection.** You can also press <kbd>Ctrl</kbd> + <kbd>Shift</kbd> + <kbd>F11</kbd> if the app shows that shortcut. Click **Start protection** again to resume.

<details>
<summary><strong>Prefer PowerShell? Run from source</strong></summary>

```powershell
git clone https://github.com/nekt0/ghostscreen.git
cd ghostscreen
.\Start.cmd
```

To choose your own environment, run these commands from the repository root.

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install --only-binary=:all: -r requirements.txt
.\.venv\Scripts\python.exe ghostscreen.py
```

</details>

## Try the detector

Run the same two images from the tour through the bundled [YuNet model](models/yunet). Open PowerShell in the extracted folder and run this command.

```powershell
.\Start.cmd --samples
```

<table>
  <tr>
    <td width="50%"><img src="assets/samples/solo.jpg" width="100%" alt="Generated sample showing one person working at a desk"></td>
    <td width="50%"><img src="assets/samples/pair.jpg" width="100%" alt="Generated sample showing the same person with a coworker visible on the right"></td>
  </tr>
  <tr>
    <td align="center"><b>01 · One face</b><br>The desktop stays visible.</td>
    <td align="center"><b>02 · Two faces</b><br>The guard requests a cover.</td>
  </tr>
</table>

**What happens next?** The [sample runner](samples.py) counts both photos, then sends the one-face count to the guard every 100 ms for two seconds. It uses the same presets as the desktop app. The camera stays off and no windows appear.

| Preset | First photo | Second photo | Manual after 2 s | Auto after 2 s |
| --- | :---: | :---: | :---: | :---: |
| Balanced | 1 | 2 | Covered | Visible |
| Sensitive | 1 | 2 | Covered | Visible |
| Strict | 1 | 2 | Covered | Visible |

These results describe the two included photos. Lighting, distance and camera angle change what the detector can see. [Watch the detection clip](docs/videos.md#a-second-face) or [try your own setup](docs/field-guide.md).

## Controls

<table>
  <tr>
    <td width="50%"><img src="assets/dashboard.png" width="100%" alt="Dashboard at startup, with the camera off and auto-reveal unchecked"></td>
    <td width="50%"><img src="assets/armed.png" width="100%" alt="Dashboard with a single face in view and the Stop protection button active"></td>
  </tr>
  <tr>
    <td align="center"><b>Before you start</b><br>Choose a camera and sensitivity.</td>
    <td align="center"><b>While monitoring</b><br>Minimize to keep it running.</td>
  </tr>
</table>

The dashboard shows a status indicator. The right screenshot uses a one-face test signal. Stop protection before changing the camera, sensitivity or recovery mode.

| Detection | Confidence threshold | When to try it |
| :--- | :---: | :--- |
| **Balanced** | 0.72 | Start here in normal lighting. |
| **Sensitive** | 0.60 | A second person is farther away. Expect more false alarms. |
| **Strict** | 0.85 | Pictures or objects keep triggering the cover. Some faces may be missed. |

**Auto-reveal is off by default.** If you turn it on, any one visible face can bring the desktop back after two continuous seconds. GhostScreen cannot tell who stayed in the room.

| Action | Result |
| --- | --- |
| Double-click a covered display | All covers disappear and monitoring stops. |
| Press <kbd>Esc</kbd> while a cover has focus | Stop protection and return to the desktop. |
| Press <kbd>Ctrl</kbd> + <kbd>Shift</kbd> + <kbd>F11</kbd> | Stop globally if the dashboard shows this shortcut. |
| Let auto-reveal finish | The desktop returns and monitoring **continues**. |

[Compare the two modes on video](docs/videos.md#two-ways-back) &nbsp; · &nbsp; [Recover from camera loss](docs/videos.md#camera-loss)

## Camera placement

Can someone read your monitor from a spot the webcam cannot see? Check both sides of your chair while the desktop is empty.

<img src="assets/sightlines.svg" width="100%" alt="Top view of a camera facing a seated user. A second face beside them is visible. Someone directly behind them or beyond the camera angle may be missed.">

The purple marker is you. A second person can disappear behind you or stand outside the lens. Moving the camera can help more than lowering the detection threshold.

**Laptop and external monitor** &nbsp; Try a webcam above the main screen. Run **Test 3 sec** again after connecting a dock or projector.

**Shared office** &nbsp; Start with Balanced and manual recovery. Ask a consenting coworker to approach from both sides. Restart protection after each manual stop.

[Two-minute desk check and common questions](docs/field-guide.md) &nbsp; · &nbsp; [Fix false alarms](docs/troubleshooting.md)

## How it works

<img src="assets/flow.svg" width="100%" alt="The camera worker passes a face count and timestamp to the guard. The guard controls a curtain on each display.">

[OpenCV YuNet](https://github.com/opencv/opencv_zoo/tree/main/models/face_detection_yunet) counts faces in a camera worker. The [guard](guard.py) receives only the count and a timestamp. Each display gets its own black, always-on-top window when the guard trips.

| What happens | Default behavior |
| :--- | :--- |
| The camera sees zero or one face at startup | The desktop stays visible. |
| It detects two or more faces | Every display gets a cover on the first positive detection. |
| Someone walks away | The cover stays in place until you stop protection. |
| The camera disconnects or stalls during monitoring | The cover stays up until you stop. A three-second gap counts as a stall. |
| The camera never starts | The dashboard shows an error. The desktop stays visible. |

[Read the detection rules](docs/design.md) · [Fix a camera problem](docs/troubleshooting.md) · [Inspect the camera worker](camera.py)

## Privacy

The camera starts only when you click **Start protection**. GhostScreen processes frames in memory. It has no microphone input, face database, recording feature or telemetry. The launcher uses the network for package installation.

A camera can miss someone outside its field of view, in poor light or in profile. A photo can also trigger the curtain. Test your setup with a consenting friend and an empty desktop.

> [!IMPORTANT]
> The curtain hides windows from view. It leaves your session unlocked and your monitors powered on. Screen capture and exclusive fullscreen apps can bypass it. Use <kbd>Win</kbd> + <kbd>L</kbd> when you step away.

<details>
<summary><b>Does GhostScreen cover the screen when I leave?</b></summary>

Zero faces alone leave a visible desktop visible. A cover that is already up stays in place. If you walk away before a second person enters, the camera may only ever see one face.

</details>

<details>
<summary><b>Will this hide a window I am sharing in a meeting?</b></summary>

A meeting app can capture a window separately from the desktop. Stop sharing in the meeting app when you need to hide its contents.

</details>

<details>
<summary><b>Can I see why the camera stopped?</b></summary>

Double-click to clear the curtain and read the dashboard message. Check the shutter, the selected device and Windows camera permissions. [Follow the recovery steps](docs/troubleshooting.md).

</details>

## Run the tests

```powershell
.\Start.cmd --check
```

The [test suite](test_ghostscreen.py) runs offscreen. It checks the model checksum, both sample photos, timed recovery, camera errors and dashboard controls without accessing your webcam.

| To inspect | Start here |
| --- | --- |
| Camera selection, thresholds and frame handling | [camera.py](camera.py) |
| The rules for covering or revealing a screen | [guard.py](guard.py) · [Timing examples](docs/design.md) |
| Windows hotkey, monitor changes and dashboard | [ghostscreen.py](ghostscreen.py) |
| Offline image check | [samples.py](samples.py) · [Source images](assets/samples) |

To report a problem, include your Windows and Python versions, camera number, monitor count and error text. Please leave personal photos and recordings out of [issues](https://github.com/nekt0/ghostscreen/issues/new).

## Credits

Built by [**Nekt0**](https://x.com/Nekt_0) with [OpenCV](https://opencv.org/) and [Qt for Python](https://doc.qt.io/qtforpython-6/). The bundled [YuNet weights](https://github.com/opencv/opencv_zoo/blob/main/models/face_detection_yunet/face_detection_yunet_2023mar.onnx) are distributed under [Shiqi Yu’s MIT license](models/yunet/LICENSE.txt).

<p align="center">
  <a href="https://github.com/nekt0/ghostscreen/stargazers">★ Star GhostScreen</a> &nbsp; · &nbsp;
  <a href="https://github.com/nekt0/ghostscreen/issues/new">Report a bug</a> &nbsp; · &nbsp;
  <a href="https://x.com/Nekt_0">Follow @Nekt_0</a>
</p>
