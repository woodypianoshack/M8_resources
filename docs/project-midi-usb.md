# M8 project, files, rendering, MIDI, USB and problems

PC keys: **Z** = OPTION, **X** = EDIT, **Shift**, **Space** = PLAY. Page numbers are the manual's printed pages.

## Project view (p.38)

Shift+Up from Song view.

| Row | Use |
|---|---|
| TEMPO | X+arrows, or tap X in time |
| TRANSPOSE, GROOVE, SCALE | Song-wide defaults. They apply when you release X |
| LIVE QUANTIZE | When cued chains start in live mode |
| MIDI | SETTINGS, MAPPINGS |
| NAME, PROJECT | Name the song; LOAD, SAVE, NEW |
| EXPORT/SHARE | RENDER (audio), BUNDLE |
| CLEAR UNUSED | Removes unused phrases and chains, or instruments and tables |
| INST. POOL, TIME STATS | Shortcuts to those views |
| SYSTEM | SETTINGS, USB-DRIVE |

**Saving:** set NAME, then SAVE. Do it often. The song file holds everything except the samples: moving or deleting a sample
breaks the song. **BUNDLE** makes a folder in `/Bundles` with the song and its samples, best for archiving or sharing.

Loading a song during playback queues it: the change happens at the end of the chain.

## Render to audio (p.47)

Project > RENDER. Choose first and last song row, repeats, tracks, which effects to include, 16 or 32-bit, and a name. MIXED = one
file, STEMS = one file per track. Files go to `/Renders`.

## System settings (p.40)

Font size, theme, NOTE PREVIEW (hear notes as you enter them), recording count-in and metronome, SONG TEMPLATE (use the current
song as the starting point for new ones), USB audio mode and routing, key repeat (KEY DELAY:REP). Backlight, battery, line-in gate and
headphone protection only matter on the real M8.

## USB audio (p.40-41, 65)

- Stereo by default. **USB AUDIO MODE** can send every track separately. The 6.5.0 release notes list 24 channels: 1-2 mix, 3-18 tracks,
  19-20 ModFX, 21-22 delay, 23-24 reverb. Good for recording into a DAW.
- **USB MAIN OUT**: MIX, PRE:TRACK/EFFECT, LINE IN, MIX AND MONITOR, POST:MIX.
- Computer sound can go into the M8: raise USB in the mixer, or record it with SRC = USB in the sample editor.

## MIDI (p.43-45)

- **SYNC IN / SYNC OUT**: clock, transport, song position, or combinations.
- **Record notes from a keyboard:** Project > MIDI SETTINGS, set REC. NOTE CHAN to your keyboard's channel. In Phrase view put the
  cursor on the N column and play. While the song plays, notes land on the current step. With the cursor on
  another column you only hear them. Options: record velocity, and record delay/note-off.
- **Use the M8 as a sound module:** TRACK MIDI INPUT gives each track a channel and an instrument. MODE: MONO, LEGATO, or POLY (tracks on
  the same channel share a chord).
- **Map a knob:** cursor on the parameter, hold Z (OPTION) and turn the knob. Edit ranges in MIDI MAPPINGS; X+Z deletes one. Up to 128 per
  song.
- Launchpad Pro MK3 is supported as a control surface.

## Problems (p.66-67)

| Problem | Try |
|---|---|
| Keys do the wrong thing | m8c and m8.run have different defaults: see keys-and-setup.md |
| Letters play notes or do nothing in m8c | Keyjazz is on: press Esc |
| No sound | Browser or m8c microphone permission; right output device; F12 in m8c; mixer volume; mutes (Z+Shift+Space clears) |
| "CPU TOO BUSY" | Slow SD card. Use mono, 16-bit samples, fewer at once, avoid playing far above original pitch |
| Samples missing from the list | Use LOAD on the SAMPLE row, not the preset LOAD at the top |
| "Failed to load" | File must be PCM WAV, 8/16/24/32-bit, path under 128 characters |
| High notes do not play | Sample too heavy: convert to mono or a lower bit depth |
| Not detected | Different USB cable (with data), no hub, close other M8 apps |
| A note never ends | Put OFF in the N column (X+Z on an empty note), or use KIL or an envelope |
| Changed one part and another changed too | Same phrase used twice (`*`). Clone with Shift+(Z, X) |
| Sound does not follow the chain transpose | TRANSP. is off in the instrument |
