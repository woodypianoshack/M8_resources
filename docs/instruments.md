# M8 instruments and modulation

PC keys: **Z** = OPTION, **X** = EDIT, **Shift**, **Space** = PLAY. Page numbers are the manual's printed pages.

## Settings shared by all types (p.16)

| Setting | What it does |
|---|---|
| TYPE | WAVSYNTH, MACROSYN, SAMPLER, FMSYNTH, HYPERSYN, MIDI OUT, EXTERNAL, or NONE |
| LOAD / SAVE | Instrument presets on the SD card |
| NAME | Shown in the pool and used when saving |
| TRANSP. | OFF = ignore chain, project and scale transposition (use for drums) |
| TBL.TIC | Speed of the instrument's table |
| EQ | One of 128 shared EQ slots; press X on it to open the editor |

### Filter, amp and mixer block (all sound-making types)

- **FILTER**: off, low-pass, high-pass, band-pass, band-stop, LP>HP, ZDF low-pass, ZDF high-pass. Wavsynth also has
  four "WAV" filters that act on the waveform itself. **CUTOFF**, **RES** follow. In LP>HP, RES sets a high-pass.
- **AMP**: drive. **LIM**: what happens above maximum: CLIP (hard), SIN, FOLD, WRAP, POST (after the filter),
  POST:AD (softer), POST:W1-W3 (folding after the filter).
- **PAN**: 80 = centre. **DRY**: level. **MFX / DEL / REV**: sends to ModFX, delay and reverb.

## Which type to use

| Type | Good for |
|---|---|
| Wavsynth | Chiptune, simple waves, wavetables, noise |
| Macrosynth | Many ready-made models: analogue, vowels, strings, bells, 808-style drums, noise |
| Sampler | Drums, loops, chopped breaks, recorded sounds |
| FM Synth | Bells, electric pianos, metallic bass |
| Hypersynth | Wide chords and pads on a single track |
| MIDI Out | Playing external gear or computer software |
| External | MIDI out plus the returned audio through the M8's filter and effects |

## Wavsynth (p.50)

SHAPE: pulse 12/25/50/75%, saw, triangle, sine, pitched noise, noise, then 61 wavetables. SIZE = length of the wave
(tone and grit), MULT = repeats the wave (like hard sync), WARP = skews it, SCAN = mirrors it, or moves through
the 64 waves of a wavetable. For PWM: PULSE 50% and modulate SCAN (the manual's text calls it MIRROR).

Wavetables (p.82-89), 09-45:
- OSC: 09 CRUSH, 0A FOLDING, 0B FREQ, 0C FUZZY, 0D GHOST, 0E GRAPHIC, 0F LFOPLAY, 10 LIQUID, 11 MORPHING, 12 MYSTIC,
  13 STICKY, 14 TIDAL, 15 TIDY, 16 TUBE, 17 UMBRELLA, 18 UNWIND, 19 VIRAL, 1A WAVES
- BNK: 1B DRIP, 1C FROGGY, 1D INSONIC, 1E RADIUS, 1F SCRATCH, 20 SMOOTH, 21 WOBBLE
- HRM: 22 ASYMMTRY, 23 BLEEN, 24 FRACTAL, 25 GENTLE, 26 HARMONIC, 27 HYPNOTIC, 28 ITERATIV, 29 MICROWAV, 2A PLAITS01,
  2B PLAITS02, 2C RISEFALL, 2D TONAL, 2E TWINE
- EFX: 2F ALIEN, 30 CYBERNET, 31 DISORDR, 32 FORMANT, 33 HYPER, 34 JAGGED, 35 MIXED, 36 MULTIPLY, 37 NOWHERE,
  38 PINBALL, 39 RINGS, 3A SHIMMER, 3B SPECTRAL, 3C SPOOKY, 3D TRANSFRM, 3E TWISTED, 3F VOCAL, 40 WASHED, 41 WONDER,
  42 WOWEE, 43 ZAP
- VOX: 44 BRAIDS, 45 VOXSYNTH

## Macrosynth (p.52, p.76-80)

Based on Mutable Instruments Braids. SHAPE picks the model; TIMBRE and COLOR change meaning with it. DEGRADE lowers the
sample rate, REDUX the bit depth.

| Model | TIMBRE | COLOR |
|---|---|---|
| CSAW (CS80-like saw) | notch width | notch depth and polarity |
| MORPH | triangle > saw > square > pulse | darkens and reshapes |
| SAW SQUARE | phase / pulse width | saw to square |
| SINE TRIANGLE | fold amount | sine / triangle balance |
| BUZZ | sine to buzzy comb | detune of two voices |
| SQUARE SUB, SAW SUB | width | sub oscillator, -1 or -2 octaves |
| SQUARE SYNC, SAW SYNC | synced pitch | mix |
| TRIPLE saw/square/triangle/sine | tuning of one extra oscillator | tuning of the other (both snap to intervals) |
| TRIPLE RING | second sine's frequency | third sine's frequency |
| SAW SWARM (7 saws) | detune | high-pass |
| SAW COMB | comb tuning | feedback; 80 = none |
| TOY | clock rate | glitches |
| DIGITAL FILTER LP/PK/BP/HP | cutoff | saw to square |
| VOSIM | formant frequency | the other formant |
| VOWEL, VOWEL FOF | vowel a-e-i-o-u | shifts the formants |
| HARMONICS | centre harmonic | spread |
| FM, FEEDBACK FM, CHAOTIC FEEDBACK FM | modulation amount | frequency ratio |
| PLUCKED | damping | pluck position |
| BOWED | friction | bow position |
| BLOWN, FLUTED | air pressure | shape of the instrument |
| STRUCK BELL | damping | inharmonicity |
| STRUCK DRUM | damping | brightness |
| KICK (808) | decay | tone |
| SNARE (808) | tone | snappiness |
| CYMBAL (808) | filter cutoff | tone / noise balance |
| WAVETABLES | position | which of 20 tables |
| WAVE MAP | X on a 16x16 grid | Y |
| WAV LINE | position | interpolation |
| WAV PARAPHONIC (4 voices) | wave | chord; 00 = thick unison |
| FILTERED NOISE | resonance | low-pass to high-pass |
| TWIN PEAKS NOISE | resonance | spacing of the peaks |
| CLOCKED NOISE | repetition | number of levels |
| GRANULAR CLOUD, PARTICLE NOISE | density | pitch randomness |
| DIGITAL MOD | bit rate | data value |

## FM Synth (p.58-59)

Four operators, A to D. Each has a shape (SIN, SW2-SW6, TRI, SAW, SQU, PUL, IMP, NOISE, then wavetables), RATIO (1.00 = the
note, 2.00 = an octave up, 0.50 = an octave down), LEV/FB (level / feedback) and two MOD slots.

Algorithms (`>` modulates, `+` mixes): 00 A>B>C>D. 01 [A+B]>C>D. 02 [A>B+C]>D. 03 [A>B+A>C]>D. 04 [A+B+C]>D.
05 [A>B>C]+D. 06 [A>B>C]+[A>B>D]. 07 [A>B]+[C>D]. 08 [A>B]+[A>C]+[A>D]. 09 [A>B]+[A>C]+D. 0A [A>B]+C+D.
0B A+B+C+D (additive, no FM).

An operator you hear sets loudness; an operator that modulates sets brightness. MOD1-MOD4 are four macros: in an
operator's MOD slot choose the macro and its target (LEV level, RAT ratio, PIT pitch, FBK feedback), then drive the macro
with an envelope, LFO or FX command. With LEV or FBK assigned, 00 on the macro means none and full means the set value.
Copy an operator: Shift+Z, paste: Shift+X, with the cursor on it.

## Hypersynth (p.60)

Six-note saw chords from one track. 16 chord slots, each with up to 6 intervals. SCALE = scale to follow (00 = song).
SHIFT = fade between intervals 1-3 and 4-6. SWARM = detune. WIDTH = stereo. SUBOSC = below 80 adds a sub 2 octaves
down, above 80 1 octave down. Firmware 6.6 adds a SHAPE setting.

## MIDI Out and External (p.62, p.64)

PORT (MIDI+USB, MIDI, USB, Internal), CHANNEL 1-16, BANK:PG (program change), and CCs: up to 10 (A-J) for MIDI Out, 4
(A-D) for External. On Headless use the USB port. External also has INPUT (line-in or USB); turn that input down in
the mixer, or you will hear it twice. External audio cannot be rendered offline: record it in the Sample Editor with
SRC = TR1-TR8.

## Modulation: four slots per instrument (p.18-21)

From the Instrument view press Shift+Up. For each slot choose a type, DEST (what it changes) and AMT (how much).

| Type | Settings | Use |
|---|---|---|
| AHD | ATK, HOLD, DEC | Most sounds. Note length does not matter |
| ADSR | ATK, DEC, SUS, REL | Held notes. Needs OFF to release |
| DRUM | PEAK, BODY, DEC | Kicks and snares with a sharp hit |
| LFO | OSC (shape), TRIG, FREQ | Vibrato, wobble, sweeps |
| TRIG | AHD plus SRC | Fired by another instrument (00-7F) or track (80-87 = tracks 1-8). Good for sidechain ducking: use a negative amount |
| TRACKING | SRC, LVAL, HVAL | Note or velocity controls a parameter. Swap LVAL and HVAL to invert |

- Times are in ticks, so they follow the tempo.
- LFO shapes: triangle, sine, ramp down/up, exponential down/up, square down/up, random, drunk; versions ending in T run
  much faster. TRIG: FREE (never resets), RETRIG (restarts per note), HOLD (one pass, stays), ONCE (one pass, returns).
- A slot can change its neighbour (1>2>3>4>1): set DEST to MOD AMT, MOD RATE or MOD BOTH. For example, slot 1 (AHD) with
  DEST MOD AMT fades in a vibrato LFO in slot 2.

## Instrument Pool (p.22)

List of all instruments with level, sends and EQ. Reach it from Instrument Modulation with Shift+Up, or from Project view.
Good for a quick balance and for reordering.
