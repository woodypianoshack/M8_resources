# M8 sequencing: song, chain, phrase, table, groove, scale

PC keys: **Z** = OPTION, **X** = EDIT, **Shift**, **Space** = PLAY. Page numbers are the manual's printed pages.

## Finding your way: the view map (p.6)

```
                 SCALE      INST. POOL
PROJECT          GROOVE     INST. MODS
SONG     CHAIN   PHRASE     INSTRUMENT    TABLE
MIXER            (below every one of these)
EFFECT SETTINGS  (below the mixer)
```

Shift+Arrow (SHIFT+direction) moves one step. The mini-map at the bottom right shows where you are.
Examples: phrase to groove = Shift+Up. Instrument to its modulation = Shift+Up. Anything to the mixer =
Shift+Down. Song to project = Shift+Up.

## How a song is built (p.5)

- **Song**: 8 tracks across, up to 256 rows down. Each cell is a chain number.
- **Chain**: a list of up to 16 phrases, each with its own transpose.
- **Phrase**: 16 steps. By default a step is a 16th note, so a phrase is one 4/4 bar.
- **Instrument**: 128 per song (00-7F), any type on any track.
- **Table**: a 16-row mini-sequencer that runs along with an instrument.

Each track plays one note at a time. All 8 tracks are alike. The same chain or phrase can be used many
times: **editing it changes every place it is used**. A `*` after the number warns you that it is used
elsewhere. Clone it first (Shift+(Z, X)) for a variation.

Numbers are hexadecimal: 00-FF is 0-255. 10 = 16, 20 = 32, 40 = 64, 80 = 128, C0 = 192. The help line at
the bottom shows the decimal value while you edit.

## Song view (p.10)

- Each track plays down its column until an empty cell (`--`), then goes back to the start of that block.
- Tracks can drift apart if their chains have different lengths. Give chains the same number of phrases
  to keep them together. For a silent section use a chain of empty phrases (00 or FE is customary).
- Chains with no notes are grey.
- Rows below the song, after a gap, are a good scratch area.

### Live mode (p.10)

Shift+Left (SHIFT+LEFT) in Song view turns it on or off. Each track can then be started, cued or stopped
on its own: Space (PLAY) cues the cell under the cursor, Shift+Space (SHIFT+PLAY) stops the track. A cued
chain normally waits for the playing chain to end; change this with LIVE QUANTIZE in Project view.
Hold Left and tap Space to cue a whole row.

## Chain view (p.12)

`PH` is the phrase and `TSP` is the transpose in semitones: 01 = up 1, 0C = up an octave, FF = down 1, F4 =
down an octave. The chain ends at the first empty phrase. TSP is ignored by instruments with TRANSP. off.

## Phrase view (p.14)

| Column | Meaning |
|---|---|
| N | Note, e.g. `C-4`. `OFF` releases the note |
| V | Volume 00-7F; empty uses the default |
| I | Instrument. Empty = change pitch without retriggering (legato) |
| FX1-FX3 | Three commands per step, each with a two-digit value. See fx-commands.md |

A new note copies the last one you edited or deleted, so it is quick to repeat.

## Tables (p.24)

Every instrument has its own table (the table with the same number), and there are 128 more to assign
with TBL (80-FF by our reading of "256 tables" on p.91). Columns: N = transpose, V = volume (multiplied
by the phrase volume), and three FX columns.

- A table loops from the last row to the first while the instrument plays. Shorten it with HOP.
- Speed: TBL.TIC in the Instrument view, or the TIC command. Each FX column can have its own speed.
- Uses: arpeggios, volume shapes, wobbles, drum pitch drops, sequences inside one note.

| TIC value | Row moves... |
|---|---|
| 00 | once per trigger of the instrument (good for round-robin variations) |
| 01-FB | every that many ticks |
| FC | row chosen by octave |
| FD | row chosen by velocity |
| FE | row chosen by note (put HOP00 on row 0C to keep to 12 notes) |
| FF | at 200 Hz, for very fast envelopes |

`TBX` runs a second table alongside the first.

## Groove: swing and speed (p.26, p.81)

A groove says how many ticks each step lasts. Default 06, at 24 ticks per quarter note. Groove 00 is used by
all tracks unless changed. The list repeats at the first empty row, and a row of 00 skips that step.

| Feel | Rows |
|---|---|
| Straight | 06 06 |
| Light swing | 07 05 |
| Strong swing | 08 04 |
| Triplets | 08 08 08 00 |
| Double speed | 03 |
| 3/4 bar | 06 on rows 0-B, 00 on rows C-F |
| Swing only the last step | 06 on rows 0-D, then 07 05 |

- Keep the total at 96 ticks for a normal 16-step bar. The help line adds them up.
- PPQ can be 24, 48, 96 or 192 per groove for finer timing. Higher PPQ needs proportionally bigger numbers.
- One track: `GRV` in a phrase. All tracks: `GGR`. Song default: Project view > GROOVE.

## Scales (p.28)

Up to 16 scales per song; scale 00 is the default for all tracks. Each of the 12 notes can be on or off, with an
optional detune. There are 92 factory scales in `/Scales/Factory` (LOAD in Scale view).

- KEY sets the root note. Song scale: Project view > SCALE. One track: `SCA`. Everything: `SCG`.
- The scale affects note entry, transposes, ARP and PIT.
- For drums, set TRANSP. to OFF in the instrument so scale and transpose leave them alone.
