# M8 firmware: what is newer than the manual

The manual we use describes firmware **6.5.2** (April 2026). The Headless release folder had **6.6.5** (13 December 2026) when
checked on 23 December 2026. Source: `changelog.txt` in <https://github.com/Dirtywave/M8HeadlessFirmware>. The changelog covers all M8
models, so some entries only concern the hardware. On 23 December 2026 the owner said that they run
the latest Headless firmware, so 6.6.5, and everything below applies.

PC keys: **Z** = OPTION, **X** = EDIT, **Shift**, **Space** = PLAY.

## New in 6.6

- **Song view, whole row:** on track 1 press Left twice to select the row. Space cues it, X+Up/Down moves it. Z+Left/Right or
  X+Left/Right colours it as a bookmark, X+Z clears that.
- **Song view, deeper clone:** Shift+(Z, X X X), a third tap, also clones the instruments (6.6.1).
- **Quick FX from mixer and effects:** tap X on a mixer or effect parameter, then X on an FX column inserts its command (6.6.1).
- **Hypersynth SHAPE:** saw, soft saw, dark saw, soft square, triangle and several sines.
- **ModFX:** a comb filter type.
- **EQ view:** live spectrum.
- **Firmware update from the SD card** in System Settings, from 6.6 on. We have not confirmed that it works on Headless.
- **ADSR:** a repeated note continues from the current level instead of from zero.
- MIDI instruments send CC values only when needed (6.6.3 C), not on every note.
- Many fixes to RET, RMX, REP, tables and envelopes. If one of these misbehaves, update first.

## New in 6.5 (already in the manual)

USB drive mode, better and multichannel USB audio, MTT command, PPQ setting per groove.
