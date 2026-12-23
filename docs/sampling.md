# M8 sampler and sample editor

PC keys: **Z** = OPTION, **X** = EDIT, **Shift**, **Space** = PLAY. Page numbers are the manual's printed pages.

## Load a sample (p.54)

1. Instrument view: TYPE = SAMPLER.
2. On the SAMPLE row put the cursor on LOAD and press X (EDIT).
3. Space (PLAY) previews files. X loads one.

Samples stream from the SD card, so length hardly matters but card speed does. Only mono or stereo PCM WAV files work.

## Sampler settings (p.54-55)

| Setting | Meaning |
|---|---|
| SLICE | 00 off; 01 FILE uses the slice markers in the file; higher values cut into equal parts. Slices are played from C-1 upwards |
| PLAY | FWD, REV, FWDLOOP, REVLOOP, FWD PP and REV PP (ping-pong), OSC modes (play the loop as a waveform, ignore START), REPITCH/BPM (fit the song tempo by changing pitch) |
| START, LOOP ST, LENGTH | Start point, loop start, length |
| DETUNE | 80 = normal. First digit semitones, second digit 1/16 semitone |
| DEGRADE | Lowers the sample rate; above 00 it also removes smoothing |

REPITCH/BPM has a STEPS or BPM value to tell it how long the original loop is.

Very high notes (above about C-4) can be limited, more so for stereo or high-bit files. Convert to mono, 16-bit or a
lower rate to gain range.

## Record a sample (p.56)

1. SAMPLER instrument, cursor on REC. (or EDIT if one is loaded), press X.
2. SRC: on Headless use **USB** (or U-L / U-R): audio that the computer sends to the M8. MIC and line-in need hardware that
   a bare Teensy does not have. TR1-TR8 records an External instrument's track.
3. VOL sets the input level. ARM waits until the sound passes that level. The SONG setting (PLAY in the manual text) starts the song at a row,
   so you can record in time.
4. X on START. Afterwards trim, name and **SAVE before leaving** with Z (OPTION).

## Editing (p.56-57)

Set the range on SELECT (X+Up/Down coarse, X+Left/Right fine with zoom, Z+Up/Down snaps to tempo). Then choose a PROCESS with
X+Left/Right and tap X to run it. There is an UNDO beside it.

| Process | Result |
|---|---|
| CROP / DELETE / DUPLICATE | Keep, remove or repeat the range |
| NORMALIZE / SILENCE | Maximum level / silence |
| REVERSE / INVERT | Backwards / upside down |
| FADE IN, FADE OUT, XFADE LOOP | Fades / smooth loop |
| SQUISH (OTT) | Heavy multiband compression, using the mixer's OTT settings |
| MONO: MIX, LEFT, RIGHT | Stereo to mono |
| DOWNSAMPLE, 16-BIT, 8-BIT | Smaller and grittier |
| SLICE:AUTO / SILENC / number | Markers by hits / by silence / evenly spaced |

LOOP REGION stores loop points in the file.

## Chop a break

1. Load the break, then open the editor with X on EDIT.
2. PROCESS = SLICE:AUTO, or an even number such as 8 or 16. Or play with Space and tap X on the SLICE MARKER row at each hit.
3. SAVE, leave with Z, set SLICE = 01 FILE.
4. In a phrase, C-1 plays the first slice, C#1 the second, and so on. Or keep one note and choose slices with the `SLI` command.

## Turn part of the song into a sample (resampling, p.48)

In Song view, playback stopped: Shift+Z (SHIFT+OPTION) and arrows to select, then X X (EDIT twice). Choose QUICK RENDER (offline),
REALTIME (includes USB or line input) or EXTERNAL ONLY. A new sampler instrument holds the result and becomes the
default for new notes. This is the way to free up tracks.
