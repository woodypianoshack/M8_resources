# M8 Headless: keys and setup

The owner uses M8 Headless on a Teensy 4.1, with the computer as screen, keyboard and sound card.
**Always give PC keys first**, with the M8 button in brackets.

## Key mapping

| M8 button | **m8.run** default (what the owner uses) | **m8c app** default |
|---|---|---|
| Arrows | Arrow keys | Arrow keys |
| OPTION (OPT) | **Z** | A or Left Alt |
| EDIT | **X** | S or Left Ctrl |
| SHIFT | **Left Shift** (the right one is not mapped) | Z or Left Shift |
| PLAY | **Space** | X or Space |

**Watch out:** m8c is not the same as m8.run. With m8c's defaults, Z acts as SHIFT and X acts as
PLAY. To make m8c match, press F1 in m8c, open the key settings, and set OPTION = Z, EDIT = X,
SHIFT = Left Shift, PLAY = Space. On a Mac the settings are stored in
`~/Library/Application Support/m8c/config.ini`.

In m8.run you can remap by clicking a key in its controls panel and pressing a new key.

## Reading key combinations

- `X+Up` = hold X, tap Up.
- `Shift+(Z, X)` = hold Shift, tap Z, then tap X.
- `X X` = double tap.
- **Order matters** when Shift and Z are both used:
  - Hold **Shift** first, then tap **Z** = selection mode (or copy).
  - Hold **Z** first, then **Shift** = mute the track.

## Playing notes from the PC keyboard

These enter notes through the display app, like a small MIDI keyboard.

**m8.run:** A W S E D F T G Y H U J K O L P ; ' are chromatic notes from C upwards.
`-` / `=` octave down / up. `[` / `]` velocity down / up. The app has a control to turn it on or off.

**m8c ("keyjazz"):** Esc turns it on or off. Two octaves, starting at Z and at Q. While it is on, the
normal letter keys stop working as buttons. Numpad `*` and `/` change octave, `+` and `-` velocity.

Other m8c keys: Alt+Enter full screen, Delete = OPTION+EDIT, R = redraw the display, F1 = settings,
F12 = turn sound routing on or off.

## Display apps

- **m8.run**: web page, nothing to install. Needs a browser with Web Serial or WebUSB, so Chrome or
  Edge, not Safari or Firefox. Allow the microphone: that is how the browser receives M8 audio. It can
  also flash firmware to the Teensy.
- **m8c**: free app for Mac, Windows and Linux. On a Mac, allow the microphone for sound.
- Only one app can use the M8's connection at a time. Close one before opening the other.

## Hardware notes

- Must be a Teensy **4.1**. Plug it straight into the computer, not through a hub.
- SD card: FAT32 (or exFAT over 32 GB). A slow card causes "CPU TOO BUSY". Known good cards: SanDisk
  Ultra 32 GB, Lexar Professional 1800x.
- Push the card fully in; the slot has no spring. An empty file list or a very slow screen usually
  means that the card is not being read.
- Samples go in `/Samples`, as uncompressed PCM WAV, with a total path under 128 characters.
- To swap files: use USB drive mode (Project view, SYSTEM row, USB-DRIVE; firmware 6.5 or later), or
  close the display app, unplug, and move the card to a computer.

## What Headless does not have

No power button, battery, touchscreen, microphone, speakers, or built-in audio and MIDI sockets.
Sound and MIDI travel over USB. Ignore manual text about these.

## Making the screen easier to read

- Enlarge or full-screen the display window (Alt+Enter in m8c).
- System Settings view > FONT OPTIONS has a large, bold font.
- Theme view (System Settings > THEME > EDIT THEME) changes every colour, for stronger contrast.

## Updating the firmware

Headless firmware: <https://github.com/Dirtywave/M8HeadlessFirmware>, `Releases` folder, latest
`..._HEADLESS.hex`. Use "View raw" and save the link. Then flash with m8.run, or with TyUploader (from
TyTools): select the Teensy, Upload, choose the file. Newest seen on 23 December 2026: **6.6.5**. The
manual we use describes **6.5.2**; see [firmware-changes.md](firmware-changes.md). The version shows at
the bottom left of the Song view for a few seconds after start.
