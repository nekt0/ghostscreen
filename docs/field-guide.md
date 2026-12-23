[← GhostScreen](../README.md) &nbsp; · &nbsp; [Watch the clips](videos.md) &nbsp; · &nbsp; [Troubleshooting](troubleshooting.md)

# Set up your desk

Start with a blank desktop. Pick a spot where a coworker could read your display. Can the camera see their face from that spot while you are in your normal chair position?

![Three overhead views. A second person can be in sight, hidden directly behind the seated person, or beyond the camera’s field of view.](../assets/sightlines.svg)

The purple marker is your seat. The shaded area shows what a camera might see. Actual angles depend on the lens and position.

## A two-minute check

1. **Try the curtain.** Connect every display you intend to use. Click **Test 3 sec**. Repeat with a harmless fullscreen window if that is part of your setup.
2. **Check your seat.** Select **Balanced**, leave auto-reveal off and start protection. Look for **One face in view** with your chair in its usual position. Try leaning forward or back. If the count drops to zero, adjust the camera and front lighting.
3. **Check the approach.** Ask a consenting friend to stand to one side, facing the camera. Keep your own face visible. When the cover appears, have them step away, then double-click to end the session.
4. **Try the other side.** Restart protection before repeating. A hallway, glass wall or wide second monitor can change where someone can see your screen.
5. **Retest after moving.** Check again when you change docks, desks or lighting. If a person can read your display unseen, rotate the display, reposition the camera or use a physical privacy filter.

## Choose a starting point

| Workspace | Start with | What to watch for |
| --- | --- | --- |
| Laptop in a shared room | Balanced, manual | A person standing directly behind you can be hidden by your head. Move the webcam slightly to one side. |
| Laptop and external display | Balanced, manual | An open laptop on the left may miss someone on the right. Try a webcam above your main monitor. |
| Open office with a long aisle | Sensitive, manual | It may detect people farther away, including passersby. Check whether frequent covers become distracting. |
| Room with portraits or a glossy wall | Balanced, then Strict if necessary | Cover a suspect portrait or change the angle first. A higher threshold can also miss a real person. |
| Pair programming | Stop protection before inviting a collaborator | The detector counts visible faces. It has no list of trusted coworkers. |

## Read a result

<details>
<summary><b>The dashboard says “No face in view” while I can still see my desktop.</b></summary>

A zero count alone does not trigger a cover. It also prevents a covered screen from returning automatically. Verify the selected camera, its shutter and the lighting. Lock Windows with <kbd>Win</kbd> + <kbd>L</kbd> before leaving.

</details>

<details>
<summary><b>Both people are in the room, but the screen stayed visible.</b></summary>

The camera needs two visible faces in the same sample. Confirm that your own face remains in view when the other person approaches. Try a front-facing angle, better light and then Sensitive. If the second person is outside the lens, lowering the threshold cannot fix the blind spot.

</details>

<details>
<summary><b>I need to get back to a presentation immediately.</b></summary>

Double-click a black screen to stop. Escape works when the cover has focus. The global shortcut <kbd>Ctrl</kbd> + <kbd>Shift</kbd> + <kbd>F11</kbd> is available when shown on the dashboard. Check a projector separately. A remote meeting can keep sharing an individual window even when your local monitor looks black.

</details>

<details>
<summary><b>I unplugged the camera and it stayed black.</b></summary>

After monitoring has begun, a camera error or three seconds without a usable sample forces a manual stop. Double-click the cover, fix the camera and start protection again. A failure before the first result leaves the desktop visible.

</details>

[Watch the recovery comparison](videos.md#two-ways-back) &nbsp; · &nbsp; [Check the rules](design.md) &nbsp; · &nbsp; [Fix a camera problem](troubleshooting.md)
