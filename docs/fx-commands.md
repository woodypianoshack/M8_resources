# M8 FX commands

PC keys: **Z** = OPTION, **X** = EDIT, **Shift**, **Space** = PLAY. Page numbers are the manual's printed pages (69-75).

**To enter one:** on an FX column in a phrase or table, hold X (EDIT), tap Up or Down to open the list, move with the
arrows, release X. Set the two-digit value with X+arrows. The list has four pages: sequencer, current instrument, instrument
modulation, mixer/effects.

**Quick way for a sound parameter:** highlight it in the Instrument view, press Shift+Left (SHIFT+LEFT) to go to the phrase, then
tap X on an FX column. That parameter's command is inserted.

`XY` = the two digits do different things. `XX` = one value. Speeds are in **ticks**: a normal step is 6 ticks.

**Relative and absolute (p.69):** relative commands add to the current value and keep adding up until the next note with an
instrument number. 01-7F adds, FF-80 subtracts (FF = -1, F0 = -16). Absolute commands simply set the value.

## Rhythm and triggering

| Command | Effect | Example |
|---|---|---|
| RET XY | Retrigger every Y ticks. X changes volume: 0-7 quieter, 8-F louder. If Y is 0: retrigger once after X ticks | RET03 = steady fast roll |
| DEL XX | Start the row XX ticks late (table: delays the table) | DEL03 = half a step late |
| KIL XX | Cut the sound after XX ticks | KIL03 = short note |
| OFF XX | Release the note after XX ticks (runs the ADSR release) | OFF06 |
| MTT XX | Nudge the row earlier or later in 1/8 ticks. Earlier does not work on the first row | MTTFC = slightly early |
| CHA XY | Chance, 0 never to F always: X for everything left of it, Y for everything right. In a table: one value for the left side | CHA8F = note plays about half the time |
| NTH XY | Play only on certain passes of the loop: X left side, Y right side. Read the help line for the exact pattern | |
| HOP XY | Phrase: go to row Y of the next phrase. HOPFF stops the track. Table: jump to row Y, X times | HOP00 on row 4 of a table = loop of rows 0-3 |
| SNG XX | Move this track to another song row, relative | |
| RMX XY | Set the play position of tracks to the left | |
| INS XX | Change or trigger instrument | |
| NXT XX | Play instrument XX on the next track with the same note. Not on track 8 | Layering |

## Pitch

| Command | Effect | Example |
|---|---|---|
| ARP XY | Three-note arpeggio: note, +X, +Y semitones | ARP37 minor, ARP47 major |
| ARC XY | Arpeggio mode X and speed Y ticks | |
| PSL XX | Glide to this note over XX ticks (use without an instrument number for legato) | PSL06 |
| PBN XX | Continuous bend: 00-7F up, 80-FF down | |
| PVB XY | Vibrato: speed X, depth Y | PVB44 |
| PVX XY | Extreme vibrato | |
| PIT XX | Pitch offset in semitones | PIT0C = octave up |
| FIN XX | Fine tune within a semitone | |
| SCA XY / SCG XY | Key X and scale Y for this track / the song | |
| TSP XX | Transpose the whole song | |

## Repeat and random

| Command | Effect |
|---|---|
| REP XX | Repeats the last FX in that column on each step, adding XX every time. Runs until another command or REP00. `^^` shows it is still active |
| RTO XX | After REP: the value where it should stop |
| RND XY | Randomises the previous FX in the same column. X and Y limit each digit |
| RNL XY | Randomises the command to its left. In the first FX column it randomises the note and instrument (table: note and volume) |
| SED XX | Fixes the random seed, so the "random" result repeats |

Example, filter sweep over a bar: put a cutoff command on step 0, then REP04 under it on step 1.

## Tables, groove, tempo

| Command | Effect |
|---|---|
| TBL XX | Use table XX for the instrument |
| TBX XX | Run a second table in parallel; 00 stops it |
| THO XX | Jump to a table row |
| TIC XX | Table speed (special values: see sequencing.md) |
| GRV XX / GGR XX | Groove for this track / all tracks |
| TPO XX | Tempo in BPM, in hex: 78 = 120, 80 = 128, 8C = 140 |

## Mixer and effects (p.73-74)

| Commands | Control |
|---|---|
| VMV | Main volume |
| VT1-VT8 | Track volumes |
| VMX, VDE, VRE | ModFX, delay, reverb return volumes |
| EQM, EQI | EQ slot for the mix / the instrument |
| DJC, DJR, DJT | DJ filter cutoff (80 = off), resonance, type |
| XMT, XMM, XMF, XMW, XMR | ModFX type, depth, speed, width, send to reverb |
| XDT, XDF, XDW, XDR | Delay time (X left, Y right), feedback, width, send to reverb |
| XRS, XRD, XRM, XRF, XRW, XRZ | Reverb size, decay, mod depth, mod speed, width, freeze (above 00 = on) |
| IVO, IMX, IDE, IRV | Line input volume and sends (2nd input: IV2, IM2, ID2, IR2) |
| USB | USB input volume |

These change the real mixer and effect settings and stay changed until set again.

## Instrument (p.75)

Nearly every parameter has a command; the list depends on the instrument type. Common ones: VOL volume, PIT pitch, FIN fine tune.
For modulation slot n: EAn amount, ATn attack, HOn hold, DEn decay, ETn retrigger; for LFOs LAn amount, LFn speed, LTn restart (value =
start point). Samplers also have SLI (choose slice).
