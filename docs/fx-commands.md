# M8 FX commands

PC keys: **Z** = OPTION, **X** = EDIT, **Shift**, **Space** = PLAY. Page numbers are the manual's printed pages (69-75).

**To enter one:** on an FX column in a phrase or table, hold X (EDIT), tap Up or Down to open the list, move with the
arrows, release X. Set the two-digit value with X+arrows. The list has four pages: sequencer, current instrument, instrument
modulation, mixer/effects.

**Quick way for a sound parameter:** highlight it in the Instrument view, press Shift+Left (SHIFT+LEFT) to go to the phrase, then
tap X on an FX column. That parameter's command is inserted.

**What the two digits mean.** Every command has a two-digit hex value, such as 2F.

- `XY` = two separate settings, each 0-F. In PVB2F, 2 is the vibrato speed and F is the depth.
- `XX` = one number, 00-FF. In CUT2F the value is 2F (47).

X+Up/Down changes the first digit, X+Left/Right the second. Times are in **ticks**: a normal step is 6 ticks.

**Relative and absolute (p.69):** relative commands add to the current value and keep adding up until the next note with an
instrument number. 01-7F adds, FF-80 subtracts (FF = -1, F0 = -16). Absolute commands simply set the value.

**Sources.** Sequencer, mixer and effect commands and the common instrument ones are from the manual (6.5.2). Other instrument and
modulation names come from the firmware changelog and open-source file tools for about firmware 4, so a few may have changed. The list on
the M8 screen is the authority, and its help line explains each value. Not documented in any source we found: the exact NTH patterns,
ARC modes and RMX track choices per digit, and CVO and TX. The current name of the ModFX send command is a guess.

## Repeats and note timing

| Command | What it does | X (first digit) | Y (second digit) | Example |
|---|---|---|---|---|
| RET XY | Retrigger: play the note again and again | volume change on each repeat. 0 to 7 gets quieter, 8 to F gets louder | ticks between repeats, 1 to F. If Y is 0, it repeats once after X ticks | RET03 is a steady roll, two hits per step. RET83 gets louder. RET30 is one repeat after 3 ticks |
| DEL XX | Delay the row by XX ticks. In a table: hold the table for XX ticks | one value, both digits |  | DEL03 is half a step late |
| KIL XX | Cut the note dead after XX ticks | one value, both digits |  | KIL00 at once, KIL03 after half a step |
| OFF XX | Release the note after XX ticks. An ADSR envelope plays its release | one value, both digits |  | OFF06 is one step |
| MTT XX | Nudge the row by eighths of a tick. 01 to 7F later, FF down to 80 earlier. Earlier does not work on the first row of a phrase. Does nothing in tables | one value, both digits |  | MTT04 is half a tick late, MTTFC is half a tick early |

## Chance and conditions

| Command | What it does | X (first digit) | Y (second digit) | Example |
|---|---|---|---|---|
| CHA XY | Chance, in a phrase. 0 never, 4 about a quarter, 8 about half, C about 80%, F always | chance for everything to the left, including the note | chance for everything to the right | CHA8F: the note plays half the time, commands to the right always work |
| CHA XX | Chance, in a table. One value for everything to the left. 00 never, 80 half, FF always | one value, both digits |  | CHA40 is a quarter of the time |
| NTH XY | Play only on some passes of the loop, in a phrase. The help line at the bottom of the screen spells out the pattern as you change it | which passes to skip for everything to the left | which passes to skip for everything to the right |  |
| NTH XX | The same in a table. One value for everything to the left | one value, both digits |  |  |
| RND XY | Randomise the previous command in this column | how far the first digit can vary. 0 not at all, F fully | how far the second digit can vary. 0 not at all, F fully | RND0F changes only the second digit |
| RNL XY | Randomise the command to the left | how far the first digit can vary. 0 to F | how far the second digit can vary. 0 to F | RNL0F after a CUT command changes only its second digit. In FX1, phrase: X and Y affect the note and instrument. In a table: the note and velocity |
| SED XX | Set the random seed for this track, so random results come out the same each time | one value, both digits |  | SED01 at the start of a phrase |

## Pitch

| Command | What it does | X (first digit) | Y (second digit) | Example |
|---|---|---|---|---|
| ARP XY | Fast three-note arpeggio: the note, then two more. Counts notes of the scale if one is set | second note, 0 to F semitones up | third note, 0 to F semitones up | ARP37 minor, ARP47 major, ARP0C octaves |
| ARC XY | How ARP plays | mode: direction and number of octaves. The help line names each one | speed: ticks per note | ARC03 is a new note every 3 ticks |
| PSL XX | Slide to this note over XX ticks | one value, both digits |  | PSL06 takes one step |
| PBN XX | Keep bending. 01 to 7F up, FF down to 80 down. Further from 00 is faster | one value, both digits |  | PBN04 slow rise, PBNFC slow fall |
| PVB XY | Vibrato | speed, 0 to F | depth, 0 to F | PVB2F is slow and very deep, PVBF2 is fast and shallow |
| PVX XY | Extreme vibrato: faster and deeper than PVB | speed, 0 to F | depth, 0 to F | PVX44 |
| SCA XY | Scale for this track | key: 0 is C, 1 is C#, up to B for B | scale number, 0 to F | SCA01 is key C with scale 1 |
| SCG XY | Scale for the whole song | key: 0 is C, 1 is C#, up to B for B | scale number, 0 to F | SCG90 is key A with scale 0 |
| TSP XX | Transpose the whole song in semitones | one value, both digits |  | TSP02 is up a tone, TSPFE is down a tone |

## Repeat a command

| Command | What it does | X (first digit) | Y (second digit) | Example |
|---|---|---|---|---|
| REP XX | Repeat the last command in this column on every step, adding XX each time. Runs until another command or REP00. ^^ shows it is still running | one value, both digits |  | CUT20 then REP04 opens the filter. REPFC goes down by 4 each step |
| RTO XX | The value where REP should stop and hold | one value, both digits |  | CUT20, REP04, then RTO80 |

## Moving around the song

| Command | What it does | X (first digit) | Y (second digit) | Example |
|---|---|---|---|---|
| HOP XY | In a phrase: jump to the next phrase. HOPFF is special and stops the track | not used | row to start on in the next phrase, 0 to F | HOP00 cuts the phrase short |
| HOP XY | In a table: jump to another row of this column. Hopping to its own row pauses it | how many times. 0 is for ever | row to jump to, 0 to F | HOP00 loops for ever, HOP20 goes back to row 0 twice |
| SNG XX | Move this track up or down the song by XX rows. Ignored if nothing is there. Not for tables | one value, both digits |  | SNG01 next row, SNGFF one row back |
| RMX XY | Remix: move the tracks to the left to another phrase row | which tracks to the left. The help line shows which | phrase row to play from, 0 to F |  |

## Tables, groove and tempo

| Command | What it does | X (first digit) | Y (second digit) | Example |
|---|---|---|---|---|
| TBL XX | Use table XX for this instrument | one value, both digits |  | TBL05 |
| TBX XX | Run table XX as an extra table alongside. TBX00 stops it | one value, both digits |  | TBX80 |
| THO XX | Jump every column of the table to a row, 00 to 0F | one value, both digits |  | THO08 |
| TIC XX | Table speed. 01 to FB is ticks per row. In a table it sets only its own column | one value, both digits |  | TIC06 is one row per step. TIC00 is one row per note. FC uses the octave, FD the velocity and FE the note to choose the row. FF is very fast (200 Hz) |
| GRV XX | Groove number for this track. Stays until the next GRV | one value, both digits |  | GRV01 |
| GGR XX | Groove number for all tracks | one value, both digits |  | GGR01 |
| TPO XX | Song tempo, in hex | one value, both digits |  | TPO78 is 120 BPM, TPO80 is 128, TPO8C is 140 |

## Playing other instruments

| Command | What it does | X (first digit) | Y (second digit) | Example |
|---|---|---|---|---|
| INS XX | Play or change to instrument XX | one value, both digits |  | INS03 |
| NXT XX | Also play instrument XX on the next track, with the same note and velocity. Not on track 8 | one value, both digits |  | NXT04 makes a layer |

## Main mix

| Command | What it does | X (first digit) | Y (second digit) | Example |
|---|---|---|---|---|
| VMV XX | Main volume | one value, both digits |  |  |
| VT1 to VT8 XX | Volume of track 1 to 8 | one value, both digits |  | VT300 silences track 3 |
| VMX XX | ModFX volume in the mix | one value, both digits |  |  |
| VDE XX | Delay volume in the mix | one value, both digits |  |  |
| VRE XX | Reverb volume in the mix | one value, both digits |  |  |
| EQM XX | Which EQ, 00 to 7F, the whole mix uses | one value, both digits |  |  |
| EQI XX | Which EQ, 00 to 7F, this instrument uses | one value, both digits |  |  |
| DJC XX | DJ filter position. 80 is off, lower and higher filter from each side | one value, both digits |  | DJC40 |
| DJR XX | DJ filter resonance | one value, both digits |  |  |
| DJT XX | DJ filter type | one value, both digits |  |  |

## ModFX

Chorus, phaser and flanger.

| Command | What it does | X (first digit) | Y (second digit) | Example |
|---|---|---|---|---|
| XMT XX | Effect type and phase position. The help line shows what you have chosen | one value, both digits |  |  |
| XMM XX | Depth | one value, both digits |  |  |
| XMF XX | Speed | one value, both digits |  |  |
| XMW XX | Stereo width. 00 is mono, FF is widest | one value, both digits |  |  |
| XMR XX | How much goes on to the reverb | one value, both digits |  |  |

## Delay

| Command | What it does | X (first digit) | Y (second digit) | Example |
|---|---|---|---|---|
| XDT XY | Delay time, in large jumps | left time, 0 to F | right time, 0 to F | XDT36: right side is longer than left |
| XDF XX | Feedback: how many echoes | one value, both digits |  |  |
| XDW XX | Stereo width. 00 is mono, FF is widest | one value, both digits |  |  |
| XDR XX | How much goes on to the reverb | one value, both digits |  |  |

## Reverb

| Command | What it does | X (first digit) | Y (second digit) | Example |
|---|---|---|---|---|
| XRS XX | Room size | one value, both digits |  |  |
| XRD XX | Decay: how long it lasts | one value, both digits |  |  |
| XRM XX | Modulation depth | one value, both digits |  |  |
| XRF XX | Modulation speed | one value, both digits |  |  |
| XRW XX | Stereo width. 00 is mono, FF is widest | one value, both digits |  |  |
| XRZ XX | Freeze. 00 is off, 01 to FF is on | one value, both digits |  | XRZ01 holds the sound |

## Audio inputs

The line input ones need M8 hardware with a line input.

| Command | What it does | X (first digit) | Y (second digit) | Example |
|---|---|---|---|---|
| IVO XX | Line input volume | one value, both digits |  |  |
| IMX XX | Line input to ModFX | one value, both digits |  |  |
| IDE XX | Line input to delay | one value, both digits |  |  |
| IRV XX | Line input to reverb. May appear as IRE | one value, both digits |  |  |
| IV2 IM2 ID2 IR2 XX | The same four for the right input, when the input is set to dual mono | one value, both digits |  |  |
| USB XX | USB input volume | one value, both digits |  |  |

## Every sound instrument

For Wavsynth, Macrosynth, Sampler, FM Synth and Hypersynth.

| Command | What it does | X (first digit) | Y (second digit) | Example |
|---|---|---|---|---|
| VOL XX | Volume up or down from its current value | one value, both digits |  | VOLF0 is 16 quieter |
| PIT XX | Pitch up or down in semitones | one value, both digits |  | PIT0C is an octave up, PITF4 an octave down |
| FIN XX | Fine tuning, up to a semitone either way | one value, both digits |  | FIN10 slightly sharp, FINF0 slightly flat |
| FLT or FIL XX | Filter type | one value, both digits |  |  |
| CUT XX | Filter cutoff | one value, both digits |  | CUT10 opens it a little, CUTF0 closes it a little |
| RES XX | Filter resonance | one value, both digits |  |  |
| AMP XX | Amp drive | one value, both digits |  |  |
| LIM XX | Limiter type | one value, both digits |  |  |
| PAN XX | Left and right position | one value, both digits |  |  |
| DRY XX | Dry level: the sound without effects | one value, both digits |  |  |
| SMX or SCH XX | Send to ModFX. SCH on older firmware, and SMX is our guess at the new name | one value, both digits |  |  |
| SDL XX | Send to delay | one value, both digits |  |  |
| SRV XX | Send to reverb | one value, both digits |  |  |
| ERR XX | Randomise pitch and other settings by XX. Not on Hypersynth | one value, both digits |  | ERR08 for small changes on each note |

## Wavsynth

| Command | What it does | X (first digit) | Y (second digit) | Example |
|---|---|---|---|---|
| OSC XX | Shape or wavetable | one value, both digits |  |  |
| SIZ XX | Size: horizontal size of the wave | one value, both digits |  |  |
| MUL XX | Mult: repeats the wave | one value, both digits |  |  |
| WRP XX | Warp: skews the wave | one value, both digits |  |  |
| MIR XX | Mirror. On wavetables it is SCAN, which sweeps the table | one value, both digits |  |  |
| SNC XX | Start position of the wave | one value, both digits |  |  |

## Macrosynth

| Command | What it does | X (first digit) | Y (second digit) | Example |
|---|---|---|---|---|
| OSC XX | Which model | one value, both digits |  |  |
| TBR XX | Timbre | one value, both digits |  |  |
| COL XX | Color | one value, both digits |  |  |
| DEG XX | Degrade: lower sample rate | one value, both digits |  |  |
| RED XX | Redux: lower bit rate | one value, both digits |  |  |
| TRG XX | Strike the model again. For struck and plucked models | one value, both digits |  |  |

## Sampler

| Command | What it does | X (first digit) | Y (second digit) | Example |
|---|---|---|---|---|
| PLY XX | Play mode: forward, reverse, loop and so on | one value, both digits |  |  |
| STA XX | Start point. Also restarts the sample from there | one value, both digits |  | STA80 is the middle, if START was 00 |
| LOP XX | Loop start | one value, both digits |  |  |
| LEN XX | Length | one value, both digits |  |  |
| DEG XX | Degrade: lower sample rate | one value, both digits |  |  |
| SLI XX | Play slice number XX | one value, both digits |  | SLI03 is the fourth slice |

## FM Synth

| Command | What it does | X (first digit) | Y (second digit) | Example |
|---|---|---|---|---|
| ALG XX | Algorithm: how the four operators connect | one value, both digits |  |  |
| FM1 to FM4 XX | The four macros, MOD1 to MOD4 | one value, both digits |  |  |
| FMP or SNC XX | Phase position. SNC00 can remove a click | one value, both digits |  |  |

## Hypersynth

| Command | What it does | X (first digit) | Y (second digit) | Example |
|---|---|---|---|---|
| CRD XX | Which of the 16 stored chords | one value, both digits |  | CRD02 |
| SHF XX | Shift: fades between the first three notes and the last three. Up or down from its current value | one value, both digits |  |  |
| SWM XX | Swarm: detunes the oscillators. Up or down from its current value | one value, both digits |  |  |
| WID XX | Stereo width | one value, both digits |  |  |
| SUB XX | Sub oscillator. Below 80 is two octaves down, above 80 is one octave down | one value, both digits |  |  |
| SNC XX | Oscillator phase. Above 80 turns half of them upside down, for a pulse sound | one value, both digits |  |  |
| CVO XX | Not explained in any source we found. Read its help line | one value, both digits |  |  |

## MIDI Out and External

| Command | What it does | X (first digit) | Y (second digit) | Example |
|---|---|---|---|---|
| VOL XX | Volume, sent as MIDI CC 7 | one value, both digits |  |  |
| PIT XX | Pitch up or down in semitones | one value, both digits |  |  |
| MPG XX | Program change | one value, both digits |  | MPG00 is often shown as program 1 on the synth |
| MPB XX | Bank | one value, both digits |  |  |
| ADD XX | Add one note above or below, counted in the scale | one value, both digits |  | ADD07, or ADDF4 for 12 below |
| CHD XY | Add two notes to make a chord, counted in the scale | second note, 0 to F up | third note, 0 to F up | CHD37 minor, CHD47 major |
| CCA to CCJ XX | The MIDI controls set up in the instrument. External has fewer than MIDI Out | one value, both digits |  |  |

## Envelopes

Each instrument has 4 modulation slots. The last character is the slot, so AT1 is attack in slot 1 and AT3 is attack in slot 3.

| Command | What it does | X (first digit) | Y (second digit) | Example |
|---|---|---|---|---|
| EA1 XX | Amount | one value, both digits |  |  |
| AT1 XX | Attack (AHD, ADSR, Trig) | one value, both digits |  |  |
| HO1 XX | Hold (AHD, Trig) | one value, both digits |  |  |
| DE1 XX | Decay. On a Trig envelope it may be SU1 | one value, both digits |  |  |
| SU1 XX | Sustain (ADSR) | one value, both digits |  |  |
| PK1 XX | Peak (Drum) | one value, both digits |  |  |
| BO1 XX | Body (Drum) | one value, both digits |  |  |
| ET1 XX | Restart. 01 to FF restarts it, 00 does nothing | one value, both digits |  | ET101 restarts slot 1 |

## LFO and tracking

Also numbered 1 to 4 for the slot.

| Command | What it does | X (first digit) | Y (second digit) | Example |
|---|---|---|---|---|
| LA1 XX | LFO amount | one value, both digits |  |  |
| LO1 XX | LFO shape | one value, both digits |  |  |
| LS1 XX | LFO trigger mode | one value, both digits |  |  |
| LF1 XX | LFO speed | one value, both digits |  |  |
| LT1 XX | Restart the LFO from position XX | one value, both digits |  | LT100 from the start, LT180 from halfway |
| TA1 XX | Tracking amount | one value, both digits |  |  |
| TS1 XX | Tracking source, such as note or velocity | one value, both digits |  |  |
| TL1 XX | Tracking low value | one value, both digits |  |  |
| TH1 XX | Tracking high value | one value, both digits |  |  |
| TX1 XX | Listed for Tracking but not explained in any source we found | one value, both digits |  |  |

Mixer and effect commands change the real mixer and effect settings, which stay changed until set again.
