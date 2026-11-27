# Installing MIDI Player

[MIDI Player](https://thunderstore.io/c/webfishing/p/EthersWolfPark/MIDI_Player/) imports `.mid` files directly. It needs GDWeave, but **not** loopMIDI, a MIDI keyboard, a virtual MIDI port, Python or TuxGuitar.

## Downloads

| Item | Link |
|---|---|
| MIDI Player 1.1.0 | [Thunderstore](https://thunderstore.io/c/webfishing/p/EthersWolfPark/MIDI_Player/) · [GitHub](https://github.com/faytleingod499/MIDIPlayer) |
| GDWeave 2.0.14 | [Thunderstore](https://thunderstore.io/c/webfishing/p/NotNet/GDWeave/) · [GitHub zip](https://github.com/NotNite/GDWeave/releases/download/v2.0.14/GDWeave.zip) |
| .NET 8 Runtime x64 | [Microsoft](https://dotnet.microsoft.com/en-us/download/dotnet/8.0) — Desktop Runtime also works |
| VC++ 2015–2022 x64 | [Microsoft](https://aka.ms/vs/17/release/vc_redist.x64.exe) |
| Protontricks (Linux) | [GitHub](https://github.com/Matoking/protontricks) |

GDWeave is archived but is still required by MIDI Player 1.1.0.

## Windows

### Easiest: mod manager

1. Install r2modman or Thunderstore Mod Manager.
2. Select WEBFISHING.
3. Install **MIDI Player**; accept the **GDWeave** dependency.
4. If the game does not load, install the .NET 8 Runtime and VC++ redistributable above.
5. Launch through Steam.

### Manual

1. Install WEBFISHING, launch it once, then quit.
2. Steam → right-click **WEBFISHING** → **Manage → Browse local files**.
3. Extract `GDWeave.zip` into the game folder. You should see `GDWeave\` and `winmm.dll` next to `webfishing.exe`.
4. Install **.NET 8 Runtime x64** and **VC++ 2015–2022 x64** if missing.
5. Extract the MIDI Player zip so this exists:
   ```text
   GDWeave\mods\MIDIPlayer\manifest.json
   ```
6. Launch the game, equip the guitar and open the guitar menu.

No Steam launch options are needed on Windows.

## Linux and Steam Deck

1. Install WEBFISHING, enable **Steam Play/Proton**, launch once, then quit. This creates the Proton prefix.
2. Steam → WEBFISHING → **Manage → Browse local files**.
3. Extract `GDWeave.zip` next to `webfishing.exe`:
   ```text
   webfishing.exe
   winmm.dll
   GDWeave/
   ```
4. Steam → WEBFISHING → **Properties → Launch Options**:
   ```text
   WINEDLLOVERRIDES="winmm=n,b" %command%
   ```
5. Install [Protontricks](https://github.com/Matoking/protontricks).
6. Install the Windows dependencies into the game's prefix:
   ```sh
   protontricks 3146520 dotnetdesktop8
   protontricks 3146520 vcrun2022
   ```
   Flatpak:
   ```sh
   flatpak run com.github.Matoking.protontricks 3146520 dotnetdesktop8
   flatpak run com.github.Matoking.protontricks 3146520 vcrun2022
   ```
7. Extract MIDI Player so this exists:
   ```text
   GDWeave/mods/MIDIPlayer/manifest.json
   ```
8. Launch the game and open the guitar menu.

**Steam Deck:** do the file work in Desktop Mode; Protontricks is available through Discover. Return to Game Mode afterward.

## Verify

```text
WEBFISHING/
├── webfishing.exe
├── winmm.dll
└── GDWeave/
    └── mods/
        └── MIDIPlayer/
            ├── manifest.json
            └── ...
```

In game: equip the guitar → open the guitar menu → the **MIDI Player** window appears → **Import…** a `.mid` → **Play**.

Keep **Fit the song to the guitar's range** enabled. Use **Repeat** for loop files and **Keep playing when menu is closed** if you want to walk around.

## Troubleshooting

- **Game does not start on Linux:** check the launch option, install .NET/VC++ in the prefix, then try the `bcryptprimitives.dll` workaround in the [GDWeave README](https://github.com/NotNite/GDWeave#troubleshootingtips).
- **Mod not visible:** verify `GDWeave/mods/MIDIPlayer/manifest.json`; avoid a doubled `MIDIPlayer/MIDIPlayer/` path.
- **Protontricks cannot find the game:** launch WEBFISHING with Proton once first.
- **`dotnetdesktop8` fails:** run the .NET 8 x64 installer with:
  ```sh
  protontricks-launch --appid 3146520 /path/to/windowsdesktop-runtime-8.x.x-win-x64.exe
  ```
- **Stopped working after a game update:** GDWeave is archived; check the mod pages for a newer loader or mod build.

Ready-made `.mid` files: [teef22/webfishing-guitar-midi](https://github.com/teef22/webfishing-guitar-midi).
