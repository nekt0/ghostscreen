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
  <a href="#quick-start"><img alt="Quick start" src="assets/guide.svg" height="42"></a>
  &nbsp;
  <a href="https://x.com/intent/follow?screen_name=Nekt_0"><img alt="Follow @Nekt_0 on X" src="assets/follow.svg" height="42"></a>
</p>

<p align="center">
  <a href="#how-it-works">How it works</a> &nbsp; · &nbsp;
  <a href="#controls">Controls</a> &nbsp; · &nbsp;
  <a href="#privacy">Privacy</a> &nbsp; · &nbsp;
  <a href="docs/troubleshooting.md">Troubleshooting</a> &nbsp; · &nbsp;
  <a href="#run-the-tests">Tests</a>
</p>

<img src="assets/curtain.gif" width="100%" alt="Illustrated sequence. One person works at two displays. A second face enters view and both screens go black. The screens stay covered until a double-click stops protection.">

## Quick start

You'll need a webcam, Windows 10 or 11 on x64, and [64-bit Python](https://www.python.org/downloads/windows/) 3.11, 3.12 or 3.13.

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

The dashboard displays a count indicator. The right screenshot uses a one-face test signal. The camera scene above is an illustration.

| Detection | Confidence threshold | When to try it |
| :--- | :---: | :--- |
| **Balanced** | 0.72 | Start here in normal lighting. |
| **Sensitive** | 0.60 | A second person is farther away. Expect more false alarms. |
| **Strict** | 0.85 | Pictures or objects keep triggering the cover. Some faces may be missed. |

**Auto-reveal is off by default.** If you turn it on, any one visible face can bring the desktop back after two continuous seconds. GhostScreen cannot tell who stayed in the room.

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

## Run the tests

```powershell
.\Start.cmd --check
```

This runs the [test suite](test_ghostscreen.py) offscreen, without opening your webcam or covering your desktop. It checks manual recovery, auto-reveal timing, camera failures and the included model.

## Credits

Built by [**Nekt0**](https://x.com/Nekt_0) with [OpenCV](https://opencv.org/) and [Qt for Python](https://doc.qt.io/qtforpython-6/). The bundled [YuNet weights](https://github.com/opencv/opencv_zoo/blob/main/models/face_detection_yunet/face_detection_yunet_2023mar.onnx) are distributed under [Shiqi Yu’s MIT license](models/yunet/LICENSE.txt).

<p align="center">
  <a href="https://github.com/nekt0/ghostscreen/stargazers">★ Star GhostScreen</a> &nbsp; · &nbsp;
  <a href="https://github.com/nekt0/ghostscreen/issues/new">Report a bug</a> &nbsp; · &nbsp;
  <a href="https://x.com/Nekt_0">Follow @Nekt_0</a>
</p>
