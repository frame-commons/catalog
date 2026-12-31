# Steam Frame community software catalog

Public source code for the Valve Steam Frame, sorted by the piece of the headset each project
provides. The catalog rebuilds itself every week from GitHub. It lists what we have found so far,
not everything that exists: see "Getting listed" below.

- **[catalog.json](catalog.json)** is the same list as data, for installers, launchers and
  other lists to read. Use it freely.
- **[GUIDE.md](GUIDE.md)** is the field guide: for each part of the headset, the open tools worth
  installing first, the alternatives and their limits.
- **[COMPAT.md](COMPAT.md)** shows which projects were tested on which headset update. Anyone can add a
  line with the [compatibility report form](https://github.com/frame-commons/catalog/issues/new?template=compat.yml).
- **[CHANGES.md](CHANGES.md)** says what changed at each build: new projects, ones that left or
  were archived, section moves, big star jumps, first manifests. Subscribe with the Atom feed
  [changes.xml](changes.xml); the same history as data is [changes.json](changes.json).
- **[spec/steam-frame-yml.md](spec/steam-frame-yml.md)** describes `steam-frame.yml`, a small
  optional file a project keeps in its own repo to describe itself.

## Related

[awesome-steam-frame](https://github.com/kosantosbik/awesome-steam-frame) is the hand-kept list most people know,
and its links seeded this catalog. It covers games and hardware more widely; this catalog adds data,
manifests and compatibility records.

## Getting listed

Any one of these works. None of them makes your project part of frame-commons or asks
anything of you.

1. Add the GitHub topic `steam-frame` to your repository. It shows up under "Not sorted yet"
   at the next weekly build.
2. Add a [`steam-frame.yml`](spec/steam-frame-yml.md) to your repository root. Two lines are
   enough, and the catalog then files you under the right sections and keeps your entry
   current. Add `tested:` records and you appear in [COMPAT.md](COMPAT.md).
3. Open a pull request adding a line to [data/projects.yml](data/projects.yml), for your own
   project or someone else's.

To be left out, open an issue or a pull request adding your repo to
[data/excluded.yml](data/excluded.yml).

If you wrote a Frame tool and can no longer look after it, frame-commons can keep it working for you,
with your name and licence unchanged and only with your written yes: [docs/adoption-policy.md](docs/adoption-policy.md).

## The catalog

Descriptions are our one-line summaries or the repository's own GitHub description; if one is
wrong, a pull request to [data/projects.yml](data/projects.yml) fixes it. "none found" in the Licence
column means the repo has no licence file, so its code is public but not open source until its author adds one.

**Touches** says what installing and running the project changes on the headset: `root`,
`readonly-off` (turns off the read-only system), `system-files` (writes outside the home folder,
which an update may undo), `autostart`, `injects` (loads into other apps as a layer or driver),
`patches` (edits Steam, SteamVR or OS files), `listens` (opens a port), `internet`, `cameras`, `mic`.
It covers the default install; optional extras are left out. "home only" means none of these. It comes from the project's own `steam-frame.yml` where it has one;
otherwise it is our reading of the README and install steps on the date in `catalog.json`, not an
audit of the code. Blank means nobody has looked yet. Authors: a `touches:` line in your
[manifest](spec/steam-frame-yml.md) replaces our reading.

**Activity** is a fact about the last push, not a verdict on the project. It counts days from the
repository's last push to any branch (GitHub's `pushed_at`) to the day of the build:

| Mark | Means |
|---|---|
| active | pushed in the last 60 days |
| quiet | last push 61 to 365 days ago |
| dormant | no push for more than a year |
| archived | the owner archived the repository on GitHub (wins over the push date) |

The two numbers live in one place, `ACTIVE_DAYS` and `QUIET_DAYS` in
[fccatalog/render.py](fccatalog/render.py). A quiet project may simply be finished.

**Forks.** A fork whose original is also listed sits on an indented `↳ fork:` line under it.
A fork of a fork goes under the topmost listed project. When the original is archived and a fork
is not, the fork with the most stars takes the row and the original goes under it. A fork whose
original is not in that section keeps its own row and says whose fork it is. A fork that
has become its own project can say so with `separate_project: true` in its
[`steam-frame.yml`](spec/steam-frame-yml.md) and gets its own row everywhere.

<!-- catalog:start -->
Each project has one row, in the section of the first thing it provides. *Also in* names the other sections it fits, and each section ends with the projects listed elsewhere that also fit it.

[Camera access](#camera-access-3) (3) · [Hands](#hands-5) (5) · [Eyes](#eyes-12) (12) · [Face](#face-6) (6) · [Passthrough](#passthrough-9) (9) · [Streaming](#streaming-14) (14) · [Input](#input-24) (24) · [Voice](#voice-11) (11) · [Desktop and windows](#desktop-and-windows-7) (7) · [Overlays and HUDs](#overlays-and-huds-17) (17) · [Media](#media-15) (15) · [Tooling](#tooling-35) (35) · [Compatibility fixes](#compatibility-fixes-13) (13) · [Games and ports](#games-and-ports-34) (34) · [Hardware](#hardware-4) (4) · [Not sorted yet](#not-sorted-yet-84) (84)

### Camera access (3)

| Project | What it does | Also in | Runs on | Touches | Licence | Stars | Activity | Manifest |
|---|---|---|---|---|---|---|---|---|
| [Curtis-VL/FrameEyeCameraFeed](https://github.com/Curtis-VL/FrameEyeCameraFeed) | Eye-camera feeds for EyeTrackVR | [eyes](#eyes-12) | headset | root, system-files, autostart, listens, cameras | MIT | 19 | quiet · 2026-10-02 |  |
| [danthedaniel/roommate-radar](https://github.com/danthedaniel/roommate-radar) | Highlights people nearby using the tracking cameras and object detection | [passthrough](#passthrough-9) |  |  | AGPL-3.0 | 2 | active · 2026-11-07 |  |

Also here: [Frametop/frametop](#desktop-and-windows-7)

### Hands (5)

| Project | What it does | Also in | Runs on | Touches | Licence | Stars | Activity | Manifest |
|---|---|---|---|---|---|---|---|---|
| [Minty245/UmeFrame](https://github.com/Minty245/UmeFrame) | Camera hand tracking as SteamVR hands, on the headset and in PC games over Steam Link; default model is CC BY-NC |  |  | autostart, injects, cameras | MIT | 148 | active · 2026-12-26 |  |
| [AlistairBishop06/frametop-hands-only](https://github.com/AlistairBishop06/frametop-hands-only) (fork of [Frametop/frametop](https://github.com/Frametop/frametop)) | Frametop fork for full hand presence and hand interaction |  |  | autostart, injects, internet, cameras | MIT | 108 | active · 2026-12-29 |  |
| [spyjacob/steam-frame-hand-tracking](https://github.com/spyjacob/steam-frame-hand-tracking) | Optical hand tracking for PC streaming |  |  | autostart, injects, cameras | MIT | 20 | active · 2026-11-12 |  |
| [sframelab/frame-hands](https://github.com/sframelab/frame-hands) | Experimental hand tracking with SteamVR input | [input](#input-24) | headset |  | MIT | 3 | quiet · 2026-10-15 |  |

Also here: [Frametop/frametop](#desktop-and-windows-7)

### Eyes (12)

| Project | What it does | Also in | Runs on | Touches | Licence | Stars | Activity | Manifest |
|---|---|---|---|---|---|---|---|---|
| [sasaken1102r/frameeyeosc](https://github.com/sasaken1102r/frameeyeosc) (fork of [konsti219/frameeyeosc](https://github.com/konsti219/frameeyeosc)) | frameeyeosc fork: gaze, eyelids, pupils over OSC, LiveLink and a VRCFT module | [face](#face-6) |  | autostart, internet, cameras | MIT | 176 | active · 2026-12-27 |  |
| &emsp;↳ original: [konsti219/frameeyeosc](https://github.com/konsti219/frameeyeosc) | Eye-tracking data over OSC |  |  |  | MIT | 76 | archived · 2026-11-13 |  |
| [Project-Babble/Babble-Frame-Runtime](https://github.com/Project-Babble/Babble-Frame-Runtime) | Eye and mouth expressions on the headset, into VRCFaceTracking | [face](#face-6) | headset | autostart, injects, cameras | GPL-3.0 | 109 | active · 2026-12-28 |  |
| &emsp;↳ fork: [finaea/Babble-Frame-Runtime](https://github.com/finaea/Babble-Frame-Runtime) | Babble Frame Runtime fork: adds squint, gaze smoothing and blink hold | [face](#face-6) | headset | autostart, injects, internet, cameras | GPL-3.0 | 9 | active · 2026-12-07 |  |
| &emsp;↳ fork: [Vamprigamer005/Babble-Frame-Runtime](https://github.com/Vamprigamer005/Babble-Frame-Runtime) | Babble Frame Runtime fork: the HTC Vive Facial Tracker as the mouth camera | [face](#face-6) | headset |  | GPL-3.0 | 2 | active · 2026-11-04 |  |
| [Shark1nat0r/frame-eyecal](https://github.com/Shark1nat0r/frame-eyecal) | Eye-tracking calibration by hand, and an accuracy test | [tooling](#tooling-35) | headset | autostart, injects, patches, cameras | MIT | 43 | active · 2026-12-30 |  |
| [hakumaguro/vrcft-steam-frame](https://github.com/hakumaguro/vrcft-steam-frame) | VRCFaceTracking module with a tuning tool | [face](#face-6) |  |  | MIT | 17 | active · 2026-12-03 |  |
| [huntergcook/SquintThru](https://github.com/huntergcook/SquintThru) | Squint to toggle passthrough | [passthrough](#passthrough-9) |  |  | none found | 10 | quiet · 2026-10-30 |  |
| [miyu0-bit/frameeye-helper](https://github.com/miyu0-bit/frameeye-helper) | Installer for frameeyeosc | [tooling](#tooling-35) |  |  | MIT | 6 | quiet · 2026-09-30 |  |

Also here: [Frametop/frametop](#desktop-and-windows-7), [Curtis-VL/FrameEyeCameraFeed](#camera-access-3), [davidciglesias/before-your-frames](#games-and-ports-34)

### Face (6)

| Project | What it does | Also in | Runs on | Touches | Licence | Stars | Activity | Manifest |
|---|---|---|---|---|---|---|---|---|
| [SteffanDonal/SRanipatch](https://github.com/SteffanDonal/SRanipatch) | VIVE Facial Tracker on the headset, into VRCFaceTracking, without the SRanipal SDK |  | both |  | none found | 8 | active · 2026-11-17 | yes |

Also here: [sasaken1102r/frameeyeosc](#eyes-12), [Project-Babble/Babble-Frame-Runtime](#eyes-12), [hakumaguro/vrcft-steam-frame](#eyes-12), [finaea/Babble-Frame-Runtime](#eyes-12), [Vamprigamer005/Babble-Frame-Runtime](#eyes-12)

### Passthrough (9)

| Project | What it does | Also in | Runs on | Touches | Licence | Stars | Activity | Manifest |
|---|---|---|---|---|---|---|---|---|
| [VioletTides/KnockThru](https://github.com/VioletTides/KnockThru) | Double-knock to toggle passthrough |  |  | autostart, patches, listens, internet | MIT | 44 | active · 2026-12-23 |  |
| [bod09/frame-autopass](https://github.com/bod09/frame-autopass) | Switches between colour and IR passthrough automatically |  |  | autostart | MIT | 33 | quiet · 2026-10-06 |  |
| [KominoVR/frame-passthrough-shortcuts](https://github.com/KominoVR/frame-passthrough-shortcuts) | Controller shortcuts for passthrough, including the colour camera module | [input](#input-24) |  | autostart, patches | MIT | 32 | active · 2026-11-04 |  |
| [thunderheronight/splat-workshop](https://github.com/thunderheronight/splat-workshop) | Turns colour-camera recordings into Gaussian splats | [tooling](#tooling-35) |  |  | GPL-3.0 | 14 | quiet · 2026-10-28 |  |
| [spyjacob/steam-frame-chroma-key](https://github.com/spyjacob/steam-frame-chroma-key) | Chroma-key mixed reality for PC streaming | [streaming](#streaming-14) |  |  | MIT | 11 | quiet · 2026-10-11 |  |
| [wazooda/cockpit-portal](https://github.com/wazooda/cockpit-portal) | Passthrough window inside PC-streamed flight and racing sims | [streaming](#streaming-14) | both |  | MIT | 4 | active · 2026-11-05 |  |

Also here: [huntergcook/SquintThru](#eyes-12), [AstronautCheetah/frame-tweaks](#tooling-35), [danthedaniel/roommate-radar](#camera-access-3)

### Streaming (14)

| Project | What it does | Also in | Runs on | Touches | Licence | Stars | Activity | Manifest |
|---|---|---|---|---|---|---|---|---|
| [WiVRn/WiVRn](https://github.com/WiVRn/WiVRn) | OpenXR streaming from a Linux PC |  | both |  | GPL-3.0 | 1971 | active · 2026-12-20 |  |
| [demonixis/oxrsys](https://github.com/demonixis/oxrsys) | OpenXR runtime for macOS; its Steam Frame client is an open draft PR (#30) |  | pc |  | MPL-2.0 | 149 | active · 2026-12-15 |  |
| [elliotttate/SteamFrame-Advanced-Options](https://github.com/elliotttate/SteamFrame-Advanced-Options) | Windows app: streaming bitrate and foveation controls, encoder diagnostics, driver bitrate patch | [tooling](#tooling-35) | pc |  | MIT | 90 | quiet · 2026-10-16 |  |
| &emsp;↳ fork: [Lropss/SteamFrame-Advanced-Options](https://github.com/Lropss/SteamFrame-Advanced-Options) | SteamFrame Advanced Options fork: Auto Tune on SteamVR 2.18.4 | [tooling](#tooling-35) | pc |  | MIT | 5 | active · 2026-11-02 |  |
| [simplysanatori/moonlight-xr-steam-frame](https://github.com/simplysanatori/moonlight-xr-steam-frame) (fork of [moonlight-stream/moonlight-qt](https://github.com/moonlight-stream/moonlight-qt)) | Native Moonlight game-streaming client |  | headset | patches, internet | GPL-3.0 | 55 | active · 2026-12-09 |  |
| [bangfireball/Phonecast_VR](https://github.com/bangfireball/Phonecast_VR) | Mirrors a phone into VR: notifications, video with phone audio, controller input | [media](#media-15) |  | listens | MIT | 53 | quiet · 2026-10-08 |  |
| [xhuytox/scrcpy4Frame](https://github.com/xhuytox/scrcpy4Frame) | Android phone mirroring in VR |  |  | home only | MIT | 30 | active · 2026-11-08 |  |
| [arealjim/frame-stream](https://github.com/arealjim/frame-stream) | Streams macOS OpenXR apps to the Frame |  | both |  | MIT | 15 | active · 2026-12-24 |  |
| [simplysanatori/moonlight-xr-lepton](https://github.com/simplysanatori/moonlight-xr-lepton) (fork of [Gilleece/moonlight-android-xr](https://github.com/Gilleece/moonlight-android-xr)) | Moonlight XR via Lepton |  |  |  | GPL-3.0 | 11 | archived · 2026-12-09 |  |
| [nickgkg/FrameCast](https://github.com/nickgkg/FrameCast) | Casts the headset view to a Chromecast, with sound | [media](#media-15) | headset | autostart | MIT | 3 | active · 2026-11-09 |  |

Also here: [spyjacob/steam-frame-chroma-key](#passthrough-9), [AstronautCheetah/frame-tweaks](#tooling-35), [marcus-universe/frame-audio-mixer](#voice-11), [wazooda/cockpit-portal](#passthrough-9)

### Input (24)

| Project | What it does | Also in | Runs on | Touches | Licence | Stars | Activity | Manifest |
|---|---|---|---|---|---|---|---|---|
| [CreoleVR/QuestLHSync](https://github.com/CreoleVR/QuestLHSync) | Aligns Lighthouse trackers and controllers to the Frame's tracking |  |  | autostart, injects, listens, cameras | MIT | 331 | archived · 2026-12-23 |  |
| [TaiKeid/steam-frame-full-keyboard](https://github.com/TaiKeid/steam-frame-full-keyboard) | Full-size replacement for the built-in VR keyboard, with on-device dictation | [voice](#voice-11) | headset | internet, mic | other (see repo) | 159 | active · 2026-12-31 |  |
| [kallupx/controller-utils](https://github.com/kallupx/controller-utils) | Tracks the Steam Controller on the headset: laser-pointer navigation and touchpad typing in VR |  |  | root, system-files, autostart, injects, internet, cameras | other (see repo) | 59 | active · 2026-12-26 |  |
| [Rulez777/FramePicoTracker](https://github.com/Rulez777/FramePicoTracker) | Research on using PICO body trackers with the Frame |  |  | root, system-files, autostart, injects, cameras | MIT | 32 | active · 2026-12-18 |  |
| [RxVreality/UTMTFTM](https://github.com/RxVreality/UTMTFTM) | Controller hand offsets, button bindings, combos and macros per game, set from the SteamVR dashboard |  | both | autostart, injects, internet | MIT | 18 | active · 2026-12-27 |  |
| [sasaken1102r/frame-aux-shortcuts](https://github.com/sasaken1102r/frame-aux-shortcuts) | Shortcuts on the auxiliary buttons |  | headset | autostart, internet | MIT | 16 | active · 2026-12-18 |  |
| [wassan0330/frame-finger-correction](https://github.com/wassan0330/frame-finger-correction) | Per-finger dead zones for controller finger curl (Japanese README, English UI) |  | headset | autostart, injects | MIT | 14 | active · 2026-11-09 |  |
| [Andalu30/frame-unboundedMouse-vibed](https://github.com/Andalu30/frame-unboundedMouse-vibed) | A mouse drives the laser pointer |  |  |  | MIT | 7 | active · 2026-11-21 |  |
| [sasaken1102r/frame-jp-keyboard](https://github.com/sasaken1102r/frame-jp-keyboard) | Japanese flick keyboard |  |  |  | MIT | 7 | active · 2026-12-30 |  |
| [PhoenixSheppy/lhctl](https://github.com/PhoenixSheppy/lhctl) | Control your SteamVR Base Stations 2.0 directly from your Steam Frame over Bluetooth | [overlay](#overlays-and-huds-17) | headset |  | MIT | 1 | active · 2026-12-09 | yes |
| [uxandy/frame-input](https://github.com/uxandy/frame-input) | Shares keyboard and mouse with a Windows PC |  |  |  | MIT | 1 | quiet · 2026-10-26 |  |
| [MichaelScottsman/nso-frame-bridge](https://github.com/MichaelScottsman/nso-frame-bridge) | Nintendo Switch Online GameCube controller over Bluetooth |  |  |  | Apache-2.0 | 0 | quiet · 2026-10-17 |  |

Also here: [Frametop/frametop](#desktop-and-windows-7), [baketnk/frame-yap](#voice-11), [KominoVR/frame-passthrough-shortcuts](#passthrough-9), [khvn26/steam-frame-dictation](#voice-11), [Brobert-in-aus/cuff](#overlays-and-huds-17), [techieyann/frame-voice](#voice-11), [ZoliSoft/FrameWork](#desktop-and-windows-7), [juanramosjr1/frame-voice](#voice-11), [AstronautCheetah/frame-tweaks](#tooling-35), [groffta/whisper-frame](#voice-11), [Oliver-S3/frameassist](#voice-11), [sframelab/frame-hands](#hands-5)

### Voice (11)

| Project | What it does | Also in | Runs on | Touches | Licence | Stars | Activity | Manifest |
|---|---|---|---|---|---|---|---|---|
| [baketnk/frame-yap](https://github.com/baketnk/frame-yap) | Voice typing on the headset | [input](#input-24) | headset | mic | MIT | 35 | active · 2026-11-03 |  |
| [khvn26/steam-frame-dictation](https://github.com/khvn26/steam-frame-dictation) | Offline dictation | [input](#input-24) |  | autostart, mic | MIT | 28 | quiet · 2026-10-28 |  |
| [techieyann/frame-voice](https://github.com/techieyann/frame-voice) | Controller-triggered voice input | [input](#input-24) | headset | root, system-files, autostart, mic | MIT | 16 | quiet · 2026-10-07 |  |
| [juanramosjr1/frame-voice](https://github.com/juanramosjr1/frame-voice) | Voice input with copy and paste | [input](#input-24) |  |  | MIT | 8 | quiet · 2026-10-08 |  |
| [marcus-universe/frame-audio-mixer](https://github.com/marcus-universe/frame-audio-mixer) | Mixes the microphone for PC streaming and standalone apps | [streaming](#streaming-14) |  |  | MIT | 6 | active · 2026-12-27 |  |
| [groffta/whisper-frame](https://github.com/groffta/whisper-frame) | Push-to-talk Whisper dictation | [input](#input-24) |  |  | MIT | 5 | quiet · 2026-10-07 |  |
| [Oliver-S3/frameassist](https://github.com/Oliver-S3/frameassist) | Voice typing on the headset, or into a streamed Windows PC through a paired helper | [input](#input-24) | both |  | MIT | 3 | active · 2026-11-12 |  |

Also here: [TaiKeid/steam-frame-full-keyboard](#input-24), [sasaken1102r/frame-mic-tuner](#overlays-and-huds-17), [Brobert-in-aus/cuff](#overlays-and-huds-17), [AstronautCheetah/frame-tweaks](#tooling-35)

### Desktop and windows (7)

| Project | What it does | Also in | Runs on | Touches | Licence | Stars | Activity | Manifest |
|---|---|---|---|---|---|---|---|---|
| [wayvr-org/wayvr](https://github.com/wayvr-org/wayvr) | Wayland and X11 windows in VR | [overlay](#overlays-and-huds-17) | headset | home only | GPL-3.0 | 1582 | active · 2026-12-30 |  |
| [Frametop/frametop](https://github.com/Frametop/frametop) | Multi-screen KDE Plasma desktop, 3D mouse and gaze input; ships ft-camd (tracking-camera frames into a shared-memory ri… | [input](#input-24), [eyes](#eyes-12), [hands](#hands-5), [camera](#camera-access-3) | headset | root, system-files, autostart, injects, internet, cameras | MIT | 487 | active · 2026-12-30 |  |
| &emsp;↳ fork: [tovakai/frametop](https://github.com/tovakai/frametop) | Frametop fork with a plugin framework |  |  |  | MIT | 7 | active · 2026-11-01 |  |
| [konsti219/frame-shell](https://github.com/konsti219/frame-shell) | Standalone shell that replaces SteamVR, on a Frame build of Monado, built from WayVR and WiVRn |  | headset | root, system-files, autostart, patches, cameras | GPL-3.0 | 76 | active · 2026-12-20 |  |
| [ZoliSoft/FrameWork](https://github.com/ZoliSoft/FrameWork) | Dashboard panel, wrist controls, PC monitors in VR, keyboard and themes; optional root cooling controller and PC app | [overlay](#overlays-and-huds-17), [input](#input-24) | both | autostart, injects | GPL-3.0 | 15 | active · 2026-12-26 |  |
| [SteamFramelyHomebrew/framely](https://github.com/SteamFramelyHomebrew/framely) | Spatial launcher |  |  |  | AGPL-3.0 | 5 | active · 2026-12-28 |  |

Also here: [AstronautCheetah/frame-tweaks](#tooling-35)

### Overlays and HUDs (17)

| Project | What it does | Also in | Runs on | Touches | Licence | Stars | Activity | Manifest |
|---|---|---|---|---|---|---|---|---|
| [sasaken1102r/frame-mic-tuner](https://github.com/sasaken1102r/frame-mic-tuner) | Microphone echo and noise settings panel | [voice](#voice-11) |  | internet, mic | MIT | 71 | active · 2026-12-01 |  |
| [sasaken1102r/frame-perf-overlay](https://github.com/sasaken1102r/frame-perf-overlay) | Frame rate, CPU and GPU load, temperatures, power and link overlay |  | headset | autostart, internet | MIT | 68 | active · 2026-12-13 |  |
| [MichaelScottsman/LiquidAss-Frame](https://github.com/MichaelScottsman/LiquidAss-Frame) | Liquid-glass theme for the headset's VR interface, with a music player | [media](#media-15) |  | injects | none found | 42 | quiet · 2026-10-10 |  |
| [Toastconcern/FrameStudio](https://github.com/Toastconcern/FrameStudio) | Custom environments |  |  | autostart, injects, patches, internet | AGPL-3.0 | 39 | active · 2026-12-17 |  |
| [royal32/Frame-HEV-Power-Level-SFX](https://github.com/royal32/Frame-HEV-Power-Level-SFX) | Double-tap the power button to hear the battery level in the Half-Life HEV suit voice |  | headset | autostart | GPL-3.0 | 28 | quiet · 2026-10-06 |  |
| [goodpuppies/petplay](https://github.com/goodpuppies/petplay) | Modular overlay and augmented-reality system |  |  |  | MIT | 25 | active · 2026-12-30 |  |
| [beko-kerbecotton/framecolor](https://github.com/beko-kerbecotton/framecolor) | Display colour adjustment |  |  | autostart, injects, patches | MIT | 23 | quiet · 2026-09-29 |  |
| [Brobert-in-aus/cuff](https://github.com/Brobert-in-aus/cuff) | Wrist panel: time, batteries, charging alert, quick actions, plugin tabs; optional Windows companion | [voice](#voice-11), [input](#input-24) | both | autostart, mic | MIT | 20 | active · 2026-11-05 |  |
| [guix8/framedock](https://github.com/guix8/framedock) | Wrist dock: performance HUD, colour correction, browser panel, device controls, gaze-following sharpening |  | headset | autostart, internet | MIT | 19 | active · 2026-11-26 |  |
| [alexandresanchograca/steam-frame-comfort](https://github.com/alexandresanchograca/steam-frame-comfort) | Comfort vignette for locomotion, in local and streamed games |  |  |  | MIT | 5 | active · 2026-11-21 |  |
| [sirrenderstudios/Lainframe](https://github.com/sirrenderstudios/Lainframe) | A character companion in the Steam menu |  |  |  | other (see repo) | 1 | quiet · 2026-10-31 |  |
| [arealjim/heatlayer](https://github.com/arealjim/heatlayer) | Thermal vision on the Steam Frame: an InfiRay P2 Pro heat picture over passthrough, lined up with the room, with a Stea… | [hardware](#hardware-4) | headset | autostart | MIT | 0 | active · 2026-12-23 | yes |

Also here: [wayvr-org/wayvr](#desktop-and-windows-7), [ZoliSoft/FrameWork](#desktop-and-windows-7), [AstronautCheetah/frame-tweaks](#tooling-35), [PhoenixSheppy/lhctl](#input-24), [dhies23/steam-frame-fan-panel](#tooling-35)

### Media (15)

| Project | What it does | Also in | Runs on | Touches | Licence | Stars | Activity | Manifest |
|---|---|---|---|---|---|---|---|---|
| [remotesojourner/frameplayerx](https://github.com/remotesojourner/frameplayerx) | Native video player: local files and media servers, hardware decode |  | headset | listens, internet | Apache-2.0 | 234 | active · 2026-12-31 |  |
| [seaweeduk/VideoFrameVR](https://github.com/seaweeduk/VideoFrameVR) | Native video player with hardware decode and eye-tracked foveated rendering |  | both | listens, internet | GPL-3.0 | 82 | active · 2026-12-30 |  |
| [FauxxYT/StreamXR](https://github.com/FauxxYT/StreamXR) | Browser extension: YouTube in SteamVR from a Windows PC |  | pc |  | other (see repo) | 41 | active · 2026-12-01 |  |
| [breferrari/frame-webapps](https://github.com/breferrari/frame-webapps) | Websites as Steam library apps, in Chromium with DRM and controller support |  | headset | autostart, internet | MIT | 38 | active · 2026-11-26 |  |
| [guix8/framedepth](https://github.com/guix8/framedepth) | Live 2D-to-3D for video and pictures in Chrome, on the headset |  | headset | autostart, listens | GPL-3.0 | 24 | active · 2026-11-14 |  |
| [phit/video2webxr](https://github.com/phit/video2webxr) | 360° and VR180 web video through WebXR (Chromium extension) |  |  | home only | ISC | 24 | active · 2026-11-16 |  |
| [Cuteminded/JellyXR](https://github.com/Cuteminded/JellyXR) | Jellyfin movies and shows in VR |  | both | home only | Apache-2.0 | 16 | active · 2026-12-31 |  |
| [yellkell/frameplayer](https://github.com/yellkell/frameplayer) | The video player FramePlayerX forked from |  | headset | patches, internet | Apache-2.0 | 16 | active · 2026-12-22 |  |
| [Pixelplanet/Pixel-VR-Player](https://github.com/Pixelplanet/Pixel-VR-Player) | Native video player: flat, 180 and 360 degree, mono and stereo |  |  |  | MIT | 15 | active · 2026-12-31 |  |
| [NoricForge/frame-sbs-toggle](https://github.com/NoricForge/frame-sbs-toggle) | Side-by-side 3D toggle (mirror of a deleted repo, unmaintained) |  |  |  | none found | 3 | quiet · 2026-10-21 |  |
| [isaac-ranger/sleepframe](https://github.com/isaac-ranger/sleepframe) | Sleep sounds |  |  |  | MIT | 1 | quiet · 2026-10-05 |  |
| [its-ven/FrameDepth](https://github.com/its-ven/FrameDepth) | Media in SteamVR with 3D depth |  |  |  | none found | 1 | quiet · 2026-10-11 |  |

Also here: [bangfireball/Phonecast_VR](#streaming-14), [MichaelScottsman/LiquidAss-Frame](#overlays-and-huds-17), [nickgkg/FrameCast](#streaming-14)

### Tooling (35)

| Project | What it does | Also in | Runs on | Touches | Licence | Stars | Activity | Manifest |
|---|---|---|---|---|---|---|---|---|
| [saphid/frame-control](https://github.com/saphid/frame-control) | Cross-platform headset manager over SSH: view, install, files |  | pc |  | MIT | 227 | active · 2026-12-31 |  |
| [nailuj05/framemate](https://github.com/nailuj05/framemate) | Phone companion app |  |  | autostart, injects, listens | GPL-3.0 | 200 | active · 2026-12-30 |  |
| [saphid/chromium-webxr-steam-frame](https://github.com/saphid/chromium-webxr-steam-frame) | Chromium build with immersive WebXR | [compat-fix](#compatibility-fixes-13) |  | internet | BSD-3-Clause | 44 | active · 2026-12-27 |  |
| [Cogential/frametanium](https://github.com/Cogential/frametanium) | App installer and updater that discovers Frame projects |  |  | autostart, listens, internet | none found | 42 | quiet · 2026-10-22 |  |
| [travelerdev/frameloader](https://github.com/travelerdev/frameloader) | Sideloads APKs and Linux apps |  | pc |  | MIT | 30 | active · 2026-12-17 |  |
| [lhns/steam-frame-nix](https://github.com/lhns/steam-frame-nix) | Nix Home Manager modules for the headset |  | headset | root, readonly-off, system-files, autostart, internet | Apache-2.0 | 27 | quiet · 2026-10-17 |  |
| [konsti219/frame-monado](https://github.com/konsti219/frame-monado) | Monado, the open-source OpenXR runtime, running on the headset in place of SteamVR | [compat-fix](#compatibility-fixes-13) | headset | root, system-files, injects, cameras | BSL-1.0 | 25 | active · 2026-12-20 |  |
| [vesper8/Quest2Frame](https://github.com/vesper8/Quest2Frame) | Moves Quest games you own onto the Steam Frame (a fork; the original repository was taken down) |  | pc |  | GPL-3.0 | 21 | quiet · 2026-09-27 |  |
| [frame-commons/catalog](https://github.com/frame-commons/catalog) | Catalog of Steam Frame community software, the steam-frame.yml manifest spec, and a compatibility table |  | pc |  | MIT | 20 | active · 2026-12-31 | yes |
| [frame-commons/charge-watch](https://github.com/frame-commons/charge-watch) | Warns out loud when the headset is plugged in but not charging, and says why (stuck QPH2 charger, no input, weak charge… |  | headset |  | MIT | 15 | active · 2026-12-31 | yes |
| [chaosfox26/framey](https://github.com/chaosfox26/framey) | Plugin loader |  | headset | autostart, injects | GPL-2.0 | 14 | active · 2026-12-31 |  |
| [chaosfox26/framey-app](https://github.com/chaosfox26/framey-app) | Installer for Framey |  |  |  | GPL-2.0 | 9 | quiet · 2026-10-26 |  |
| [AstronautCheetah/frame-tweaks](https://github.com/AstronautCheetah/frame-tweaks) | Tweak installer | [input](#input-24), [voice](#voice-11), [desktop](#desktop-and-windows-7), [overlay](#overlays-and-huds-17), [compat-fix](#compatibility-fixes-13), [streaming](#streaming-14), [passthrough](#passthrough-9) | headset |  | MIT | 6 | active · 2026-12-31 | yes |
| [curiousjtuber/curiousj-framekit](https://github.com/curiousjtuber/curiousj-framekit) | Setup scripts: Tailscale, distrobox from Desktop Mode, mouse cursor |  | headset | autostart | other (see repo) | 6 | active · 2026-12-14 |  |
| [joshmanpro79-create/SteamFrame-Tools](https://github.com/joshmanpro79-create/SteamFrame-Tools) | A collection of small tools for the Steam Frame |  |  |  | MIT | 6 | active · 2026-11-10 |  |
| [chaosfox26/frame-fan](https://github.com/chaosfox26/frame-fan) | Fan control |  |  |  | GPL-2.0 | 4 | quiet · 2026-10-26 |  |
| [DevctioN/FrameConnect](https://github.com/DevctioN/FrameConnect) | Monitoring and file transfer |  |  |  | MIT | 2 | quiet · 2026-10-25 |  |
| [HynoR/frameclash](https://github.com/HynoR/frameclash) | Clash Meta proxy and panel |  |  |  | other (see repo) | 2 | active · 2026-11-09 |  |
| [Inazumanotenshi/Framey-Plugins](https://github.com/Inazumanotenshi/Framey-Plugins) | Plugins for the Framey loader |  |  |  | none found | 2 | active · 2026-11-13 |  |
| [SteffanDonal/steam-frame-stuff](https://github.com/SteffanDonal/steam-frame-stuff) | Assorted scripts and notes |  |  |  | none found | 1 | quiet · 2026-10-16 |  |
| [superpaiku/plusmenu-settings](https://github.com/superpaiku/plusmenu-settings) | Show or hide apps in the dashboard's + menu |  |  |  | MIT | 1 | quiet · 2026-10-26 |  |
| [dhies23/steam-frame-fan-panel](https://github.com/dhies23/steam-frame-fan-panel) | Fan panel in the quick settings: temperature, RPM, manual or automatic | [overlay](#overlays-and-huds-17) |  |  | GPL-3.0 | 0 | quiet · 2026-10-10 |  |
| [frame-commons/frame-starter](https://github.com/frame-commons/frame-starter) | Template for programs that run on the Steam Frame: ARM64 build container, C + Python examples, systemd user unit, insta… |  | headset |  | MIT | 0 | active · 2026-12-14 | yes |
| [frame-commons/xr-tweak](https://github.com/frame-commons/xr-tweak) | OpenXR layer: per-app render resolution, sharpening and foveation level |  | headset |  | other (see repo) | 0 | active · 2026-11-18 | yes |
| [JonahSimon/steam-frame-harness](https://github.com/JonahSimon/steam-frame-harness) | Drives the headset with nobody wearing it, for testing |  |  |  | MIT | 0 | active · 2026-12-28 |  |
| [nihas101/steamos-scripts](https://github.com/nihas101/steamos-scripts) | Install scripts for tools on SteamOS |  |  |  | MIT | 0 | archived · 2025-12-06 |  |

Also here: [spoopyghosty0/frameport](#compatibility-fixes-13), [elliotttate/SteamFrame-Advanced-Options](#streaming-14), [Shark1nat0r/frame-eyecal](#eyes-12), [bigbossafman/VR-Mod-Vibecoding-Wizard](#games-and-ports-34), [tpmullan/steam-frame-android](#compatibility-fixes-13), [thunderheronight/splat-workshop](#passthrough-9), [miyu0-bit/frameeye-helper](#eyes-12), [Lropss/SteamFrame-Advanced-Options](#streaming-14), [Crypto90/FrameLoad](#compatibility-fixes-13)

### Compatibility fixes (13)

| Project | What it does | Also in | Runs on | Touches | Licence | Stars | Activity | Manifest |
|---|---|---|---|---|---|---|---|---|
| [spoopyghosty0/frameport](https://github.com/spoopyghosty0/frameport) | Installs and patches games to run on the headset | [tooling](#tooling-35) |  | autostart, injects, patches, listens, internet | GPL-3.0 | 337 | active · 2026-12-13 |  |
| [EncidXVII/FoveaXR](https://github.com/EncidXVII/FoveaXR) | Foveated rendering for SteamVR and OpenXR games on a PC, using the Frame's eye tracking |  | pc |  | GPL-3.0 | 49 | active · 2026-12-17 |  |
| [tpmullan/steam-frame-android](https://github.com/tpmullan/steam-frame-android) | Android apps with Google Play through rootless Waydroid | [tooling](#tooling-35) | headset | injects, patches, internet | GPL-3.0 | 16 | active · 2026-11-18 |  |
| [Rangermike96/steam-frame-audio-fix](https://github.com/Rangermike96/steam-frame-audio-fix) | USB and Bluetooth audio fix |  |  |  | MIT | 9 | archived · 2026-12-05 |  |
| [daniel-lynch/ovrplugin-openxr-shim](https://github.com/daniel-lynch/ovrplugin-openxr-shim) | OVRPlugin ABI on top of OpenXR |  |  |  | MIT | 6 | quiet · 2026-09-23 |  |
| [jareqpl/steam-frame-fixes](https://github.com/jareqpl/steam-frame-fixes) | Proton and Turnip fixes for games |  |  |  | MIT | 6 | quiet · 2026-10-07 |  |
| [Molier/openxr-dispatcher-open](https://github.com/Molier/openxr-dispatcher-open) | Open dispatcher for converted Quest APKs |  |  |  | other (see repo) | 6 | quiet · 2026-10-06 |  |
| [Puffy288/steamvr-home-frame](https://github.com/Puffy288/steamvr-home-frame) | Experimental SteamVR Home installer |  |  |  | other (see repo) | 4 | quiet · 2026-10-25 |  |
| [AnotherMike-exe/SteamFrameDongleFix](https://github.com/AnotherMike-exe/SteamFrameDongleFix) | Fixes stutter with the rtw89 wireless dongle |  | pc |  | MIT | 1 | active · 2026-11-03 |  |
| [Crypto90/FrameLoad](https://github.com/Crypto90/FrameLoad) | Installs and ports Android VR games to the Frame | [tooling](#tooling-35) |  |  | GPL-3.0 | 1 | active · 2026-12-28 |  |

Also here: [saphid/chromium-webxr-steam-frame](#tooling-35), [konsti219/frame-monado](#tooling-35), [AstronautCheetah/frame-tweaks](#tooling-35)

### Games and ports (34)

| Project | What it does | Also in | Runs on | Touches | Licence | Stars | Activity | Manifest |
|---|---|---|---|---|---|---|---|---|
| [SpeedBreakerProject/speedbreaker](https://github.com/SpeedBreakerProject/speedbreaker) | Unofficial static recompilation of the Xbox 360 version of Need for Speed: Most Wanted (2005): a native port for Steam… |  |  | internet | GPL-3.0 | 794 | active · 2026-12-31 |  |
| [SpeedBreakerProject/speedbreaker-carbon](https://github.com/SpeedBreakerProject/speedbreaker-carbon) | Unofficial static recompilation of the Xbox 360 version of Need for Speed: Carbon (2006): a native port for Steam Deck,… |  |  | home only | GPL-3.0 | 93 | active · 2026-12-29 |  |
| [neitey/OpenXWA-Quest](https://github.com/neitey/OpenXWA-Quest) | X-Wing Alliance VR (OpenXWA), with a Steam Frame port |  |  | listens, mic | GPL-3.0 | 42 | active · 2026-11-02 |  |
| [bigbossafman/VR-Mod-Vibecoding-Wizard](https://github.com/bigbossafman/VR-Mod-Vibecoding-Wizard) | Claude skill that turns a flat PC game into a VR mod | [tooling](#tooling-35) |  |  | MIT | 40 | quiet · 2026-09-06 |  |
| [SPD13/CitraVR-steam-frame](https://github.com/SPD13/CitraVR-steam-frame) (fork of [amwatson/CitraVR](https://github.com/amwatson/CitraVR)) | CitraVR, the 3DS emulator with VR modes, ported to the Steam Frame |  |  | home only | GPL-3.0 | 31 | quiet · 2026-10-13 |  |
| [thejerf/baijiSteamVR](https://github.com/thejerf/baijiSteamVR) (fork of [iChris4/dolphinXR](https://github.com/iChris4/dolphinXR)) | Frame-only fork of DolphinXR (GameCube and Wii) with 3D and Frame controller support |  | headset | home only | other (see repo) | 31 | quiet · 2026-10-19 |  |
| [Cesarus85/mjolnir-vr](https://github.com/Cesarus85/mjolnir-vr) | Ringfall: Mjolnir VR – an unofficial VR mod for Halo: Combat Evolved on Meta Quest 3/3S and Steam Frame. Bring your own… |  |  | internet, mic | AGPL-3.0 | 28 | active · 2026-12-28 |  |
| [simplysanatori/AzaharVR](https://github.com/simplysanatori/AzaharVR) | Azahar 3DS emulator with CitraVR's VR modes, native ARM64 on the headset |  | headset | patches, internet | GPL-3.0 | 26 | active · 2026-12-31 |  |
| [dividebysandwich/stealth-mission-89](https://github.com/dividebysandwich/stealth-mission-89) | A spiritual successor to old DOS stealth fighter simulations, with dynamic realtime campaign, multiplayer and VR support |  |  |  | GPL-3.0 | 20 | active · 2026-12-30 |  |
| [davidciglesias/before-your-frames](https://github.com/davidciglesias/before-your-frames) | Before Your Eyes VR mod using the Frame's eye tracking | [eyes](#eyes-12) |  |  | MIT | 15 | active · 2026-11-03 |  |
| [ClassicWasTaken/HaloSteamFrameMod](https://github.com/ClassicWasTaken/HaloSteamFrameMod) | Community Halo CE VR mod installer for Steam Frame. No retail game executable, ISO, maps, keys, or soundtrack included.… |  |  |  | other (see repo) | 10 | quiet · 2026-10-07 |  |
| [SULSTERMINATOR/BotW-BetterVR](https://github.com/SULSTERMINATOR/BotW-BetterVR) (fork of [Crementif/BotW-BetterVR](https://github.com/Crementif/BotW-BetterVR)) | BotW VR mod for Cemu; this fork adds an unofficial Linux port (not tested on the Frame) |  |  |  | MIT | 10 | active · 2026-11-03 |  |
| [mitch030504/Wiicompiled_VR_Frame](https://github.com/mitch030504/Wiicompiled_VR_Frame) (fork of [iChris4/Wiicompiled_VR](https://github.com/iChris4/Wiicompiled_VR)) | Wiicompiled with OpenXR, built for the Steam Frame |  |  |  | GPL-3.0 | 9 | active · 2026-12-23 |  |
| [PodeCaradox/GalaxyFrame](https://github.com/PodeCaradox/GalaxyFrame) | GalaxyFrame: Mario in VR on Steam Frame, a native port built on the Petari decompilation. Bring your own game files. 10… |  |  |  | Unlicense | 9 | quiet · 2026-10-07 |  |
| [astromaddie/goldeneye-vr](https://github.com/astromaddie/goldeneye-vr) | GoldenEye 007 VR (MrSco/goldeneye-vr) retargeted to the Valve Steam Frame |  |  |  | MIT | 8 | quiet · 2026-10-11 |  |
| [astromaddie/lambda1-vr](https://github.com/astromaddie/lambda1-vr) | Native Half-Life, Blue Shift and Opposing Force in VR on Steam Frame. Based on Team Beef’s Lambda1VR. |  |  |  | GPL-3.0 | 8 | active · 2026-12-14 |  |
| [astromaddie/oot-vr](https://github.com/astromaddie/oot-vr) | Ocarina of Time VR port |  |  |  | none found | 8 | quiet · 2026-10-20 |  |
| [astromaddie/time-crisis-vr](https://github.com/astromaddie/time-crisis-vr) | Time Crisis VR port |  |  |  | MIT | 6 | quiet · 2026-10-11 |  |
| [astromaddie/gta3-vr](https://github.com/astromaddie/gta3-vr) | GTA III VR port |  |  |  | none found | 5 | quiet · 2026-10-11 |  |
| [astromaddie/banjo-vr](https://github.com/astromaddie/banjo-vr) | Banjo-Kazooie VR for the Steam Frame (BanjoRecomp + RT64 + OpenXR) |  |  |  | GPL-3.0 | 4 | active · 2026-12-02 |  |
| [astromaddie/dk64-vr](https://github.com/astromaddie/dk64-vr) | Donkey Kong 64 VR for the Steam Frame (DK64 Recompiled + RT64 + OpenXR) |  |  |  | GPL-3.0 | 4 | active · 2026-12-02 |  |
| [astromaddie/gen1recomp-frame](https://github.com/astromaddie/gen1recomp-frame) | Native ARM64 Linux OpenXR port kit for Gen1Recomp on Steam Frame; player-supplied game data and separately fetched voxe… |  |  |  | MIT | 4 | quiet · 2026-10-12 |  |
| [astromaddie/gtasa-vr](https://github.com/astromaddie/gtasa-vr) | GTA San Andreas VR port |  |  |  | other (see repo) | 4 | quiet · 2026-10-11 |  |
| [astromaddie/mariokart64-vr](https://github.com/astromaddie/mariokart64-vr) | Mario Kart 64 VR port |  |  |  | GPL-3.0 | 4 | quiet · 2026-10-11 |  |
| [astromaddie/vicecity-vr](https://github.com/astromaddie/vicecity-vr) | Experimental standalone Vice City VR for Steam Frame. Tracked weapons and driving, 3D cinema, first/third-person views… |  |  |  | other (see repo) | 4 | quiet · 2026-10-11 |  |
| [astromaddie/fzerox-vr](https://github.com/astromaddie/fzerox-vr) | Experimental standalone F-Zero X VR for Steam Frame, based on G-Diffuser. Bring your own game data. |  |  |  | other (see repo) | 2 | active · 2026-12-28 |  |
| [astromaddie/wipeout-vr](https://github.com/astromaddie/wipeout-vr) | WipEout Steam Frame standalone VR port (fork of phoboslab/wipeout-rewrite) |  |  |  | none found | 2 | quiet · 2026-10-11 |  |
| [astromaddie/fzerox-frame-source](https://github.com/astromaddie/fzerox-frame-source) | Source dependency of the F-Zero X port |  |  |  | CC0-1.0 | 1 | active · 2026-11-10 |  |
| [astromaddie/libultraship-fzerox-frame](https://github.com/astromaddie/libultraship-fzerox-frame) | Source dependency of the F-Zero X port |  |  |  | MIT | 1 | active · 2026-11-10 |  |
| [astromaddie/sm64-vr](https://github.com/astromaddie/sm64-vr) | Super Mario 64 (sm64coopdx) native standalone VR port for Valve Steam Frame |  |  |  | none found | 1 | quiet · 2026-10-13 |  |
| [aussie1579/hw2-frame-vr](https://github.com/aussie1579/hw2-frame-vr) | Proof-of-concept VR mod for Homeworld 2 Remastered on the Steam Frame: opengl32.dll proxy with synchronized stereo, a h… |  |  |  | MIT | 1 | quiet · 2026-10-20 |  |
| [ElHombreAlex/FTL-Faster-Than-Light-VR](https://github.com/ElHombreAlex/FTL-Faster-Than-Light-VR) | Unofficial VR mod for FTL: Faster Than Light. Requires an owned copy of FTL. Follow the setup before launching, it won'… |  |  |  | MIT | 1 | quiet · 2026-10-05 |  |
| [astromaddie/sfvr](https://github.com/astromaddie/sfvr) | Shared helpers behind a set of VR ports |  |  |  | MIT | 0 | quiet · 2026-10-11 |  |
| [josethevrtech/magicshelf-sonic-tiger](https://github.com/josethevrtech/magicshelf-sonic-tiger) | Sonic Tiger LCD handheld for MagicShelf on Steam Frame. Internet Archive player, no ROM import. |  |  |  | GPL-3.0 | 0 | quiet · 2026-10-27 |  |

### Hardware (4)

| Project | What it does | Also in | Runs on | Touches | Licence | Stars | Activity | Manifest |
|---|---|---|---|---|---|---|---|---|
| [Nieko27/Frame-Workshop](https://github.com/Nieko27/Frame-Workshop) | Open hardware designs |  |  |  | CERN-OHL-S-2.0 | 113 | active · 2026-11-20 |  |
| [DeeJanuz/steam-frame-pd100-mount](https://github.com/DeeJanuz/steam-frame-pd100-mount) | Mount |  |  |  | MIT | 18 | quiet · 2026-10-09 |  |
| [ravngr/3dscan-ArcturusCamera](https://github.com/ravngr/3dscan-ArcturusCamera) | 3D scan of the colour camera module |  |  |  | CC-BY-SA-4.0 | 0 | quiet · 2026-10-13 |  |

Also here: [arealjim/heatlayer](#overlays-and-huds-17)

### Not sorted yet (84)

Tagged `steam-frame` on GitHub, with no manifest and no curated entry yet.

| Project | What it does | Also in | Runs on | Touches | Licence | Stars | Activity | Manifest |
|---|---|---|---|---|---|---|---|---|
| [nicolas-riera/Quest1-SteamOS](https://github.com/nicolas-riera/Quest1-SteamOS) | Native SteamOS on the Oculus Quest 1 |  |  |  | other (see repo) | 115 | active · 2026-12-30 |  |
| [kekkodance/cornice](https://github.com/kekkodance/cornice) | Unified Mod Manager that brings many Quality-of-Life improvements and fixes to Steam Frame. |  |  |  | other (see repo) | 32 | active · 2026-12-30 |  |
| [NathanKneT/CloudpunkVRevival](https://github.com/NathanKneT/CloudpunkVRevival) | Free VR mod for Cloudpunk on PC, with motion controls (SteamVR). Fan-made. |  |  |  | MIT | 30 | active · 2026-12-24 |  |
| [alferiko/FrameCommander](https://github.com/alferiko/FrameCommander) | Free Steam Frame manager for Windows and Linux. Install 90 of 150 community modules in two clicks, launch games, transf… |  |  |  | MIT | 21 | active · 2026-12-30 |  |
| [PhantomRunner127/Reframed](https://github.com/PhantomRunner127/Reframed) | A simple easy to use Mod Manger for Steam Frame |  |  |  | MIT | 14 | active · 2026-12-29 |  |
| [ObeseCatLord/Gurumin-Enhanced-Rendering](https://github.com/ObeseCatLord/Gurumin-Enhanced-Rendering) | High-resolution ultrawide rendering, smooth frame interpolation, free camera and 6DoF VR for Gurumin on Steam — Windows… |  |  |  | other (see repo) | 11 | active · 2026-12-23 |  |
| [HynoR/frame-vrc](https://github.com/HynoR/frame-vrc) | Running PC Version VRchat On Steam Frame |  |  |  | Apache-2.0 | 10 | active · 2026-12-02 |  |
| [RxVreality/fratio](https://github.com/RxVreality/fratio) | Shape the Steam Frame's theater screen to a flat game's real aspect ratio: 16:10, 21:9 or 32:9, picked per game in a da… |  |  |  | MIT | 10 | active · 2026-12-30 |  |
| [ShigemoriYuuya/roy-controller-finger-smoother](https://github.com/ShigemoriYuuya/roy-controller-finger-smoother) | Unofficial SteamVR driver + settings app that smooths finger-tracking jitter on Steam Frame (Roy) controllers. AI-gener… |  |  |  | MIT | 10 | active · 2026-12-16 |  |
| [legowerewolf/deck-tailscale](https://github.com/legowerewolf/deck-tailscale) | Install Tailscale on SteamOS as a systemd system extension |  |  |  | none found | 9 | active · 2026-12-10 |  |
| [RxVreality/FrameGrab](https://github.com/RxVreality/FrameGrab) | Play a Switch 2 (or any HDMI source) through a USB capture card on a big screen in the Steam Frame, natively on the hea… |  |  |  | MIT | 9 | active · 2026-12-01 |  |
| [Wurby/sideframe](https://github.com/Wurby/sideframe) | Your Mac desktop in your Steam Frame, as a SteamVR dashboard tab |  |  |  | MIT | 9 | active · 2026-12-08 |  |
| [ALXGtech/FrameGyroSteer](https://github.com/ALXGtech/FrameGyroSteer) | Steer and fly by tilting your Steam Frame controllers in flat and VR games, on Frame or streamed from a PC. |  |  |  | other (see repo) | 8 | active · 2026-12-15 |  |
| [NathanKneT/VRTRAKILL](https://github.com/NathanKneT/VRTRAKILL) | VR mod for ULTRAKILL on the current Steam version, no downgrade. Motion controls, through SteamVR. Continues whateverus… |  |  |  | AGPL-3.0 | 7 | active · 2026-12-23 |  |
| [mog422/index-frame-relay](https://github.com/mog422/index-frame-relay) | Relay Valve Index controllers to Steam Frame's native SteamVR environment, enabling full headset UI interaction and gua… |  |  |  | MIT | 6 | active · 2026-11-05 |  |
| [breferrari/vr-pixel-refresher](https://github.com/breferrari/vr-pixel-refresher) | Pixel refresher and image-retention test for VR headsets (OpenXR + Vulkan). Fills both eyes edge to edge with white, co… |  |  |  | MIT | 5 | active · 2026-12-04 |  |
| [dpusceddu/BlackVR](https://github.com/dpusceddu/BlackVR) | Virtual Reality port of Black (Criterion Games, 2006) for Meta Quest, Steam Frame &amp; PCVR |  |  |  | MIT | 5 | active · 2026-12-19 |  |
| [EncidXVII/SweatXR](https://github.com/EncidXVII/SweatXR) | VR fitness tracker for every SteamVR game: calories, active minutes and heart rate. Your data stays on your PC. |  |  |  | GPL-3.0 | 5 | active · 2026-12-25 |  |
| [EncidXVII/WristXR](https://github.com/EncidXVII/WristXR) | VR desktop overlay for SteamVR: your screens in VR, a VR keyboard and a wrist watch. Windows and Linux. |  |  |  | GPL-3.0 | 5 | active · 2026-12-30 |  |
| [system-vr/PyrolinkVR](https://github.com/system-vr/PyrolinkVR) | Low-latency PC-VR over Wi-Fi to standalone headsets, with a GPU wavelet codec (Pyrowave) tuned for aggressive eye-track… |  |  |  | MIT | 5 | active · 2026-12-30 |  |
| [cryptofyre/Environmental](https://github.com/cryptofyre/Environmental) | A tool to make your Steam Frame finally something worth living in. |  |  |  | none found | 4 | active · 2026-11-23 |  |
| [lostpanda85/frame-docs](https://github.com/lostpanda85/frame-docs) | Unofficial developer notes for the Steam Frame's OS: services, APIs, hardware, kernel, boot and firmware, all verified… |  |  |  | MIT | 4 | active · 2026-11-21 |  |
| [oofz/framedesktop](https://github.com/oofz/framedesktop) | Frame Desktop is a lightweight, purpose-built Windows PC desktop streamer + SteamVR desktop scene with a custom low-lat… |  |  |  | GPL-3.0 | 4 | active · 2026-12-07 |  |
| [owca6666/wifi-congestion-vr](https://github.com/owca6666/wifi-congestion-vr) | See, map and fix your Wi-Fi in VR on Steam Frame, and find out why PC streaming stutters |  |  |  | MIT | 4 | active · 2026-12-30 |  |
| [kekkodance/frame-SLO](https://github.com/kekkodance/frame-SLO) | Enforces Single Link Operation on Steam Frame's shared Wi-Fi radio and fixes ath12k reorder drops for VR Link |  |  |  | other (see repo) | 3 | archived · 2026-12-28 |  |
| [TakeyaSaito/frame-remote](https://github.com/TakeyaSaito/frame-remote) | SteamVR dashboard buttons on the Steam Frame that run commands on your Linux gaming PC: start/close SteamVR and games,… |  |  |  | MIT | 3 | active · 2026-11-18 |  |
| [dhies23/PUKEY-GODDESS-SHOT-TRICK-VR-MOD](https://github.com/dhies23/PUKEY-GODDESS-SHOT-TRICK-VR-MOD) | 《酒鬼女神的酒诡》非官方 PC VR 模组 \| Steam Frame · Index · Quest Touch · Vive · Windows MR |  |  |  | none found | 2 | active · 2026-12-18 |  |
| [Malorn44/steam-frame-polykey](https://github.com/Malorn44/steam-frame-polykey) | On-screen keyboard for Valve Steam Frame: layouts, multi-language input, prediction, swipe-typing, and offline dictation |  |  |  | MIT | 2 | active · 2026-12-03 |  |
| [RxVreality/Portaballs](https://github.com/RxVreality/Portaballs) | VR proof of concept: throw paint by hand and the splats become portals you can walk through. Runs on s&amp;box built fr… |  |  |  | other (see repo) | 2 | active · 2026-11-21 |  |
| [SolacianAllie/SplinterFrame](https://github.com/SolacianAllie/SplinterFrame) | Turn a Valve Steam Frame into cheap night-vision gear: keeps its built-in IR Room View Night Vision consistently ON (th… |  |  |  | GPL-3.0 | 2 | active · 2026-12-28 |  |
| [AirPostall/frame-controller-dongle](https://github.com/AirPostall/frame-controller-dongle) | ESP32-S3 as a dongle for the Steam Frame Controllers allowing them to connect to any device! Woopiee!!! |  |  |  | none found | 1 | active · 2026-11-30 |  |
| [eNotchy/aururaam](https://github.com/eNotchy/aururaam) | GUI helpers for command-line tools on the Steam Frame |  |  |  | none found | 1 | active · 2026-12-20 |  |
| [GREYBE4RD/vrperf](https://github.com/GREYBE4RD/vrperf) | A lightweight, native Linux performance overlay for SteamVR, written in Rust. It displays PCVR frame timings and system… |  |  |  | GPL-3.0 | 1 | active · 2026-12-08 |  |
| [HresTonoseZ/software-vr-frame-fx](https://github.com/HresTonoseZ/software-vr-frame-fx) | Sharpness, colour and levels for the whole Steam Frame image: Vulkan layer, presets, start with the headset, JSON API. |  |  |  | MIT | 1 | active · 2026-12-18 |  |
| [information-redacted/framedragfix](https://github.com/information-redacted/framedragfix) | a fix for OVRAS SpaceDrag remote panel misalignment when streaming with the Steam Frame |  |  |  | none found | 1 | active · 2026-12-04 |  |
| [jfbobier/airframexr-steamframe](https://github.com/jfbobier/airframexr-steamframe) | AirFrameXR client for Valve's Steam Frame: native SteamOS (arm64) OpenXR client with V4L2 hardware HEVC decoding, for t… |  |  |  | MIT | 1 | active · 2026-12-15 |  |
| [kekkodance/frame-fixDACsleep](https://github.com/kekkodance/frame-fixDACsleep) | Fixes Steam Frame USB-C DAC battery-sleep kernel crash, wake re-enumeration, and auto-mute fade-in |  |  |  | other (see repo) | 1 | archived · 2026-12-28 |  |
| [Mass1milian0/FrameSync](https://github.com/Mass1milian0/FrameSync) | Sync your frame clipboard with windows and the other way around - WARNING: VIBECODED |  |  |  | none found | 1 | active · 2026-11-16 |  |
| [MrDarkMoon/real-phone-vr](https://github.com/MrDarkMoon/real-phone-vr) | Your real Android phone inside VR on the Steam Frame: tracked by six small lights on its screen and its motion sensors,… |  |  |  | MIT | 1 | active · 2026-12-30 |  |
| [SteamLuaTools/SteamLuaTools](https://github.com/SteamLuaTools/SteamLuaTools) | SteamLuaTools Lua plugin helper suite for Millennium indexing manifest trees, Steam Deck theme layouts, and library com… |  |  |  | MIT | 1 | active · 2026-12-15 |  |
| [adepssimius/frame-lights-out](https://github.com/adepssimius/frame-lights-out) | Framey plugin: turn off the Steam Frame's status LED from SteamVR Quick Settings |  |  |  | MIT | 0 | active · 2026-11-16 |  |
| [alferiko/FrameOBlack](https://github.com/alferiko/FrameOBlack) | Adaptive contrast for Valve Steam Frame. Get deeper blacks in dark VR scenes with automatic LCD backlight control and a… |  |  |  | none found | 0 | active · 2026-12-31 |  |
| [alferiko/FrameORec](https://github.com/alferiko/FrameORec) | SteamVR screen recorder for Steam Frame. Record VR gameplay from your wrist with H.264 or HEVC, system audio and mic co… |  |  |  | none found | 0 | active · 2026-12-27 |  |
| [BloodshedRomance/media-assembly-tools](https://github.com/BloodshedRomance/media-assembly-tools) | Turn Steam Frame game recordings (.m4s chunks) into one MP4 or MOV, without re-encoding. Also joins split video clips w… |  |  |  | MIT | 0 | active · 2026-12-30 |  |
| [C0ldbloodthe0ry/frame-usb-link](https://github.com/C0ldbloodthe0ry/frame-usb-link) | Connect a Steam Frame to a Steam Deck, Steam Machine or Linux PC over one USB-C cable: an app-menu On/Off switch on the… |  |  |  | other (see repo) | 0 | active · 2026-12-26 |  |
| [C0ldbloodthe0ry/korg-gadget-vr-steamvr](https://github.com/C0ldbloodthe0ry/korg-gadget-vr-steamvr) | Unofficial fix for KORG Gadget VR on SteamVR: controller bindings and a view-height mod. Free to use, no credit needed. |  |  |  | MIT-0 | 0 | active · 2026-12-04 |  |
| [DiscreteTom/bbvr](https://github.com/DiscreteTom/bbvr) | A VR brick-breaker. |  |  |  | AGPL-3.0 | 0 | active · 2026-12-24 |  |
| [dividebysandwich/neon-lasertag](https://github.com/dividebysandwich/neon-lasertag) | A fun and fast laser tag experience in 2D and VR |  |  |  | none found | 0 | active · 2026-11-12 |  |
| [Echazu/time-crisis-vr](https://github.com/Echazu/time-crisis-vr) | Play Time Crisis in VR on Meta Quest and PCVR with tracked pistol aiming, stereo rendering, original arcade gameplay, a… |  |  |  | none found | 0 | active · 2026-11-06 |  |
| [Elter71/magic-keyboard-linux-pair](https://github.com/Elter71/magic-keyboard-linux-pair) | Pair an Apple Magic Keyboard over the USB cable on Linux / Steam Frame, like macOS does |  |  |  | GPL-3.0 | 0 | active · 2026-11-20 |  |
| [EpicGazel/frame-battery](https://github.com/EpicGazel/frame-battery) | Battery charge limiter for the Steam Frame, with a Framey page. Unofficial. |  |  |  | GPL-2.0 | 0 | active · 2026-12-01 |  |
| [ericsandu/steamframe-mirror](https://github.com/ericsandu/steamframe-mirror) | Mirror a Steam Frame's SteamVR virtual camera to any browser or VLC. Drives the Qualcomm Iris H.264 encoder through raw… |  |  |  | MIT | 0 | active · 2026-12-20 |  |
| [fengmang06-boop/usb-socket-gauge](https://github.com/fengmang06-boop/usb-socket-gauge) | Printable USB extension socket gauge and adjustable mount fit calculator. Works offline. |  |  |  | none found | 0 | active · 2026-12-31 |  |
| [Futuremappermydud/hexecutor-frame](https://github.com/Futuremappermydud/hexecutor-frame) | Open Source Steam Frame cDSP/Hexagon Runtime |  |  |  | none found | 0 | active · 2026-12-29 |  |
| [geekexile/frame-pad-bridge](https://github.com/geekexile/frame-pad-bridge) | Play gamepad-only VR games (e.g. Overload) on a standalone Steam Frame with its own controllers |  |  |  | MIT | 0 | active · 2026-12-02 |  |
| [geri43/steam-frame-sensor-logger](https://github.com/geri43/steam-frame-sensor-logger) | Logs around 200 sensors of a Steam Frame for diagnostic purposes |  |  |  | MIT | 0 | active · 2026-12-09 |  |
| [GlitchNullCore/Thirl](https://github.com/GlitchNullCore/Thirl) | Free PC VR and desktop streaming from Windows to Quest, PICO, Steam Frame and other supported headsets. |  |  |  | none found | 0 | active · 2026-11-18 |  |
| [Haritan4141/SteamFrame-QuestStyle-VRChat-Bindings](https://github.com/Haritan4141/SteamFrame-QuestStyle-VRChat-Bindings) | Quest-style controller bindings for Steam Frame in VRChat. Fixes unreliable finger gestures while preserving standard c… |  |  |  | none found | 0 | active · 2026-11-21 |  |
| [HresTonoseZ/software-vr-frame-awake](https://github.com/HresTonoseZ/software-vr-frame-awake) | Keeps the Steam Frame awake when you take it off: choose when the screens turn off, start with the headset, JSON API. |  |  |  | none found | 0 | active · 2026-12-17 |  |
| [HresTonoseZ/software-vr-frame-fan](https://github.com/HresTonoseZ/software-vr-frame-fan) | Runs the Steam Frame's fan your way: fan curves with a safety floor, instant hand-back to SteamVR, start with the heads… |  |  |  | none found | 0 | active · 2026-12-17 |  |
| [HresTonoseZ/software-vr-frame-hands](https://github.com/HresTonoseZ/software-vr-frame-hands) | Hand tracking for the Steam Frame with its own cameras: hands in VR and in PC games, gestures, start with the headset,… |  |  |  | none found | 0 | active · 2026-12-18 |  |
| [kayces/valve-steam-frame-45w-pd-6ghz-matrix](https://github.com/kayces/valve-steam-frame-45w-pd-6ghz-matrix) | Open compatibility matrix auditing 45W (15V/3A PDO) USB-C power banks, GaN chargers, UHS-I A2 microSD cards &amp; 6GHz… |  |  |  | MIT | 0 | active · 2026-12-25 |  |
| [kekkodance/frame-passtrue](https://github.com/kekkodance/frame-passtrue) | Fixes washed-out greens on your Steam Frame when viewing your PC desktop in passthrough over Steam Link VR. |  |  |  | other (see repo) | 0 | archived · 2026-12-28 |  |
| [matteobuscicchio/steamOS-dictation](https://github.com/matteobuscicchio/steamOS-dictation) | Offline voice dictation for Steam Frame (SteamOS / SteamVR): push-to-talk speech-to-text typed into any app, powered by… |  |  |  | MIT | 0 | active · 2026-12-13 |  |
| [Molier/PengVR](https://github.com/Molier/PengVR) | First-person VR for PengVIn on Linux, built for the Steam Frame (OpenXR, SteamVR). Work in progress. |  |  |  | GPL-3.0 | 0 | active · 2026-12-24 |  |
| [ondorela/steamframe-disc-stream](https://github.com/ondorela/steamframe-disc-stream) | Watch DVDs (and unprotected Blu-rays) from your Windows PC's drive on a big screen in Steam Frame / PCのDVDと、コピー保護の無いBlu… |  |  |  | MIT | 0 | active · 2026-12-27 |  |
| [owca6666/frame-shuttle](https://github.com/owca6666/frame-shuttle) | Drag files between a Windows PC and a Steam Frame |  |  |  | MIT | 0 | active · 2026-12-28 |  |
| [Retr0MrWave/frame-adapter-mac](https://github.com/Retr0MrWave/frame-adapter-mac) | Stream SteamVR running in CrossOver on an Apple Silicon Mac to a Steam Frame through its wireless adapter |  |  |  | Apache-2.0 | 0 | active · 2026-12-22 |  |
| [rsvr-apps/steam-frame-ssh](https://github.com/rsvr-apps/steam-frame-ssh) | Short guide: turn on SSH on a Steam Frame and log in from your PC with a key. |  |  |  | Apache-2.0 | 0 | active · 2026-12-01 |  |
| [RxVreality/ocuframe](https://github.com/RxVreality/ocuframe) | OcuFrame: Meta/Oculus PC games on the Steam Frame (fork of LibreVR/Revive) |  |  |  | other (see repo) | 0 | active · 2026-11-29 |  |
| [ShigemoriYuuya/roy-finger-tracking-research](https://github.com/ShigemoriYuuya/roy-finger-tracking-research) | Archived 2026-12-16 · Roy Assist の開発は終了しました。Finger Smoother は開発継続中です。Steam Frame finger tracking research and historica… |  |  |  | MIT | 0 | archived · 2026-12-16 |  |
| [snowbowls/mapmule](https://github.com/snowbowls/mapmule) | Carries your Beat Saber maps between your Windows PC and your Steam Frame, both ways. |  |  |  | MIT | 0 | active · 2026-12-31 |  |
| [Spencer0187/steam-frame-0999-dongle-research](https://github.com/Spencer0187/steam-frame-0999-dongle-research) | Community investigation of Steam Frame RTL8852CU Wi-Fi dongle firmware 0x999 / PLE master-10 size-limit faults on Linux |  |  |  | MIT | 0 | active · 2026-11-20 |  |
| [Tamayura707/steam-frame-6ghz-softap-fix](https://github.com/Tamayura707/steam-frame-6ghz-softap-fix) | An unofficial investigation and workaround for Steam Frame 6 GHz wireless adapter connection failures caused by a softa… |  |  |  | other (see repo) | 0 | active · 2026-12-29 |  |
| [TobseF/CozyMarbles-VR-Mod](https://github.com/TobseF/CozyMarbles-VR-Mod) | Stream Frame VR support for the CozyMarbles game |  |  |  | MIT | 0 | active · 2026-11-16 |  |
| [turboncelucionce/steam-frame-drawing-tablet](https://github.com/turboncelucionce/steam-frame-drawing-tablet) | Pen tablet driver for Steam Frame's native desktop |  |  |  | GPL-2.0 | 0 | active · 2026-11-08 |  |
| [TylerK26/framewall](https://github.com/TylerK26/framewall) | An app to stream your main monitor, plus multiple virtual monitors to the steam frame with sunshine and moonlight |  |  |  | GPL-3.0 | 0 | active · 2026-12-27 |  |
| [Ultraman287/3t](https://github.com/Ultraman287/3t) | 3T: an unofficial, eye-tracked T3 Code client for the Steam Frame, written in Blood. |  |  |  | MIT | 0 | active · 2026-12-28 |  |
| [vaclavik-xyz/frame-iphone](https://github.com/vaclavik-xyz/frame-iphone) | Your real iPhone inside SteamVR on the Steam Frame: tracked by the headset cameras (+ phone IMU), screen mirrored over… |  |  |  | none found | 0 | active · 2026-12-23 |  |
| [vaclavik-xyz/stream-frame](https://github.com/vaclavik-xyz/stream-frame) | Live picture and sound from a VR headset compositor to any screen: Vulkan implicit layer -&gt; shm ring -&gt; ffmpeg -&… |  |  |  | MIT | 0 | active · 2026-12-30 |  |
| [verified-real/audioshield-steam-frame-fix](https://github.com/verified-real/audioshield-steam-frame-fix) | Unofficial fix to run Audioshield standalone on the Steam Frame |  |  |  | MIT | 0 | active · 2026-12-25 |  |
| [WilliamJizh/chromium-frame](https://github.com/WilliamJizh/chromium-frame) | Patches, launcher and Flatpak packaging for Chromium 159 on the Valve Steam Frame: HEVC on the hardware decoder, and re… |  |  |  | other (see repo) | 0 | active · 2026-12-14 |  |
| [zipleen/screenpane](https://github.com/zipleen/screenpane) | Mac screen sharing for the Steam Frame |  |  |  | AGPL-3.0 | 0 | active · 2026-12-11 |  |
| [zymooll/steam-frame-uu](https://github.com/zymooll/steam-frame-uu) | Run NetEase UU Accelerator standalone on Steam Frame (ARM64 SteamOS) via isolated netns, Framely VR plugin &amp; CLI |  |  |  | MIT | 0 | active · 2026-12-16 |  |

238 projects, 8 with a `steam-frame.yml`, 61 with a *Touches* entry; 173 active, 56 quiet, 9 archived as of 2026-12-31.
<!-- catalog:end -->

## catalog.json

One object per project under `projects`, sorted by repo name. Keys:

| Key | Meaning |
|---|---|
| `repo`, `url`, `description`, `license`, `stars`, `pushed_at`, `archived` | From GitHub. `pushed_at` is a date (YYYY-MM-DD). |
| `note` | Our one-line summary from `data/projects.yml`, or null. |
| `provides`, `implements`, `runs_on`, `install`, `tested` | From the project's `steam-frame.yml`, else its curated entry. |
| `source` | `manifest`, `curated` or `topic`: where the sorting came from. |
| `maintained` | `active`, `quiet`, `dormant` or `archived` as of `generated` (see Activity above); null without a push date. |
| `fork` | true when GitHub marks the repo as a fork. |
| `fork_of`, `fork_source` | The repo it was forked from, and the root of its fork network; null when not a fork. |
| `separate_project` | true when the fork's manifest says it is its own project. |
| `listed_under` | The listed project this fork is shown under, or null when it has its own row. |

The top level also carries `generated`, `manifest_spec`, `license`, `vocabulary` and
`maintained_days` (the two thresholds). New keys are only ever added, so a reader written for
an older file keeps working; ignore keys you don't know.

## How it's built

`fc-catalog build` reads the curated list, searches GitHub for the `steam-frame` topic and
fetches each repo's `steam-frame.yml`. It then writes `catalog.json`, the tables above,
[COMPAT.md](COMPAT.md) and [PROBLEMS.md](PROBLEMS.md) (manifests that failed to parse).
A weekly GitHub Action runs it. It reads only public data and sends nothing anywhere.
Forks found through the topic search cost one extra API call each, to learn what they were
forked from.

Compatibility reports filed with the issue form are checked by `fc-catalog reports` and kept in
`data/compat-reports.json`: the project, the headset's SteamOS version and build, the result, a one-line note,
an optional log link and the issue number, nothing about who filed it. For now a maintainer runs it by hand;
the plan is in [docs/compat-reports-prior-art.md](docs/compat-reports-prior-art.md).

```sh
pip install pyyaml
bin/fc-catalog check path/to/steam-frame.yml   # check a manifest
gh issue list -l compat-report --json number,body,createdAt > issues.json
bin/fc-catalog reports add issues.json         # check reports, keep the good ones (`check` writes nothing)
bin/fc-catalog build                           # rebuild everything (uses GITHUB_TOKEN or `gh auth token` if present)
python3 -m unittest discover tests             # tests, no network
```

## Built on

- **[awesome-steam-frame](https://github.com/kosantosbik/awesome-steam-frame)** by kosantosbik (GPL-3.0): its
  links seeded `data/projects.yml` on 2026-11-01. Only the links were taken. The notes are our own words or the
  repo's own GitHub description, so none of the list's text is in this catalog.
- **The [GitHub REST API](https://docs.github.com/en/rest)**: each project's description, licence, stars and
  last push, and the `steam-frame` topic search.
- **[SPDX](https://spdx.org/licenses/) licence identifiers**, as GitHub reports them, in the Licence column.
- Inspired by **[codemeta](https://codemeta.github.io)**: a `steam-frame.yml` key means what codemeta's field
  for the same thing means. publiccode.yml, AppStream and the `plugin.json` of Decky and Framey were weighed
  first (the spec's "Why another file").
- **[PyYAML](https://pyyaml.org)** (MIT), the one dependency.

Part of [frame-commons](https://github.com/frame-commons). Not affiliated with Valve.

**Licences:** the code is MIT ([LICENSE](LICENSE)). The manifest spec, the catalog data (`catalog.json`, the
tables, COMPAT.md, CHANGES.md, `changes.json`, `changes.xml`, `data/`) and the field guide (GUIDE.md) are CC0 1.0 ([LICENSE-data](LICENSE-data); the spec
also carries its own copy, [spec/LICENSE](spec/LICENSE)): copy them into anything.

Made with help from Claude.
