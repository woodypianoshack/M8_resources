# M8 how-to: step by step

PC keys: **Z** = OPTION, **X** = EDIT, **Shift**, **Space** = PLAY.

## Make a first beat

1. Project view (Shift+Up from Song): PROJECT row > NEW, press X.
2. Song view, track 1, row 00: X X (EDIT twice) makes a new chain.
3. Shift+Right to Chain view: X X makes a new phrase.
4. Shift+Right to Phrase view: X on the N column puts in a note.
5. On the I column, X X picks a new instrument. Shift+Right opens it.
6. TYPE: X+Right until MACROSYN. SHAPE: choose KICK. X+Space previews it.
7. Shift+Left back to the phrase. Add notes on rows 0, 4, 8 and C.
8. Space plays the phrase. Shift+Space plays the whole song.
9. Go to Song view, move to track 2 and repeat for the snare (rows 4 and C) and hats.
10. Name and save: Project view > NAME, then SAVE.

Drums: set TRANSP. to OFF in the instrument, so transposing the song leaves them alone.

## Load the demo song

Project view > LOAD, X. Open `/DEMOS` with X, choose a song, X. Use Space to play, and Shift+arrows to look around.

## Bass line with slides

1. Notes in the phrase with an instrument number on the first note only.
2. On the following notes leave I empty (X+Z clears it), and put PSL06 in an FX column.
The pitch now glides without restarting the sound.

## Chords on one track

- Hypersynth: up to 6 notes at once.
- ARP: ARP47 (major) or ARP37 (minor) gives a fast "chip" chord.
- Macrosynth WAV PARAPHONIC: 4-voice chords with COLOR.
- Or put one note on each of three tracks, then resample them to one.

## Hi-hat variation

- CHA8F beside a note: plays about half the time.
- RET03: roll. RET83 style values make the roll grow.
- Select the note column (Shift+Z, arrows), then Z+Left to cycle fill patterns.
- Table with TBL.TIC 00: each hit uses the next table row, for example different volumes.

## Swing

Phrase view > Shift+Up to Groove. On row 0: X+Up for 07/05 or 08/04. Listen while the song plays (Shift+Space).

## Volume fade or filter sweep

- Same phrase: enter the first and last value in one FX column with the same command on every row, select that column (Shift+Z, Down),
  then Shift+X fills in between.
- Or start value, then REP with a step size.
- Or use an envelope or a slow LFO in Instrument Modulation, DEST = CUTOFF.

## Sidechain pump (duck the bass under the kick)

Bass instrument > Shift+Up to modulation. An empty slot: type TRIG ENV, SRC = the kick's instrument number (or 80 = track 1), DEST = VOLUME,
AMT negative, short ATK, DEC to taste.

## Build the arrangement

1. Copy a row of chains: Shift+Z, extend with the arrows, Z to copy, move, Shift+X to paste.
2. For a variation, deep clone: Shift+(Z, X X). It gives new chain and phrase numbers, so the original stays the same.
3. Drop a part out: leave a chain of empty phrases, not an empty cell, or the track will jump back to the top.
4. Three taps of Z put a bookmark on a chain.

## Try something without risk

In Mixer or Project view: Shift+Z stores a snapshot, Shift+X brings it back. It is only temporary, so still save the song.

## Get the audio onto the computer

- Quick: record the computer's M8 input in any audio program.
- Best quality: Project > RENDER > MIXED or STEMS, then copy from `/Renders` with USB-DRIVE.

## Sounds worth exploring first

- Wavsynth with a wavetable, LFO on SCAN.
- FM: algorithm 00, D level high, C level low, envelope on MOD1 assigned to C's LEV.
- Macrosynth PLUCKED with some delay and reverb.
- Sampler with SLICE and random slices (RNL).
