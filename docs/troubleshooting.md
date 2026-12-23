[← GhostScreen](../README.md)  ·  [Detection rules](design.md)

# Getting back to your desktop

**Double-click any black screen.** This stops monitoring and removes all covers. Escape also works when a cover has keyboard focus. If the dashboard displayed **Ctrl + Shift + F11**, that shortcut works across the desktop.

Read the message on the dashboard before starting again. A camera error during monitoring keeps the screen covered even with auto-reveal enabled.

## The launcher closes or setup fails

1. Extract the whole ZIP into a folder you can write to. Keep the `models` folder, `requirements.txt` and the Python files next to `Start.cmd`. Check that `models/yunet/yunet.onnx` is present.
2. Install [64-bit Python for Windows](https://www.python.org/downloads/windows/) version 3.11, 3.12 or 3.13. Open PowerShell in the extracted folder and run the checks below.
3. The first run needs a connection to PyPI. If installation was interrupted, reconnect and run the checks again.

```powershell
.\Start.cmd --check
```

If you moved the folder or switched Python versions, extract a fresh copy into another folder. This creates a new environment without affecting the old one.

## Camera unavailable

- Close apps using the camera, open any physical shutter and check the cable.
- Open **Camera privacy settings** in Windows. Check **Camera access** and **Let desktop apps access your camera**. [Microsoft's camera settings guide](https://support.microsoft.com/en-us/windows/manage-app-permissions-for-your-camera-in-windows-87ebc757-1f87-7bbf-84b5-0686afb6ca6b) covers both Windows versions.
- Start with **Default (0)**. If you have more than one camera, stop monitoring and try **Camera 1**, **Camera 2** or **Camera 3**. Device numbers can change when you reconnect a dock.
- Wait for **One face in view** before minimizing. **Test 3 sec** checks the covers only.

## Two people are in the room and the screen stays visible

Both faces must be visible to the same camera at the same time. Center the camera above your screen, light both faces from the front and try **Sensitive**. A person directly behind you may still be hidden from the lens.

## The screen goes dark when I am alone

Check the dashboard for a camera error first. If the camera is healthy, move portraits and reflections out of view and try **Strict**. Check that the app still sees a second person at the distance you care about.

## A display stays visible

Try **Test 3 sec** with an empty desktop on each display. Repeat after connecting a dock or changing your monitor layout. Try windowed mode for fullscreen applications. Use **Win + L** to secure your session if a display stays visible.

## Report a problem

[Open an issue](https://github.com/nekt0/ghostscreen/issues/new) with the Windows and Python versions, display count, chosen camera number, detection mode and the error message. Remove personal file paths before posting. No webcam photos or video are needed.
