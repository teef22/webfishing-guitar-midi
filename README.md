# Webfishing Guitar MIDI

Fan-made, single-guitar MIDI transcriptions for the Webfishing guitar.

This repo turns official tabs, sheet music and credited solo arrangements into `.mid` files that work with Webfishing guitar players/mods. Each song keeps its sources, transcription notes, and playable variants together, so the result is reproducible and easy to check.

## Contents

```text
songs/
├── akira-yamaoka/theme-of-laura/
├── christopher-larkin/bone-bottom/
├── christopher-larkin/choral-chambers/
├── christopher-larkin/city-of-tears/
├── christopher-larkin/dirtmouth/
├── christopher-larkin/hollow-knight-main-theme/
├── christopher-larkin/last-dive/
├── christopher-larkin/nyleth/
├── darren-korb/good-riddance/
├── elton-john/rocket-man/
├── free-throw/two-beers-in/
├── gustavo-santaolalla/the-last-of-us-main-theme/
├── half-moon-run/full-circle/
├── john-denver/annies-song/
├── jonathan-coulton/still-alive/
├── marcin-przybylowicz/the-wolven-storm/
├── norihiko-hibino/snake-eater/
└── kristofer-maddigan/
    ├── carnival-kerfuffle/
    ├── die-house/
    ├── dont-deal-with-the-devil/
    ├── floral-fury/
    ├── inkwell-isle-two/
    ├── murine-corps/
    └── winner-takes-all/
```

Each song folder contains:

- `midi/` — ready-to-play `.mid` files.
- `README.md` — source links, section map, what is included/omitted, and usage notes.
- `sources/` — official tabs/sheet music and reference links.
- `transcription/` — the note patterns and section arrangement used to generate the MIDI.

## Catalog

| Song | Artist | Variants | Status |
|---|---|---|---|
| [Full Circle](songs/half-moon-run/full-circle/) | Half Moon Run | full, short, loop-verse, loop-chorus | Available |
| [Rocket Man](songs/elton-john/rocket-man/) | Elton John | full | Available |
| [Good Riddance](songs/darren-korb/good-riddance/) | Darren Korb (Hades) | full | Available |
| [Annie's Song](songs/john-denver/annies-song/) | John Denver | full | Available |
| [Two Beers In](songs/free-throw/two-beers-in/) | Free Throw | full | Available |
| [The Wolven Storm](songs/marcin-przybylowicz/the-wolven-storm/) | Marcin Przybyłowicz (The Witcher 3) | full | Available |
| [Snake Eater](songs/norihiko-hibino/snake-eater/) | Norihiko Hibino (Metal Gear Solid 3) | full | Available |
| [Still Alive](songs/jonathan-coulton/still-alive/) | Jonathan Coulton (Portal) | full | Available |
| [The Last of Us - Main Theme](songs/gustavo-santaolalla/the-last-of-us-main-theme/) | Gustavo Santaolalla | full | Available |
| [Theme of Laura](songs/akira-yamaoka/theme-of-laura/) | Akira Yamaoka (Silent Hill 2) | full | Available |
| [Hollow Knight - Main Theme](songs/christopher-larkin/hollow-knight-main-theme/) | Christopher Larkin (Hollow Knight) | full | Available |
| [Dirtmouth](songs/christopher-larkin/dirtmouth/) | Christopher Larkin (Hollow Knight) | full | Available |
| [City of Tears](songs/christopher-larkin/city-of-tears/) | Christopher Larkin (Hollow Knight) | full | Available |
| [Choral Chambers](songs/christopher-larkin/choral-chambers/) | Christopher Larkin (Silksong) | full | Available |
| [Bone Bottom](songs/christopher-larkin/bone-bottom/) | Christopher Larkin (Silksong) | full | Available |
| [Nyleth](songs/christopher-larkin/nyleth/) | Christopher Larkin (Silksong) | full | Available |
| [Last Dive](songs/christopher-larkin/last-dive/) | Christopher Larkin (Silksong) | full | Available |
| [Carnival Kerfuffle](songs/kristofer-maddigan/carnival-kerfuffle/) | Kristofer Maddigan (Cuphead) | full | Available |
| [Die House](songs/kristofer-maddigan/die-house/) | Kristofer Maddigan (Cuphead) | full | Available |
| [Inkwell Isle Two](songs/kristofer-maddigan/inkwell-isle-two/) | Kristofer Maddigan (Cuphead) | full | Available |
| [Floral Fury](songs/kristofer-maddigan/floral-fury/) | Kristofer Maddigan (Cuphead) | full | Available |
| [Murine Corps](songs/kristofer-maddigan/murine-corps/) | Kristofer Maddigan (Cuphead) | full | Available |
| [Don't Deal with the Devil](songs/kristofer-maddigan/dont-deal-with-the-devil/) | Kristofer Maddigan (Cuphead) | full | Available |
| [Winner Takes All](songs/kristofer-maddigan/winner-takes-all/) | Kristofer Maddigan (Cuphead) | full | Available |

See each song's `README.md` for its sources, section map and transcription notes. Source tabs and PDFs are linked, not redistributed.

## MIDI variants

| Suffix | Purpose |
|---|---|
| `.full.mid` | Complete song form, with section markers |
| `.short.mid` | Official/condensed arrangement; quick performance |
| `.loop-verse.mid` | Seamless verse loop for background play |
| `.loop-chorus.mid` | Seamless chorus loop |

Each song lists its available variants in its README; not every song has every suffix.

All files are single acoustic-guitar arrangements. Vocals, bass, drums, and lead solos are omitted unless a song README says otherwise. Notes are kept within the game's MIDI 40–79 range. Section names are stored as MIDI marker events — MIDI has no literal comments or blank lines.

## Players and mods

These are the tools that can play the files. The in-game mods are the most reliable and allow the guitar to keep playing with the menu closed.

| Tool | Type | Notes |
|---|---|---|
| [MIDI Player](https://github.com/faytleingod499/MIDIPlayer) | In-game mod | Imports `.mid` directly; no MIDI device or loopback. Best fit for these files. |
| [MIDI Strummer](https://github.com/puppy-girl/MidiStrummer/) | In-game mod | Plays live MIDI input through a virtual MIDI port (loopMIDI on Windows; ALSA/IAC elsewhere). |
| [PotatoMidi](https://github.com/binury/PotatoMidi) | In-game mod | Configurable MIDI playback; guitar plus vocals/SFX. Power-user setup. |
| [KevAquila's Guitar Player](https://github.com/KevAquila/WEBFISHING-Guitar-Player) | Standalone app | Windows; no mod; plays MIDI via input simulation. |
| [webfishing-midi](https://github.com/yobson1/webfishing-midi) | Standalone CLI | Cross-platform; no mod; input simulation; terminal UI. |

New to modding? See the [Windows/Linux installation guide](docs/installation.md) for GDWeave, .NET/VC++ and MIDI Player setup.

## Dependencies

- [GDWeave](https://github.com/NotNite/GDWeave) — mod loader required by the in-game mods above. It is archived but still works with the current game. On Linux/Proton, set `WINEDLLOVERRIDES="winmm=n,b" %command%`. See its README for .NET 8/VC++ runtime notes.
- [GDPatch](https://github.com/GDPatch/GDPatch) — general Godot runtime patcher and the successor direction for GDWeave. Not required for these `.mid` files; useful for future mod compatibility/development.

## Tools and sources

- [Webfishing Guitar Sequencer](https://sequencer.webfishing-guitar.com/) — browser tab/MIDI editor built around the game's guitar.
- [TuxGuitar](https://github.com/helge17/tuxguitar) — free open-source tab/Guitar Pro editor; export MIDI. Arch Linux: [AUR package](https://aur.archlinux.org/packages/tuxguitar).
- Official tabs and sheet music — linked per song in each `README.md`.
- More places to find `.mid` files: [MIDI sources](docs/midi-sources.md) — reference tabs and general archives; credited per song.

## Building and verifying

The MIDI files are generated from the song's `transcription/` data. Tooling: Python 3.11+, `mido`, `PyYAML`, `pytest`.

```sh
python3 -m venv .venv
.venv/bin/pip install -e '.[dev]'

make build      # regenerate .mid files and SHA256SUMS
make checksums  # refresh SHA256SUMS only
make verify     # check bars, notes, markers, range, polyphony, size
make test       # run the test suite
```

See [`docs/midi-conventions.md`](docs/midi-conventions.md) and [`docs/transcription-workflow.md`](docs/transcription-workflow.md).

## How to use

1. Open a song's `midi/` folder and pick a variant.
2. Install one of the players above.
3. Import/play the `.mid`.
   - MIDI Player: enable **Fit the song to the guitar's range**; use **Repeat** for loop files.
   - MIDI Strummer: route a MIDI player to a virtual port.
4. Keep the guitar menu open, or enable **Keep playing when menu is closed** where supported.

## Legal

Fan-made, non-commercial transcriptions for personal use. Song compositions, official tabs and source arrangements remain the property of their respective artists/authors. This repo is not affiliated with Webfishing, GDWeave, GDPatch, or any listed mod/tool. Source links and credits are kept in each song folder.
