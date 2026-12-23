# M8_resources

Helping the owner learn and use the **Dirtywave M8** tracker. The owner runs **M8 Headless** (Teensy 4.1) with a computer as screen,
keyboard and sound card, and has no physical M8. `index.html` is the cheat sheet.

Public GitHub repo: `woodypianoshack/M8_resources`, branch `main`. The owner sets up GitHub Pages for `index.html`; the live page
will be <https://woodypianoshack.github.io/M8_resources/>. Once it is on, every push to `main` updates it. Keep `index.html` at the repo root so the address stays the same.

## Layout

```
index.html     Cheat sheet, one self-contained page for GitHub Pages. Content is in the arrays in its script and in the HTML.
               Key notation: [[Shift+Z>X]] (+ hold, > then, / or, *2 double tap, U D L R A arrows)
docs/          Our own notes, in our own words (can be public). README.md lists the files.
scripts/       convert_docs.py: manual PDF to Markdown (pymupdf4llm)
reference/     GITIGNORED
  dirtywave-docs/   Official manual PDF and layout PNG
  markdown/         m8-operation-manual.md: FULL manual, page markers per page
    overrides/      Hand-corrected pages and figure descriptions used by the script
  firmware/         Headless changelog, setup guide and m8c README, saved 2026-12-23
```

## Rules

- **Always give PC keys**, with the M8 button in brackets: Z = OPTION, X = EDIT, Left Shift = SHIFT, Space = PLAY, arrows.
  These are the m8.run defaults. m8c's defaults differ (docs/keys-and-setup.md).
- Never commit anything from `reference/`, or any PDF. Write docs in our own words.
- The owner runs the latest Headless firmware (6.6.5 on 2026-12-23). The manual is for 6.5.2, so check `docs/firmware-changes.md` for newer behaviour.
- Small text is hard for the owner to read: keep pages large and high-contrast.
- Don't commit or push unless the owner asks.
- The same notes are kept in the Claude project's memory for use away from the Mac. When docs change, update that copy.

## Answering questions

Start with `docs/`. For detail, search `reference/markdown/m8-operation-manual.md` and cite the printed page, which is in each
page marker, e.g. "p.24". The PDF page is the printed page + 7.
