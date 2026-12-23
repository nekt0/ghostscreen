[← GhostScreen](../README.md) &nbsp; · &nbsp; [Full tour](../README.md#watch-the-tour) &nbsp; · &nbsp; [Offline videos](../assets/video)

# GhostScreen in four clips

Choose a chapter or play the [52-second tour](https://github.com/user-attachments/assets/78aecb5e-d33f-4d8c-a286-b749397bac10). Every instruction is on screen. For an offline copy, open the four MP4 files in `assets/video` after extracting the [ZIP](https://github.com/nekt0/ghostscreen/archive/refs/heads/main.zip).

[First run](#first-run) &nbsp; · &nbsp; [A second face](#a-second-face) &nbsp; · &nbsp; [Two ways back](#two-ways-back) &nbsp; · &nbsp; [Camera loss](#camera-loss)

## First run

**14 seconds** &nbsp; · &nbsp; [Open MP4](../assets/video/first-run.mp4?raw=true) &nbsp; · &nbsp; [Installation](../README.md#quick-start)

https://github.com/user-attachments/assets/dea92019-6e76-4af6-a766-8d926c6361e8

Open **Test 3 sec** with an empty desktop. Check each monitor, including a laptop panel next to an external screen. The test ends on its own. Leave **Balanced** selected, keep auto-reveal off and click **Start protection**. When you see **One face in view**, minimize the dashboard.

**What to check** &nbsp; The three-second test exercises the black windows with the camera off. Check the camera separately before relying on detection.

## A second face

**13 seconds** &nbsp; · &nbsp; [Open MP4](../assets/video/second-face.mp4?raw=true) &nbsp; · &nbsp; [Repeat the image check](../README.md#try-the-detector)

https://github.com/user-attachments/assets/cc0f4742-081e-4eed-950b-7162eb5c3135

The left panel shows the two [sample images](../assets/samples) with the boxes and scores YuNet returned. The right panel illustrates the curtain on two displays. Once a second face appears, the guard covers both. With manual recovery the screens stay dark after the second face leaves.

**Try it** &nbsp; Double-click a covered screen to return to the desktop. This ends the monitoring session. Click **Start protection** to begin another one.

## Two ways back

**14 seconds** &nbsp; · &nbsp; [Open MP4](../assets/video/recovery.mp4?raw=true) &nbsp; · &nbsp; [Detection rules](design.md)

https://github.com/user-attachments/assets/02fac008-94da-4bec-a7a4-278d18324d80

Both columns receive the same series of face counts. They compare two separate settings. One running instance applies the same setting to all monitors.

| Clip time | Faces | Manual | Auto-reveal |
| ---: | :---: | --- | --- |
| 0:02 | 2 | Covered | Covered |
| 0:04 | 1 | Covered | Timer starts |
| 0:05.5 | 2 | Covered | Timer clears after 1.5 seconds |
| 0:07 | 1 | Covered | A new timer starts |
| 0:09 | 1 | Covered | Desktop returns, monitoring continues |

**Why the default is manual** &nbsp; Imagine you step out and a coworker stays. The detector sees just one face. With auto-reveal enabled, that coworker could see your desktop.

## Camera loss

**11 seconds** &nbsp; · &nbsp; [Open MP4](../assets/video/camera-loss.mp4?raw=true) &nbsp; · &nbsp; [Camera troubleshooting](troubleshooting.md)

https://github.com/user-attachments/assets/e9434f10-9819-416b-b148-27da514710b4

The clip starts after a successful camera reading. A disconnect triggers the curtain. Double-click to stop, read the error, reconnect the camera and restart protection. If another app is using your webcam, close it before retrying.

**If the camera never opened** &nbsp; Startup errors leave the desktop visible. Wait for a successful reading before switching to private work.

---

### How the clips were made

The dashboard and test curtain come from the Windows app rendered offscreen. The tour uses generated stills, the bundled YuNet model, timed face counts and a camera error signal. The screens are illustrations of the guard's decisions. No personal webcam footage appears in the clips.

[Set up your desk](field-guide.md) &nbsp; · &nbsp; [Read the guard code](../guard.py) &nbsp; · &nbsp; [Back to GhostScreen](../README.md)
