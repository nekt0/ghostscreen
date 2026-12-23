[← GhostScreen](../README.md)  ·  [Troubleshooting](troubleshooting.md)

# When the screen goes dark

![Frames stay in the camera worker. A face count goes to the guard, which can cover every display.](../assets/flow.svg)

The camera answers one question per sample. How many faces are visible? It never checks whether a face belongs to the person who started the app. That distinction matters when deciding whether to turn on auto-reveal.

## From the lens to the desktop

1. [Camera](../camera.py) opens the selected Windows device on a worker thread. It tries DirectShow first and Media Foundation if the device fails to open. It requests a 640 × 480 stream.
2. [Detector](../camera.py) scales larger images down to a maximum side of 640 pixels and runs the bundled YuNet model in memory. The worker targets a minimum interval of 85 ms between samples. Camera speed and CPU load affect the actual interval.
3. [Guard](../guard.py) receives a face count and a monotonic timestamp. It tracks whether the desktop is covered, when the last result arrived and how long exactly one face has been visible.
4. [The Qt app](../ghostscreen.py) puts a black window over each display. It listens for monitor changes and offers a manual stop even when the camera fails.

## Walk through a trigger

| Time | Faces | Default | Auto-reveal enabled |
|---:|---:|---|---|
| 0.0 s | 1 | Visible | Visible |
| 0.2 s | 2 | Covered | Covered |
| 0.4 s | 1 | Covered | Starts the two-second timer |
| 1.1 s | 0 | Covered | Clears the timer and stays covered |
| 1.5 s | 1 | Covered | Starts a fresh timer |
| 3.5 s | 1 | Covered | Visible again |

This example assumes regular samples between rows. A gap **longer than 0.5 seconds** resets the one-face timer. Older results cannot move it backwards. The final face could be a stranger, so auto-reveal starts off.

## If samples stop

- **Before the first result**, the desktop stays visible. An opening error or a 12-second startup timeout returns the dashboard to camera setup.
- **After the first result**, a camera error, a result at least three seconds old, or a gap of at least three seconds covers the displays. A later one-face result cannot lift that cover. Double-click to stop and fix the camera before restarting.

The cover is a visual aid. Anyone who can use the mouse can dismiss it. Lock Windows when leaving the computer.

## Check a change

Run `.\Start.cmd --check` from the repository root. The [tests](../test_ghostscreen.py) use timed counts for the guard, offscreen Qt windows for the UI and a blank image plus two test photos for detection. The camera stays off.

Run `.\Start.cmd --samples` to reproduce the [photo results](../README.md#try-the-detector). The [runner](../samples.py) uses each preset on the two JPEG files, then feeds each pair of counts to separate manual and automatic guards. The numbers over the boxes in the [video](videos.md#a-second-face) are detector confidence scores for those boxes. They do not measure accuracy across cameras or identify anyone.
