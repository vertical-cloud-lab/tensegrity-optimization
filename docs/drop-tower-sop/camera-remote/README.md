# Camera remote: Sony RM-VPR1

The lab's camera remote is a Sony RM-VPR1 Remote Commander. It is a wired
remote that plugs into a Sony camera's Multi Terminal and starts and stops
recording, takes stills, and zooms. It was bought for the Sony Cyber-shot
RX100 IV (DSC-RX100M4) that the lab borrows for high-speed video
([issue #91](https://github.com/vertical-cloud-lab/tensegrity-optimization/issues/91),
BYU order 13149, delivered 2026-08-05). Section 6.3 of the drop tower SOP
(revision 1.0) says to start a camera that sits inside the exclusion zone with
its remote, from outside the zone.

<img src="rm-vpr1-box.jpg" width="280" alt="The lab's Sony RM-VPR1 remote commander in its box. The box shows the remote: a large release button at the top, a W/T zoom button below it, and a START/STOP button with a red dot at the bottom, with the cable plugged into the top end.">

*The lab's RM-VPR1 in its box, 2026-08-05. Photo: Marcus Madsen, issue #91.*

## Specifications

| Item | Value |
| --- | --- |
| Type | Wired remote commander |
| Controls | POWER switch (ON/OFF), release (shutter) button with a lock, REC (START/STOP) button for movies, zoom button (W/T, two speeds) |
| Connects to | A Sony Multi Terminal (all controls), or the REMOTE terminal of A-mount cameras that have no Multi Terminal (release and lock only) |
| Cable length | About 800 mm (31 1/2 in) |
| Size | About 88.5 × 32.0 × 18.0 mm (3 1/2 × 1 5/16 × 23/32 in), not counting projecting parts |
| Mass | About 30 g (1.1 oz), without the cable and clip |
| Operating temperature | 0 to 40 °C (32 to 104 °F) |
| Batteries | None. It only works while plugged into a camera that is turned on |
| Body | ABS plastic, black |
| Clip | Fits a tripod pan handle 8 to 16 mm in diameter and at least 45 mm long |
| In the box | Remote, clip (with base), Multi Terminal cable, REMOTE terminal cable, printed instructions |
| RX100 IV | Listed as "Fully compatible" on Sony's compatibility list (checked 2026-12-30) |

The values are from Sony's operating instructions and Sony's product
specification page. The body material and colour are only on the product page.

## Parts

The numbers match figure A on the first page of Sony's operating instructions.

| No. | Part | What it does |
| --- | --- | --- |
| 1 | Strap hole | |
| 2 | REC (START/STOP) button | Starts movie recording. Press it again to stop. |
| 3 | Cable terminal | Takes the connecting cable, at the top end of the remote. |
| 4 | POWER switch (ON/OFF) | Slide switch on the side. The manual describes it for turning the camera off, with the Multi Terminal cable only. |
| 5 | Release button, with lock | Half-press to focus, press fully to take a still. Slide it toward LOCK to hold it down. |
| 6 | Zoom button (W/T) | T zooms in, W zooms out. A light press zooms slowly, a full press quickly. |
| 7 | Clip, with base | Holds the remote on a tripod handle or anything else it fits. |
| 8 | Multi Terminal cable | The cable to use with the RX100 IV. |
| 9 | REMOTE terminal cable | For older A-mount cameras. Only the release button and its lock work with it. |

## Instructions

This is a summary of Sony's operating instructions. See [Sources](#sources) for
the manual itself.

### Connecting

1. Turn the camera off.
2. Plug the Multi Terminal cable (8) into the terminal at the top of the remote (3).
3. Plug the other end straight into the camera's Multi Terminal. On the RX100 IV
   this is the Multi/Micro USB Terminal, the same port the camera charges
   through. Line up the mark on the plug with the mark at the port. Never force a
   plug in upside down: it damages the plug, the camera or the remote.
4. Use only the cable that came with the remote.

### Recording

1. Turn the camera on, leave it in standby (ready to shoot), and set it to movie
   or still mode. The remote does nothing while the camera is off. If the camera
   sits in standby long enough it turns itself off; turn it on again.
2. Movie: press REC (START/STOP). Press it again to stop.
3. Still: half-press the release button to focus, then press it all the way down.
4. Zoom: press T to zoom in and W to zoom out. A light press zooms slowly and a
   full press zooms quickly. The speed also depends on the camera.
5. Lock, for bulb or continuous shooting only: press the release button all the
   way down and slide it toward LOCK. In bulb mode the shutter stays open; in
   continuous mode the camera keeps shooting. Shooting stops if the cable comes
   out. Do not leave the button locked, and do not press or slide it hard.

### Using the clip

- Slide the remote onto the clip base until it clicks. To take it off, hold the
  clip and pull the remote out.
- A knock can pop the remote off the clip and press a button by accident.
- On a tripod pan handle, the remote can be turned upright if there is at least
  45 mm between the handle grip and the tripod.

### After use

1. Turn the camera off before unplugging the remote. With the Multi Terminal
   cable, the remote's POWER switch can do this.
2. Unplug the cable by its plug, not by pulling the cable.
3. Unplug the remote before carrying the camera.

### Care

- Do not drop it or get it wet. Keep it out of direct sun, away from heaters,
  and out of humid places.
- Clean it with a soft cloth lightly dampened with a mild detergent solution,
  then wipe it dry.

## Using it at the drop tower

These notes are not from the remote's manual. They come from SOP revision 1.0
and Sony's Help Guide for the RX100 IV.

- **Reach.** The cable is about 800 mm long, and Sony says to use only the
  supplied cable, so the remote stays within about 0.8 m of the camera. The
  exclusion zone is at least 1 m around the tower (SOP section 6.3). Put the
  camera close enough to the tape that the remote reaches past it with some
  slack, so the person holding it stays behind the tape and the cable is not
  pulled tight.
- **Cable route.** Run the cable along the table or floor, away from the drop
  block's path and the guide rods, so that pulling on the remote cannot tip the
  camera over.
- **Power save.** The RX100 IV turns itself off after 1, 2, 5 or 30 minutes in
  standby (MENU > Setup > Pwr Save Start Time). Set it to 30 Min for a drop
  tower session. Once the camera is off, the remote cannot start a recording,
  and nobody may handle the camera inside the zone while the tower is running
  (SOP section 6.3). Power save does not start while a movie is recording.
- **Charging.** The remote uses the camera's only USB port, so the camera cannot
  charge or run on USB power while the remote is plugged in. Start with a
  charged battery.
- **High frame rate (HFR) mode, used for the 960 fps video.** Set the mode dial
  to HFR, press the center of the control wheel to get to the HFR shooting
  screen, then press MOVIE to capture. Focus, exposure and zoom are locked once
  that screen is up. After a capture, wait for the camera to finish writing and
  return to the HFR shooting screen before the next one. With REC Timing set to
  End Trigger, the clip is the 2 s (Quality Priority) or 4 s (Shoot Time
  Priority) before the button press, so the button can be pressed just after the
  impact. Sony's documents do not say whether the remote's REC button acts as
  the MOVIE button in HFR mode. Issue #91 cites a forum report that it does, but
  no test of it is recorded in the project's issues or pull requests (checked
  2026-12-30). Try it once before a session depends on it.

## Sources

- Sony, *RM-VPR1 Remote Commander Operating Instructions*, 4-465-746-01(1),
  2013. Sony's current download (609 KB, released 2025-09-03) is on
  [Sony's support page](https://www.sony.com/electronics/support/remote-controls-remotes-for-camera-camcorder/rm-vpr1/manuals)
  ([direct PDF](https://www.sony.com/electronics/support/res/manuals/4465/73c9fca4d670d142290d964339cc1e5f/44657460M.pdf)).
  Sony's website refused the download from the GitHub runner that wrote this
  page, so it was written from the copy Sony served in 2020, which is
  [archived at archive.org](https://archive.org/details/sony-pdf-repository-f8cb5b252ca7)
  (SHA-1 `f8cb5b252ca7b2a82131c72114fa22395334e5a7`). The 2025 file may be a
  later printing.
- Sony, RM-VPR1 specifications page:
  [Sony UK, archived 2019-10-24](https://web.archive.org/web/20191024004329/https://www.sony.co.uk/electronics/interchangeable-lens-cameras-tripods-remotes/rm-vpr1/specifications);
  the same values are on
  [Sony Australia, archived 2022-01-17](https://web.archive.org/web/20220117071353/https://www.sony.com.au/electronics/interchangeable-lens-cameras-tripods-remotes/rm-vpr1/specifications).
- Sony, RM-VPR1 specification sheet (US, 2013-04-11),
  [archived at archive.org](https://archive.org/details/sony-pdf-repository-938bf5c43d92).
  It labels the 0 to 40 °C range as storage temperature; the manual gives it as
  the operating temperature.
- Sony, [RM-VPR1 compatibility list](https://support.d-imaging.sony.co.jp/www/cscs/accessories/compatibility.php?area=gb&lang=en&mdl=RM-VPR1&cat=1)
  and its [RX100 IV entry](https://support.d-imaging.sony.co.jp/www/cscs/accessories/detail.php?value1=RM-VPR1&value2=DSC-RX100M4&area=gb&lang=en),
  checked 2026-12-30.
- Sony, DSC-RX100M4 Help Guide:
  [Shooting super-slow-motion movies (HFR Settings)](https://helpguide.sony.net/dsc/1530/v1/en/contents/TP0001098432.html),
  [Pwr Save Start Time](https://helpguide.sony.net/dsc/1530/v1/en/contents/TP0001087247.html),
  [Identifying parts](https://helpguide.sony.net/dsc/1530/v1/en/contents/TP0001097519.html).
- [Issue #91](https://github.com/vertical-cloud-lab/tensegrity-optimization/issues/91):
  why the remote was bought, the order, and the photo above.
