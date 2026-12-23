# M8 front panel layout

Our own description of where every control and connector is, from the Model:02 layout drawing in
the M8 Operation Manual (printed p.2; Model:01 is on p.3). Directions are as seen by the player,
unit upright, screen at the top. Unofficial; not affiliated with Dirtywave.

The owner runs **M8 Headless** (Teensy 4.1 + computer), so there is no physical panel. The table
below gives the PC key for each button, using the m8.run defaults.

## The eight buttons and their PC keys

| M8 button | PC key (m8.run default) | Where it is on the M8 | Main job |
|---|---|---|---|
| **OPT** (OPTION in the manual) | **Z** | Upper right, left key of the top pair | "No" / exit; modifier for jumps, solo and mute; copy in selection mode |
| **EDIT** | **X** | Upper right, right key of the top pair | "Yes" / enter; insert a value; hold with arrows to change it |
| **UP** | **Up arrow** | Top of the arrow cluster, alone above DOWN | Move the cursor up |
| **LEFT** | **Left arrow** | Arrow cluster, lower row, left | Move the cursor left |
| **DOWN** | **Down arrow** | Arrow cluster, lower row, middle (directly under UP) | Move the cursor down |
| **RIGHT** | **Right arrow** | Arrow cluster, lower row, right | Move the cursor right |
| **SHIFT** | **Left Shift** | Bottom row, left key, directly under DOWN | Hold with arrows to change view; nothing on its own |
| **PLAY** | **Space** | Bottom row, right key, directly under RIGHT | Start / stop |

The m8c app has **different** defaults: see [keys-and-setup.md](keys-and-setup.md).

## Picture of the panel

```
        [headphone] [line in]  [USB]  [MIDI in] [MIDI out]      <- top edge
      +------------------------------------------------------+
      |  +------------------------------------------------+  |
      |  | view title                         battery     |  |--  power button (right edge, high)
      |  | main grid / settings               T>120 tempo |  |
      |  |                                    1..8 notes  |  |--  microSD slot (right edge,
      |  |                                    keyboard    |  |    beside the screen)
      |  | help text (while editing)          mini-map    |  |
      |  +------------------------------------------------+  |
      |  o mic                                               |
      |  M8 logo                        +-------++-------+   |
      |              +-------+          |  OPT  || EDIT  |   |
      |              |  UP   |          |  (Z)  ||  (X)  |   |
      |              +-------+          +-------++-------+   |
      |     +-------++-------++-------+                      |
      |     | LEFT  || DOWN  || RIGHT |                      |
      |     +-------++-------++-------+                      |
      |  ====        +-------++-------+               ====   |
      |  ====        | SHIFT || PLAY  |               ====   |
      |  speaker     |(Shift)||(Space)|            speaker   |
      |              +-------++-------+                      |
      +------------------------------------------------------+
```

The labels are printed under the keys, except UP, whose arrow is above it.

## Screen areas

| Area | Where | Shows |
|---|---|---|
| View title | Top left | Current view and number, e.g. `PHRASE 0A`. A `*` means it is used elsewhere too |
| Waveform | Very top | Output waveform while playing |
| Battery | Top right | Charge level; animated while charging |
| Tempo | Top right, under the battery | `T>120` = 120 BPM |
| Track note monitor | Right side, rows 1 to 8 | Note playing on each track; the current track is highlighted |
| Small keyboard | Right side, under the monitor | Notes on a piano keyboard |
| Mini-map | Bottom right | Where you are: `SCPIT` = Song, Chain, Phrase, Instrument, Table, with the views above and below the current column |
| Help text | Bottom of the screen | Appears while editing a value: decimal value, units, meaning |

## Connectors and edges

| Item | Where (Model:02) | Headless equivalent |
|---|---|---|
| Headphone / audio output | Top edge, 1st from left | Sound goes over USB to the computer |
| Stereo line input (line level only) | Top edge, 2nd | Use USB audio input instead |
| USB (power, audio, MIDI, display) | Top edge, centre | The Teensy's micro USB socket |
| MIDI in, TRS type A | Top edge, 4th | USB MIDI |
| MIDI out, TRS type A | Top edge, far right | USB MIDI |
| Power button | Right edge, near the top | None: plug in or unplug USB |
| microSD slot | Right edge, beside the screen | Slot on the Teensy 4.1; not spring-loaded, push the card fully in |
| Microphone | Front, just under the screen at the left | None |
| Speakers | Front, bottom left and bottom right (slotted grilles) | Computer speakers |
| Touchscreen | The display | None; touch shortcuts do not apply |

## Model:01 differences

The older Model:01 puts the microSD slot on the left side and the power button on the right side,
lower down beside the screen. It has no built-in microphone, and its keys carry the label OPTION
instead of OPT. The key arrangement is the same.
