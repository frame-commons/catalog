# Steam Frame field guide

Which open tools to reach for, area by area, for the Valve Steam Frame (SteamOS on ARM64). The
[catalog](README.md) lists everything we have found. This guide picks from it, says why, and says what
the evidence is.

**Last reviewed 2026-12-18** (headset versions, new tools, star counts). Star counts in this guide
were checked on 2026-12-18, and so were the push dates beside them. Licences and archive status were
last re-checked on 2026-12-11 where the text gives them, and on 2026-12-18 for the tools added that day; the rest of each entry dates
from when it was added (2026-11-01, 2026-11-06 or 2026-11-15). Frame
software moves weekly, so
treat anything older than a month as possibly stale.

**How this was put together.** From each project's README, its GitHub metadata, its issue tracker and
Valve's public documentation. It is not a hands-on test of every tool. "Per its README" means the
claim is the project's own and we have not reproduced it. Where nobody has published evidence, we say
so.

**Corrections are welcome.** If a pick is wrong, out of date or unfair, open a pull request against
this file or an issue. Maintainers of listed projects: a `tested:` record in your
[`steam-frame.yml`](spec/steam-frame-yml.md) is the best evidence you can give, and it lands in
[COMPAT.md](COMPAT.md).

## Selection criteria

A tool is a pick when it meets most of these, and the text says which ones it misses:

1. **Source is public.** Open source is preferred. Source-available or unlicensed code is flagged
   ("no licence file" means the code is public but not open source until its author adds one).
   Closed tools appear only where they are the only option, or where Valve's own built-in feature is
   the right answer (listed first and marked closed).
2. **Maintained.** A push in the last few weeks, issues answered.
3. **Evidence it works on the Frame.** A README that names the headset OS or SteamVR version it was
   tested on, a test record, or an issue thread from users.
4. **Licence clarity,** including for model weights and bundled third-party parts.
5. **No telemetry.** We don't recommend tools that send usage data. Where a dependency does, it is
   noted.

Valve's own features count as options too, and where one is the right answer it is listed first.

**Disclosure.** This guide is written by frame-commons' admin (@arealjim). Two listed projects belong
to this org ([frame-commons/catalog](https://github.com/frame-commons/catalog) and
[frame-commons/xr-tweak](https://github.com/frame-commons/xr-tweak)) and one to the admin
personally ([arealjim/frame-stream](https://github.com/arealjim/frame-stream)). All three are marked
"(maintained by this org's admin)" and are not ranked above alternatives without public evidence.

## Before you install anything

- **Most community tools install into your home folder** with a `curl … | bash` line run in desktop
  mode. Home survives OS updates; the read-only system image does not keep changes. Read the script
  first.
- **Developer Mode** (Settings → System) turns on SSH and other developer access; many tools need it.
  See Valve's
  [Frame setup page](https://partner.steamgames.com/doc/steamhardware/steamframe/setup). Set a strong
  password when you turn it on: with SSH enabled, anyone on your network who knows it can log in.
- **Many projects are weeks old and tested on one headset,** so "works for the author" is often the
  whole evidence.
- **Updates break things.** Where an older README names a headset OS version, it is usually 0.3.x or 0.4.x.
  **SteamOS 0.5 reached the stable channel for everyone on 2026-12-01**
  ([Valve's notes](https://store.steampowered.com/news/app/4165890/view/694278903563291555)), after
  betas 0.5.6 to 0.5.11 through October and November. Valve called the 0.5.11 beta a candidate for it;
  the stable build carries
  SteamVR 2.19. The beta channel moved on to
  [0.5.12](https://store.steampowered.com/news/app/4165890/view/687524885344290655) on 2026-12-16, with
  SteamVR 2.19.7, better eye-tracking accuracy, noise and latency, better noise suppression with
  external microphones or speakers, a fix for the headset not going to sleep by itself, fixes for
  overlays that did not appear or did not get input focus, and controller firmware that keeps
  finger tracking from sticking nearly open or nearly closed. What 0.5 changes for the tools below: WebXR in Chromium 157 and later; a
  fix for the mic-audio bug (see Voice); Valve's own echo-cancellation and noise-suppression switches
  (with the Steam Client beta); Room View while you stream PC VR, with a chroma key so games can choose
  where the room shows (it needs SteamVR 2.19 on the PC); a global display-sharpness setting
  (VR Settings → Display, on by default); per-game haptics strength; prism correction (diplopia) under
  General → Accessibility; a fix for a lock-up caused by some Discover apps such as VLC; `.apk` files in
  desktop mode's "Add to Steam" menu; and a fix for a hang at the logo after an OS update. Foveated
  Sharpening is renamed SGSR Sharpening, and Advanced Supersampling is gone on the Frame. Tools written
  for 0.4.x may still work, but few READMEs report 0.5 yet; where one does, we say so.
  [Frame Control's notes](https://github.com/saphid/frame-control/blob/main/docs/steamos-2026-10-compat.md)
  cover the connection changes that started in 0.5.6.
- **Tools that drive Steam's own UI** (pressing buttons, injecting into the Steam client) usually need
  *CEF Remote Debugging* turned on in Steam's developer settings. That is a debugging interface;
  decide whether you want it left on.

---

## Streaming from a PC

**Pick: Valve's own Steam Link VR streaming** from a PC, over Wi-Fi or the bundled wireless adapter.
Windows is the host Valve documents; Linux hosts work for many users (see below). Nothing to
install on the headset, and it does eye-tracked foveated streaming.

- *Evidence:* Valve's supported path.
- *Linux hosts:* launch-month reports varied by distribution, desktop session and GPU. If a VR
  title launched from the headset never starts SteamVR, see
  [SteamVR-for-Linux #962](https://github.com/ValveSoftware/SteamVR-for-Linux/issues/962) for the
  workarounds people used (start SteamVR on the desktop first; one commenter also needed
  `PRESSURE_VESSEL_IMPORT_OPENXR_1_RUNTIMES=1`). Valve closed the issue on 2026-09-27, saying a fix
  was in progress; we found no later note that it has shipped, so the workarounds may still be needed.
  One user reported on 2026-11-02 that VR streaming from Fedora 44 (KDE, NVIDIA) now works for them,
  while desktop streaming still shows only the mouse pointer
  ([thread](https://www.reddit.com/r/SteamFrame/comments/1xlovid/)).
- *SteamVR 2.19 (stable since 2026-12-01)* raises the default streamed resolution (encoded video
  1152 → 1280 on the Frame, render scale 1.5), sharpens colour detail and text, adds per-app refresh
  rate overrides and per-app chroma-key settings, and asks before sharing eye-tracking data with PC
  apps ([Valve's notes](https://store.steampowered.com/news/app/250820/view/683019904491719692)).
  Settings you changed by hand are kept; set them back to Auto to get the new defaults. The
  [2.19.7 hotfix](https://store.steampowered.com/news/app/250820/view/654873763323577459) (2026-12-12)
  fixes an occasional Steam Link crash while reprojecting frames, and on Linux PCs, crashes of WayVR
  and other overlay tools.
- *Limits:* closed source; no macOS host (see below).

**Main open alternative: [WiVRn](https://github.com/WiVRn/WiVRn)** (GPL-3.0, 1940★, pushed
2026-12-18), for Linux hosts that want an open OpenXR stack (Monado-based).

- *Evidence:* a native Frame client was merged on 2026-09-27
  ([PR #1130](https://github.com/WiVRn/WiVRn/pull/1130)); the PR author reports audio, H.264/H.265
  8-bit video and both Touch and Frame controller profiles working. CI builds it in Valve's Steam
  Runtime 4 arm64 SDK image (`wivrn-frame-client.zip`).
- *Choose it when:* you are on Linux, want to stream through Monado, or want to tune the encoder.
- *Limits:* the newest tagged release (v26.9, 2026-09-12) predates Frame support, so you need a CI
  build. Open Frame issues include double vision on lobby hands and lasers
  ([#1140](https://github.com/WiVRn/WiVRn/issues/1140)), jitter on some units
  ([#1173](https://github.com/WiVRn/WiVRn/issues/1173)) and reconnect failures after a refresh-rate
  change ([#1181](https://github.com/WiVRn/WiVRn/issues/1181)). The client must be added to Steam
  and launched from the library, or the OpenXR loader is not found. As of the PR, no 10-bit or AV1
  decode on the headset's kernel. Linux host only.
  [ALVR](https://github.com/alvr-org/ALVR) has no Frame client yet
  ([#3411](https://github.com/alvr-org/ALVR/issues/3411)).

**For flat games and the desktop: [Moonlight XR for
Frame](https://github.com/simplysanatori/moonlight-xr-steam-frame)**
(GPL-3.0, 48★, pushed 2026-12-09), a native port of Sean Gilleece's
[Moonlight XR](https://github.com/Gilleece/moonlight-android-xr), a client for
[Sunshine](https://github.com/LizardByte/Sunshine)
or [Apollo](https://github.com/ClassicOldSong/Apollo) hosts.

- *Evidence:* v1.5.0 (2026-12-09; 3D on the headset's GPU, microphone to Apollo-based hosts). An
  earlier README reported use on one Frame (SteamOS 0.4.5, SteamVR 2.18) against one Windows PC; the
  current one names no SteamOS version. Hardware H.264/HEVC decode, AV1 on SteamOS 0.5.10 or later,
  10-bit and HDR (since v1.4.0), 72–144 Hz, Wi-Fi, adapter or USB cable.
- *Choose it over Valve's flat streaming when:* you want a curved or 3D screen, per-button
  controller remapping, Apollo's virtual display, or a non-Steam host.
- *Limits:* single-tester evidence. The older
  [Lepton-based build](https://github.com/simplysanatori/moonlight-xr-lepton) was archived on its
  author's word in favour of this native client (now v1.5.0, 2026-12-09); its APKs stay downloadable.

**Helpers for PC streaming**

- [SteamFrameDongleFix](https://github.com/AnotherMike-exe/SteamFrameDongleFix) (MIT): for Linux
  hosts whose desktop freezes for seconds at a time while the wireless adapter is plugged in. New
  (2026-10-27), no stars yet; needs kernel 7.2+ with rtw89 debugfs.
- [Frame Control](https://github.com/saphid/frame-control) ships a Linux wireless-adapter doctor
  (see Tooling).
- [SteamFrame Advanced Options](https://github.com/elliotttate/SteamFrame-Advanced-Options) (MIT,
  87★, pushed 2026-10-16): a Windows app that sets the stream's bitrate and foveation, graphs what
  the encoder actually produces, and edits Steam Link's hidden settings. *Limits:* Windows 11
  and NVIDIA for the measurements. Its encoder monitor hooks into SteamVR on the PC, and Auto Tune reads the
  driver's memory. The optional 500 Mbps override patches a SteamVR driver file (with a verified
  backup). The experimental AV1/H.264 mode patches the headset's streaming client over SSH, on headset
  builds it recognises. The release includes a GPL-2.0-only decoder. A
  [fork](https://github.com/Lropss/SteamFrame-Advanced-Options) (MIT, pushed 2026-11-02) adds Auto
  Tune support for SteamVR 2.18.4 (one full run, per its README).
- [FoveaXR](https://github.com/EncidXVII/FoveaXR) (GPL-3.0, 42★, created 2026-11-22, pushed
  2026-12-17): foveated rendering for PC VR games that have none, through an OpenXR API layer or a
  per-game OpenVR swap, with no game mods. Fixed foveation on any headset; an eye-tracked mode uses the
  eye data the Frame shares with PC apps. *Limits, per its README:* early access (0.5); eye-tracked mode
  and the Linux (Proton) build are experimental, the Linux build for Direct3D 12 games only; Direct3D 12
  needs an RTX 20, RX 6000 or Intel Arc GPU or newer, Direct3D 11 an NVIDIA RTX 20 or newer; it replaces a game's `openvr_api.dll` (uninstall puts it back) and skips
  anti-cheat games. How much it saves depends on the game; it measures that for you.
- [Frame Audio Mixer](https://github.com/marcus-universe/frame-audio-mixer) (MIT): mixes headset-app
  audio with the mic and sends it to the PC as the streaming microphone.
- [steam-frame-chroma-key](https://github.com/spyjacob/steam-frame-chroma-key) (MIT): chroma-key
  mixed reality for PC streaming.
- [Cockpit Portal](https://github.com/wazooda/cockpit-portal) (MIT, created 2026-11-05): a passthrough
  window, on a hotkey, inside PC-streamed games, for seeing a yoke, keyboard or button box in flight
  and racing sims. Builds on steam-frame-chroma-key's compositor layer and patches a copy of one
  SteamVR shader on the headset, so a SteamVR update can stop it until it is updated. Used on one
  headset and one PC, per its README. Windows only. It loads a third-party layer into SteamVR's
  compositor, turns on a hidden SteamVR setting, and leaves your PC's SSH key able to log in to the
  headset. The portal lags the cameras, so don't rely on it for safety.

## Streaming from a Mac

**There is no Valve option:** SteamVR dropped macOS in 2020, so Steam Link VR streaming needs a
Windows or Linux PC.

**Open options, both young:**

- **[OXRSys](https://github.com/demonixis/oxrsys)** (MPL-2.0, 146★, pushed 2026-12-15) is an
  open-source OpenXR runtime for macOS (Metal, MoltenVK, VideoToolbox H.264/H.265). Upstream ships
  clients for Quest, Pico and Vision Pro. Its Steam Frame client is an open draft,
  [PR #30](https://github.com/demonixis/oxrsys/pull/30), not merged.
- **[frame-stream](https://github.com/arealjim/frame-stream)** (MIT plus upstream licences for
  patches; **maintained by this org's admin**) builds on OXRSys: it patches the Frame client from
  PR #30 (by nburns), adds Mac-side runtime fixes and engine sample projects (Godot, Unity, Unreal),
  and adds a Wine path for some Windows VR games, building on
  [oxrsys-winebridge](https://github.com/anoshmisiosdev/oxrsys-winebridge). *Evidence:* its own README
  only. It was published on 2026-10-30, has few outside
  reports yet (12★, one open issue as of 2026-12-11), and says it was tested on macOS 27 on Apple
  Silicon only. Its
  latency and game claims have not been reproduced by anyone else. *Known issue, fixed:* the headset client
  stopped building on SteamOS 0.5.8 (build 20261106), which dropped the OpenXR headers it used; the fix
  was published on 2026-11-13. It has not yet been tested on the 0.5.11 stable build.

As far as we found, these are the only public Mac-to-Frame VR paths. Neither has independent test
reports yet. Reports from other Mac users would be the most useful addition to this section.

**For flat content from a Mac:** Moonlight XR (above) against a Sunshine host on macOS, or Steam's
own Remote Play for flat games, should work in principle. *We found no published report of either
from a Mac to a Frame.*

## Desktop and windows in VR

**Valve's built-in desktop** (Launch a program → Desktop) is a single KDE Plasma screen floating in
VR. It is there on every headset and is the baseline.

**Pick for a full desktop: [Frametop](https://github.com/Frametop/frametop)** (MIT, 468★, pushed
2026-12-18). Several KDE screens of any size and shape around you, app windows pulled out into their
own panels, a mouse pointer that works across all of SteamVR, and experimental gaze pointing.

- *Evidence:* per its README, tested on SteamOS 0.4.5; ships a `scripts/doctor.sh` that checks what
  an update moved or deleted. Stable and experimental channels; prebuilt releases. Has a Discord and an
  issue tracker.
- *Limits:* about 3 GB of disk (it installs a distrobox build container in your home folder). It
  pauses during VR games by default, to hand the game the headset (configurable). Gaze mode reads
  eye-tracker data that SteamOS 0.4 moved once already,
  so it may need an update after headset updates.

**Alternative: [WayVR](https://github.com/wayvr-org/wayvr)** (GPL-3.0, 1556★, pushed 2026-12-18),
the long-standing Linux VR overlay (formerly wlx-overlay-s).

- *Choose it when:* you want individual apps floating around you rather than a full KDE desktop, or
  you already use it on a Linux PC.
- *Limits:* its README calls Frame support experimental. On the Frame it runs headless, without your
  KDE desktop, and the aarch64 AppImage currently comes from nightly CI builds, which need a GitHub
  login to download.

**Also worth knowing**

- [frame-shell](https://github.com/konsti219/frame-shell) (GPL-3.0, created 2026-10-14, pushed
  2026-12-09): a standalone shell that replaces SteamVR on the headset, running on a Frame build of
  Monado ([frame-monado](https://github.com/konsti219/frame-monado)) and built from WayVR and WiVRn.
  Its [announcement](https://www.reddit.com/r/SteamFrame/comments/1xvjp3j/) (11-14) was r/SteamFrame's most
  upvoted tool post of November so far. *Evidence:* its own README and that thread. *Limits:* two months old,
  and it swaps out the whole VR stack, so expect rough edges.
- [tovakai/frametop](https://github.com/tovakai/frametop) (MIT): a Frametop fork adding a plugin
  framework.
- [Framely](https://github.com/SteamFramelyHomebrew/framely) (AGPL-3.0): a spatial launcher, created
2026-10-03.
- [Frame Tweaks](https://github.com/AstronautCheetah/frame-tweaks) and
  [steam-frame-nix](https://github.com/lhns/steam-frame-nix) fix many desktop-mode rough edges
  (clipboard, keyboard, KDE wallet, window curvature); see Tooling.

## Hands

**Nothing solid yet.** Every camera-based hand tracker for the Frame calls itself experimental.

**Valve's controllers** sense finger positions capacitively (per Valve's product description). If
you only need finger poses in social VR, that is the stable option.
[frame-finger-correction](https://github.com/wassan0330/frame-finger-correction) (MIT, created
2026-11-05; Japanese README, English in-app) adds a per-finger dead zone, on the headset, for avatar
fingers that stay bent when yours are straight. Its README says it was checked on one Frame and one
SteamVR beta build, and it stays off on builds it cannot confirm. It uses a private SteamVR
interface, and its README warns that apps and services you use may not allow it.

**Experimental projects, for people who want to help:**

- [steam-frame-hand-tracking](https://github.com/spyjacob/steam-frame-hand-tracking) (MIT, pushed
  2026-11-12): bare hands in PC-streamed games, tracked on the headset and sent to the PC as Frame
  controllers. *Limits, per its README:* it runs the headset CPU hot (hottest core in the high 80s °C,
  peaks of 93–95 °C, and the headset rebooted once under heavy load), has a thermal watchdog, is laggy
  on fast wrist turns, and adds a Vulkan layer
  to the SteamVR compositor.
- [UmeFrame](https://github.com/Minty245/UmeFrame) (MIT code, 109★, created 2026-11-29, pushed
  2026-12-18). Camera hand tracking given to SteamVR as tracked hands with
  a full finger skeleton, both in the Frame's own SteamVR and in PC games streamed over Steam Link;
  pinches act as controller buttons in games that only know controllers, and gestures open the
  dashboard and toggle Room View. *Limits:* calls itself an early release. The default model is Meta's
  [UmeTrack](https://github.com/facebookresearch/UmeTrack) research model, CC BY-NC 4.0 (not for
  commercial use), built by the installer, on your PC or on the Frame, from Meta's download; the PC side
  listens on
  UDP 27870. Finger tracking in standalone Frame games only where the game asks SteamVR for hands.
  *Evidence:* its README ("works well day to day for us and our testers"); no SteamOS version named.
- Frametop's [hands module](https://github.com/Frametop/frametop/blob/main/hands/README.md) (MIT
  code): IR-camera hand tracking with MediaPipe models on ncnn, used for screen pokes, pinches, grabs
  and hand cut-outs in Frametop's desktop. Now has an optional NPU offload (`ft-npud`) that cuts its
  CPU use, per its README. *Limits:* still marked experimental; only inside Frametop. The stock
  MediaPipe models are Apache-2.0; its fine-tuned models on Hugging Face are
  [CC BY-NC 4.0](https://huggingface.co/DeeJanuz/frametop-hands-models), so not for commercial use.
- [FrameHands](https://github.com/AlistairBishop06/frametop-hands-only) (MIT, 94★, a Frametop fork
  created 2026-11-13, pushed 2026-12-16): Frametop's hand tracking on its own, for SteamVR menus and
  panels: aim and pinch to click and drag, direct touch on supported panels, gaze-assisted aim, a
  per-hand calibration and a quick menu on a two-fist gesture. It pauses itself in supported VR games.
  *Limits:* hand input is for menus and panels, not games. The default backend is UmeTrack (CC BY-NC,
  as above), with Mercury and a legacy tracker as fallbacks; it registers with SteamVR and loads a
  camera hook there.
  *Evidence:* its README and videos; no SteamOS version named.
- [frame-hands](https://github.com/eyfeldb/frame-hands) (MIT): headset tracker plus SteamVR driver
  and Windows bridge. *Limits:* trained models and runtime assets are not included, so it can't run
  from the repository alone.

**Elsewhere:** Monado's Mercury tracker (BSL-1.0) is an open optical hand tracker used with other
headsets. We found no Frame port.

## Eyes and face

**Pick for gaze and blinks in social VR: SteamVR's own eye-tracking OSC** over Steam Link. Nothing to
install on the headset: a SteamVR setting plus a VRCFaceTracking module.

**Pick when you want more: [frameeyeosc](https://github.com/sasaken1102r/frameeyeosc)** (sasaken1102r's
fork; MIT, 168★, pushed 2026-11-30). It adds smoothing, per-user eyelid calibration and, with the eye
cameras, widened eyes, squints and pupil size. It outputs OSC, LiveLink or its own VRCFaceTracking
module.

- *Evidence:* detailed README with a side-by-side comparison against SteamVR's own OSC (on SteamVR
  2.18.2), notes on SteamOS 0.4.3 behaviour, sends values only to your PC. Japanese README too.
- *Limits:* eyelid data comes from an internal shared-memory file, not a public API, so a headset
  update can break it. The README already documents behaviour changes in SteamOS 0.4.3.
- [Frame-EyeCal](https://github.com/Shark1nat0r/frame-eyecal) (MIT, created 2026-11-11): calibrate
  the eye tracking by hand and test its accuracy, for example to check whether lens inserts make it
  worse ([its post](https://www.reddit.com/r/SteamFrame/comments/1xtrtr4/)). *Evidence:* its own
  README only.
- The [original frameeyeosc](https://github.com/konsti219/frameeyeosc) (MIT) is the proof of concept
  it forked from; its README points users to Babble instead, and it was archived by 2026-12-11.
  [frameeye-helper](https://github.com/miyu0-bit/frameeye-helper) (MIT) is a one-button installer
  for frameeyeosc.

**Pick for expressions and mouth: [Babble Frame
Runtime](https://github.com/Project-Babble/Babble-Frame-Runtime)**
(GPL-3.0, 95★, pushed 2026-12-12). Eye openness, widen and pupil dilation from the eye cameras, plus
43 mouth blendshapes from a wired Babble face tracker, sent to VRCFaceTracking. Installs as a SteamVR
driver with a settings page and pauses the cameras when the headset is off your head.

- *Limits:* its README calls the models prototypes and the project a work in progress. Mouth tracking
  needs Babble's tracker hardware. It currently needs a specific VRCFaceTracking module linked from the
  README.
- *Forks:* [Vamprigamer005's](https://github.com/Vamprigamer005/Babble-Frame-Runtime) (pushed
  2026-11-04) adds the HTC Vive Facial Tracker as the mouth camera;
  [finaea's](https://github.com/finaea/Babble-Frame-Runtime) (pushed 2026-12-07) adds squint, gaze
  smoothing and blink hold from frameeyeosc, and any USB webcam as the mouth camera. Both GPL-3.0.

**Alternatives:** [vrcft-steam-frame](https://github.com/hakumaguro/vrcft-steam-frame) (MIT), a
VRCFaceTracking module with a guided tuning tool, tested on Windows 11 per its README.
[FrameEyeCameraFeed](https://github.com/Curtis-VL/FrameEyeCameraFeed) (MIT) serves the eye-camera
feeds to EyeTrackVR, for people who run their own models.

## Passthrough

**Valve's Room View** is built in: double-press the headset's side button or the Steam button on
either controller. Since SteamOS 0.5 (stable 2026-12-01) it also works while you stream PC VR: the
stream stays
visible, and games with OpenXR mixed-reality support blend with the room. With SteamVR 2.19 on the PC,
a chroma key lets a game (or the dashboard) choose where the room shows, with per-app settings on the
PC; keying forces the cameras on, which costs battery.

**Pick for hands-free toggling: [KnockThru](https://github.com/VioletTides/KnockThru)** (MIT, 41★,
pushed 2026-12-18). Knock twice on the headset to see the room; three times to switch between
blended and room-only. SquintThru (below) is also hands-free but has no licence file.

- *Evidence:* CI, and its detector is tested against motion recorded on a Frame (the recordings and
  rules are documented).
- *Limits:* needs Developer Mode and CEF Remote Debugging, because it presses Room View in Steam's UI.

**Alternatives**

- [frame-passthrough-shortcuts](https://github.com/KominoVR/frame-passthrough-shortcuts) (MIT):
  thumbstick gestures for blended/opaque passthrough and, with the Arcturus colour module, colour vs
  infrared. Last pushed 2026-11-04.
- [frame-aux-shortcuts](https://github.com/sasaken1102r/frame-aux-shortcuts) (MIT) puts passthrough,
  among other actions, on the aux button (uses a private SteamVR interface).
- [SquintThru](https://github.com/huntergcook/SquintThru): squint one eye to see the room. Runs on
  the headset, reads eye data through a private interface, and turns on Steam's local debug port
  (127.0.0.1:8080) itself to press Room View. Pushed 2026-10-30. *Still no licence file* as of
  2026-12-11.
- [frame-autopass](https://github.com/bod09/frame-autopass) (MIT): for the Arcturus colour module,
  switches to infrared passthrough in the dark and back. Tested on SteamOS 0.3.0 / SteamVR 2.17.10
  per its README, so check it on newer versions.
- [frame-passthrough-pip](https://github.com/Sippbox/frame-passthrough-pip) (MIT): the passthrough
  view as a small panel over any game.
- [roommate-radar](https://github.com/danthedaniel/roommate-radar) (AGPL-3.0): highlights people
  nearby with on-headset object detection. Created 2026-10-25.

## Voice and microphone

**Dictation: no single pick yet.** We found six standalone tools, all MIT and all created since late
September. None has independent test reports yet. All run speech recognition on the headset by default.
Choose by
how you want to work:

| Tool | Model | Good for | Notes |
|---|---|---|---|
| [FrameYap](https://github.com/baketnk/frame-yap) | Parakeet | Review text before it is typed; SteamVR panel; remappable | Its speech runtime (Moondream/Kestrel) includes upstream telemetry. FrameYap turns it off by default with a patch and refuses to run if the patch can't apply. Large install (about 1–1.5 GB). |
| [steam-frame-dictation](https://github.com/khvn26/steam-frame-dictation) | whisper.cpp `tiny.en`, CPU | Light, always-ready background service | English model by default. |
| [Frame Voice](https://github.com/techieyann/frame-voice) | whisper.cpp `base` or `small` | Controller-triggered, desktop and standalone apps | Per its README, not inside Steam menus or VR games. An optional cloud model (Groq, your own API key) sends audio off the headset; the local models don't. |
| [fuelCell Voice Typing](https://github.com/juanramosjr1/frame-voice) | faster-whisper, CPU | Steam search, browser, Discord; copy/paste chords | Three speed/accuracy settings. |
| [whisper-frame](https://github.com/groffta/whisper-frame) | whisper.cpp `small`, GPU (Vulkan) | Bigger model on the GPU | Push-to-talk; no push since 2026-10-07. |
| [FrameAssist](https://github.com/Oliver-S3/frameassist) | faster-whisper `tiny`/`base`/`small`, CPU | Typing into a **streamed PC**: a paired Windows helper types the finished text there | Hold both grips to talk; builds on fuelCell's design. An optional text clean-up, off by default, sends the text (not audio) to OpenRouter with your own key, or to a server you run. The PC helper listens on your network (TCP 8763). |

Frametop, Frame Tweaks and Cuff (see Overlays) also bundle dictation as an option.

**Microphone: [Frame Mic Tuner](https://github.com/sasaken1102r/frame-mic-tuner)** (MIT, 70★,
pushed 2026-12-01). A SteamVR panel that switches echo cancellation and noise suppression per audio
output (speakers, USB-C, Bluetooth) and shows the live signal path. No telemetry, per its README. With
update checks on, it contacts GitHub daily and the author's site for an app list; both can be turned
off. SteamOS 0.5 adds Valve's own switches for echo cancellation and noise suppression (with
the Steam Client beta); the Tuner still adds the per-output choice and the signal view.

**Known bug, fix listed by Valve:** external-headphone audio that goes silent when an app opens the
mic ([SteamOS #2896](https://github.com/ValveSoftware/SteamOS/issues/2896), still open as of
2026-12-11). SteamOS 0.5 lists a fix, so update first. The community workaround,
[steam-frame-audio-fix](https://github.com/Rangermike96/steam-frame-audio-fix) (MIT), was archived on
2026-12-05: its author says the bug no longer happens on their Frame on the latest stable SteamOS. It stays
downloadable, unmaintained, if you still see the bug after updating.

## Input and remapping

**Lighthouse trackers and controllers: [QuestLHSync](https://github.com/CreoleVR/QuestLHSync)** (MIT,
329★, pushed 2026-11-01). Keeps a Lighthouse play space aligned with the Frame's own tracking by
watching base-station flashes with the headset cameras, with nothing mounted on the headset.

- *Evidence:* Frame support by @NotZoeyDev; installs without root on the Frame per its README.

**Base Station 2.0 power: [lhctl](https://github.com/PhoenixSheppy/lhctl)** (MIT, created 2026-11-25)
turns base stations on, to standby or to sleep over Bluetooth from a Base Stations tab in the SteamVR
dashboard, and can follow the headset's own sleep and wake. *Evidence:* its README, verified on its
author's hardware; no SteamOS version named.

**The 2026 Steam Controller: [Controller Utils](https://github.com/kallupx/controller-utils)** (MIT
licence file, 41★, created 2026-11-13, pushed 2026-12-17) tracks a Bluetooth-paired Steam Controller
in VR, from its IR LED seen by the headset cameras plus its motion sensors, alongside the Frame's own
controllers. It shows a model of it and lets you use Steam's UI with a laser or touchpad cursor and
type with both touchpads. *Limits, per its README:* experimental; one LED, so it drifts when the LED
is hidden; SteamOS or SteamVR updates can break it; the install asks for your password and restarts
Steam and SteamVR. The bundled Valve controller model is CC BY-NC-SA 4.0, so the whole bundle is not
for commercial use. *Evidence:* stable and beta channels tested, with
a short frame-rate and power measurement (about 0.9 W more with tracking on).

**Headset buttons: [frame-aux-shortcuts](https://github.com/sasaken1102r/frame-aux-shortcuts)** (MIT):
actions for one to five presses, a long press and taps on the headset.

**Mouse and keyboard**

- **Pick for typing on the headset: [Full Keyboard](https://github.com/TaiKeid/steam-frame-full-keyboard)**
  (MIT, 149★, pushed 2026-12-18). A full-size replacement for the built-in VR keyboard: F-keys,
  arrows, numpad, Ctrl and Alt, cut/copy/paste keys, swipe typing, emoji, 47 languages, Japanese
  input with Mozc, and dictation on the headset or through your own Whisper server. It can stay open
  over apps, type into flat games and apps Steam streams from your PC (not VR apps over Steam Link), and optionally take the place of Steam's
  keyboard. *Evidence:* installs in your home folder without root or Developer Mode, changes no
  Steam or system files, and rolls back a failed update, per its README; tested on the Frame per its
  README, no SteamOS version named.
- Frametop's room-anchored mouse pointer (see Desktop) works across the dashboard, Steam and
  overlays, and hands back to the laser when you pick up a controller.
- [frame-unboundedMouse-vibed](https://github.com/Andalu30/frame-unboundedMouse-vibed) (MIT): a mouse
  drives the laser pointer everywhere. *Limits, per its README:* experimental, runs inside SteamVR's
  server, so a bug can blank the headset until you remove it.
- [frame-jp-keyboard](https://github.com/sasaken1102r/frame-jp-keyboard) (MIT): Japanese flick input
  and kana-kanji conversion on the VR keyboard (injects into the Steam client).
- [Frame Input](https://github.com/uxandy/frame-input) (MIT): shares a keyboard and mouse plugged into
  the headset with a streamed Windows PC. *Depends on VirtualHere, which is proprietary.*

**Research and niche:** [FramePicoTracker](https://github.com/Rulez777/FramePicoTracker) (research
notes and source for PICO body trackers; *no licence file* as of 2026-12-11; our 2026-11 edition listed it as
GPL-3.0), [nso-frame-bridge](https://github.com/MichaelScottsman/nso-frame-bridge)
(Apache-2.0, Switch Online GameCube controller).

## Overlays and HUDs

**Pick: [frame-perf-overlay](https://github.com/sasaken1102r/frame-perf-overlay)** (MIT, 66★, pushed
2026-12-13). Frame rate, CPU and GPU load, temperatures, power, battery and the Steam Link link,
following your head or worn on a controller like a watch.

- *Evidence:* detailed README that is explicit about what each number does and doesn't measure; no
  telemetry beyond an update check.

**Alternatives**

- [FrameColor](https://github.com/beko-kerbecotton/framecolor) (MIT): display colour, gamma and
  presets from the dashboard, via a Vulkan layer in the compositor. No push since 2026-09-29.
- [Frame Dock](https://github.com/guix8/framedock) (MIT, created 2026-11-03, pushed 2026-11-26): a
  SteamVR overlay with a performance HUD, colour correction, a browser panel and device controls on
  your wrist, plus gaze-following sharpening. *Evidence:* its own README only.
- [Frame Studio / Frame Home](https://github.com/Toastconcern/FrameStudio) (AGPL-3.0, pushed
  2026-11-25): custom environments behind the Steam menu and loading screens, with an editor on
  PC/Mac/Linux.
- Fan control: [Fan Control for Framey](https://github.com/chaosfox26/frame-fan) (GPL-2.0) and
  [steam-frame-fan-panel](https://github.com/dhies23/steam-frame-fan-panel) (GPL-3.0). Both need
  root to install, and Fan Control says its cooling components run as root. Changing cooling
  behaviour on a headset you wear is your call; neither has independent reports yet.
- [Cuff](https://github.com/Brobert-in-aus/cuff) (MIT, 20★, created 2026-10-25, pushed 2026-11-05):
  a panel on the back of your wrist with the time, headset, controller and headphone batteries, an
  alert when the headset stops charging (a flat battery pack), quick actions (dictation, mic mute,
  passthrough, recentre, clip recording, screenshot) and plugin tabs. An optional Windows app types
  on the headset from the PC keyboard and runs dictation on the PC's GPU. No telemetry, per its
  README. *Limits:* the PC app needs SSH left on, listens on your home network (TCP 8765) and checks
  for updates daily; the plugins are Python running inside Cuff, so
  install only ones you trust.
- [Frame Comfort](https://github.com/alexandresanchograca/steam-frame-comfort) (MIT, 5★, created
  2026-11-14): a comfort aid for smooth locomotion, in local and PC-streamed games, with nothing on the
  PC. While you move with the stick, the centre of the view stays live and the edges hold still, fixed
  to your room (a frozen game snapshot, black, or a grid), after the published *Peripheral
  Teleportation* method. *Evidence:* its README and demo video; new, with few users yet.
- [petplay](https://github.com/goodpuppies/petplay) : a modular overlay system for SteamVR. It has *no
licence file*.

## Media

**Pick for local and network video: [FramePlayerX](https://github.com/remotesojourner/frameplayerx)**
(Apache-2.0, 187★, pushed 2026-12-18), a native player for flat, 180°, 360° and fisheye video in 2D or
3D, from the headset, microSD, USB or a media server (Jellyfin, Emby, Plex, SMB, WebDAV, DLNA,
DeoVR and HereSphere feeds). A fork of yellkell's
[FramePlayer](https://github.com/yellkell/frameplayer).

- *Evidence:* CI and stable/beta release channels; its README names no tested SteamOS version. Per
  its README, HEVC (8- and 10-bit) and H.264, both up to 8K, and VP9 play on the headset's hardware
  decoder, and 3D Blu-ray (H.264 MVC) in full 3D.
- *Limits:* AV1 and 4:2:2 video fall back to the CPU (its README gives the commands to convert
  them). Checks GitHub for updates at start; crash reports are sent only if you agree, after showing
  what is in them. The phone remote serves a page on your network, protected by a code; linking Plex
  signs in through Plex's servers.

**Alternative: [VideoFrameVR](https://github.com/seaweeduk/VideoFrameVR)** (GPL-3.0, 61★, created
2026-11-03), a native player built for decoding performance: per its README, 8K 60 fps HEVC with
hardware decode going straight to the GPU, and eye-tracked foveated rendering at 3780 × 3780 per eye,
120 Hz. Stereo focus follows your gaze in 3D video. Plays from the headset, SMB or a Stash media server; also
runs on Linux PCs with SteamVR. A fork of [tuxVRdome](https://github.com/tzyvkq9eoyrg/tuxVRdome).
*Limits:* days old, one maintainer; checks for updates; on a Linux PC, hardware decoding needs NVIDIA.

**Other video**

- **PC-hosted video and games in 3D:** Moonlight XR (see PC streaming) shows side-by-side and
  top-bottom 3D from the PC, and can turn 2D into 3D with a depth model.
- **Web 360° and VR180 video:** WebXR now works in the stock Chromium Flatpak (157 and later) from
  Flathub on SteamOS 0.5 (see Getting games and apps to run).
  [video2webxr](https://github.com/phit/video2webxr) (ISC), a Chromium extension, adds a VR button to
  360° and VR180 videos; its author reports it works with that Chromium on the Frame. No DRM video.
- **Any Chrome video in 3D:** [FrameDepth](https://github.com/guix8/framedepth) (GPL-3.0; ZipDepth
  model, MIT; created 2026-11-03): a Chrome extension plus a headset companion that turns the playing
  video, or the page's pictures, into stereo 3D in place, with a depth model run on the headset.
  Nothing leaves the headset, per its README. Tested on one Frame (SteamOS 0.4.5); stereo conversion
  can strain the eyes. Needs Google Chrome from Flathub and Developer Mode; while 3D is on, pages can
  tell it is installed. Not the same project as the SteamVR media viewer
  [its-ven/FrameDepth](https://github.com/its-ven/FrameDepth).
- **Jellyfin:** [JellyXR](https://github.com/Cuteminded/JellyXR) (Apache-2.0) works through SteamVR on
  PCs, but its own status table lists the Frame as "waiting for device", so standalone use is
  untested. FramePlayerX (above) also browses Jellyfin.
- **Casting the headset view to a TV:** [FrameCast](https://github.com/nickgkg/FrameCast) (MIT) casts
  to a Chromecast using the headset's hardware encoder. Tested on one setup.
- **Recording clips:** Steam's built-in game recording (its own tab in Settings, per users). Cuff (see
  Overlays) adds a button on the wrist that saves a clip of the last few seconds.
- **Another native player:** [Pixel VR Player](https://github.com/Pixelplanet/Pixel-VR-Player) (MIT,
  12★, pushed 2026-12-17): flat, 180° and 360° video in mono or 3D with hardware decode, up to three
  screens at once, SMB shares, music, pictures, YouTube and a web browser. Installs in your home folder.
  *Evidence:* its README and in-headset screenshots.
- **Phone mirroring:** [scrcpy4Frame](https://github.com/xhuytox/scrcpy4Frame) (MIT), a scrcpy wrapper.
  [PhoneCast VR](https://github.com/bangfireball/Phonecast_VR) (MIT, 50★) is an Android app plus a
  headset receiver: your phone's screen, notifications and audio over a game running on the headset,
  controlled with the laser. *Limits, per its README:* early access (0.9.0); the stream, the
  notifications and the remote control are **not encrypted**, so use it only on a private network you
  trust.
- **Consoles and other HDMI sources:** [FrameGrab](https://github.com/RxVreality/FrameGrab) (MIT, created
  2026-11-29) shows a USB HDMI capture card's picture on a big screen in the headset, with sound, at up
  to 1080p50 or 768p60 over the Frame's USB 2 port. SteamOS has no driver for USB video devices
  ([SteamOS #2859](https://github.com/ValveSoftware/SteamOS/issues/2859)), so it carries its own.
  *Evidence:* one capture card (MacroSilicon MS2130) and a Switch 2, on its author's headset; its README
  author says they are not a programmer and no experienced programmer has reviewed the code yet.
- **Streaming sites as apps:** [frame-webapps](https://github.com/breferrari/frame-webapps) (MIT,
  created 2026-11-21) puts a website in the Steam library as its own app, in Flathub Chromium with
  Widevine DRM and controller navigation, each with its own browser profile. *Evidence:* tested on
  SteamOS 0.5.10, SteamVR 2.19.4 and Chromium 158, per its README; Crunchyroll, Twitch, Kick and Xbox
  Cloud Gaming tried in the headset. *Limits:* video quality is what the site gives Linux browsers,
  often 720p for DRM services, per its README.

## Getting games and apps to run

**Valve first.** [Steam Frame Verified](https://partner.steamgames.com/doc/steamhardware/steamframe/compat)
ratings cover Steam games in standalone mode. Android apps run in Lepton, Valve's Android runtime, and
Valve's Devkit Client can install your own builds.

**Pick for Quest games and sideloading: [FramePort](https://github.com/spoopyghosty0/frameport)**
(GPL-3.0, 326★, pushed 2026-12-13). Converts and patches Quest games for the Frame (through
[OVRPort](https://github.com/Android-XR-Bridge/OVRPort) and Lepton), installs Android, Linux and
Windows apps, and adds them to your Steam library. Runs on Windows, macOS and Linux.

- *Evidence:* the most-starred tool in this area, with an active issue tracker; keeps a
  [list of tested games](https://github.com/spoopyghosty0/frameport/blob/main/docs/GAMES.md) with
  per-game recipes.
- *Limits:* Quest conversion can't fix games that check their licence through the Oculus app; PC VR
  on the headset through Proton is marked experimental; x86-64 Linux apps run through FEX, slower.
  [openxr-dispatcher-open](https://github.com/Molier/openxr-dispatcher-open) describes OVRPort's
  bundled OpenXR dispatcher as closed and offers an open replacement (MIT).

**Alternatives**

- [Frameloader](https://github.com/travelerdev/frameloader) (MIT): drag-and-drop install of APKs,
  Windows apps and Linux ARM64 builds through Valve's devkit protocol. No telemetry, per its README.
- [FrameLoad](https://github.com/Crypto90/frameload) (GPL-3.0): installs and ports Android VR games
  from inside the headset, no PC; uses FramePort for porting.
- [steam-frame-android](https://github.com/tpmullan/steam-frame-android) (GPL-3.0): everyday Android
  apps with Google Play (stock Waydroid images in rootless podman, no system changes), launched from
  the Steam library. Ships no Google software itself. Developed in a separate repository; last
  release snapshot 2026-10-05. Google sign-in means registering the device with Google as
  uncertified; Netflix and other Widevine apps don't work.
- FrameDrop, whose install buttons appear in several READMEs, is a free (donationware) sideloader.
  We found no published source (no public repository; its site links none), so it falls outside
  this guide's criteria. Those projects also
  offer plain downloads.

**Emulators in VR.** For your own game backups, on the headset:
[Azahar VR](https://github.com/simplysanatori/AzaharVR) (GPL-3.0, 21★, pushed 2026-12-17) plays 3DS
games in stereo 3D, plus DS, GBA and Game Boy games (with an experimental layer depth), with CitraVR's VR modes, natively on ARM64 (also on Quest and PC
VR). Older single-console ports: [CitraVR for Steam Frame](https://github.com/SPD13/CitraVR-steam-frame)
(GPL-3.0, 3DS), [BaijiSteamVR](https://github.com/thejerf/baijiSteamVR) (a DolphinXR fork for GameCube and
Wii, GPL-2.0-or-later per its COPYING file) and [Wiicompiled VR](https://github.com/mitch030504/Wiicompiled_VR_Frame)
(GPL-3.0); none pushed since October.

**Specific fixes**

- **WebXR in the browser:** SteamOS 0.5 (stable since 2026-12-01) enables WebXR in Chromium 157 and
  later, which the Flathub Chromium Flatpak has been since early November. In November, one beta user
  reported the WebXR samples passing in VR and AR
  ([thread](https://www.reddit.com/r/SteamFrame/comments/1xp9qwd/)) while others still saw "VR not
  found"; we have not seen a report from the stable build yet. Before 0.5.9 it needed the system
  "Flathub" source in Discover, not "Flathub (User)"
  ([comment](https://www.reddit.com/r/SteamFrame/comments/1xpe201/comment/19s8gkbm9m8zl/)); Valve's
  0.5.9 notes list a fix for user installs. On an older
  OS,
  [Chromium with WebXR](https://github.com/saphid/chromium-webxr-steam-frame) (BSD-3-Clause), a
  Chromium build whose WebXR "Enter VR" works on the Frame, is the way (tested on SteamOS 0.3.0
  per its README).
- [steam-frame-fixes](https://github.com/jareqpl/steam-frame-fixes) (MIT): patched Proton and Turnip
  for the native ARM64 World of Warcraft client.
- [ovrplugin-openxr-shim](https://github.com/daniel-lynch/ovrplugin-openxr-shim) (MIT): Meta's
  OVRPlugin API on OpenXR for VrApi-era Quest titles. Its README reports results on a Quest 2, not
  yet on the Frame.
- [steamvr-home-frame](https://github.com/Puffy288/steamvr-home-frame) (MIT for its own code;
  downloaded Valve components keep their own terms): SteamVR Home on the headset, "a fun experiment"
  per its README.
- The audio and wireless-adapter fixes are under Voice and PC streaming.

## Tooling

**Headset manager: [Frame Control](https://github.com/saphid/frame-control)** (MIT, 206★, pushed
2026-12-17). Manage the headset from macOS, Windows, Linux or a build-it-yourself iPhone app, over SSH:
live view, installs,
files, text, battery and status.

- *Evidence:* publishes a
  [support matrix](https://github.com/saphid/frame-control/blob/main/docs/current-support-matrix.md)
  that separates features tested on a real Frame from those checked only in a VM or by automated
  tests; already documents the SteamOS 0.5.6 beta's connection changes.
- *Alternatives:* [Frame Connect](https://github.com/DevctioN/FrameConnect) (MIT, Windows only);
  [FrameMate](https://github.com/nailuj05/framemate) (GPL-3.0, 186★) for a phone companion with
  mirroring and notifications.

**Tweaks and configuration**

- [Frame Tweaks](https://github.com/AstronautCheetah/frame-tweaks) (MIT): a checklist of desktop-mode
  fixes and add-ons, each removable. Tested on SteamOS 0.4.5 on one headset; no telemetry, per its
  README.
- [steam-frame-nix](https://github.com/lhns/steam-frame-nix) (Apache-2.0): Nix Home Manager modules,
  for people who want the whole setup declarative. It lists every change it makes outside Nix and
  has a cleanup command that removes them.

**Per-app rendering: [xr-tweak](https://github.com/frame-commons/xr-tweak)** (MIT, new 2026-11-15;
**maintained by this org's admin**). An OpenXR layer for the headset's native OpenXR apps: per-app
render resolution, AMD's RCAS sharpening, and the foveation level for apps that use
`XR_FB_foveation`, set from a small CLI. Installs in your home folder, no root.

- *Evidence:* its own README and tests only. The tests run the real OpenXR loader against a stand-in
  runtime with no headset; on a Frame, resolution, sharpening and the foveation level were checked in
  one test scene, and sharpening was judged worn by one viewer. Sharpening costs about 2.3 ms of GPU
  time per frame at the default resolution, enough to drop an app that only just makes 90 fps to
  half rate.
- *Limits:* no effect on apps that leave foveation to Valve's own layer (that is the per-game
  Foveated Rendering checkbox in Steam); no OpenGL apps; PC-streamed games are untouched (they render
  on the PC). For those, [OpenXR Toolkit](https://github.com/mbucchia/OpenXR-Toolkit) and
  [vrperfkit](https://github.com/fholger/vrperfkit) on Windows are the older equivalents.

**Plugin loader: [Framey](https://github.com/chaosfox26/framey)** (GPL-2.0), a Decky-style loader with
a panel in Steam's bottom bar, installed by the [Framey App](https://github.com/chaosfox26/framey-app).
Tested on SteamOS 0.4.5 beta; its README notes a Steam update can break it. Its first plugin is fan
control.

**Keeping apps updated:** [Frametanium](https://github.com/Cogential/frametanium) installs and updates
Frame apps from GitHub releases and discovers new ones. *No licence file.*

**Development**

- **Valve's Steam Runtime 4 arm64 SDK** is public (container image
  `registry.gitlab.steamos.cloud/steamrt/steamrt4/sdk/arm64`, sysroot tarballs on
  [repo.steampowered.com](https://repo.steampowered.com/steamrt4/images/latest-public-stable/)).
  WiVRn's CI builds its Frame client in it, which makes it a working reference.
- Valve's [frame-developer-tools](https://gitlab.steamos.cloud/frame-public/frame-developer-tools)
  (perfetto, gpuvis, gfxreconstruct and gamescope helpers) and the
  [debugging guide](https://partner.steamgames.com/doc/steamhardware/steamframe/debugging).
- [steam-frame-harness](https://github.com/JonahSimon/steam-frame-harness) (MIT): drives a PC-streamed
  Frame with nobody wearing it, for automated game testing. New (2026-10-31); patches SteamVR internals,
  so expect breakage on updates.
- [frame-commons/catalog](https://github.com/frame-commons/catalog) (**maintained by this org's
  admin**): the catalog data as `catalog.json` for installers and launchers to read, and the
  `steam-frame.yml` manifest checker.

## Hardware

**Open hardware is early:** a printable mount, a camera-module scan, and some PCB designs still in
progress.

- [steam-frame-pd100-mount](https://github.com/DeeJanuz/steam-frame-pd100-mount) (MIT): 3D-printable
  mounts for a BoboVR PD100 battery dock on the rear pod.
- [Frame Workshop](https://github.com/Nieko27/Frame-Workshop) (CERN-OHL-S-2.0, 110★): open designs
  in progress, such as a face tracker and a general-purpose radio dongle. Its README marks them R&D
  or work in progress.
- [3dscan-ArcturusCamera](https://github.com/ravngr/3dscan-ArcturusCamera) (CC-BY-SA-4.0): a 3D scan
  of the Arcturus colour camera module, useful for designing around it.

[awesome-steam-frame](https://github.com/kosantosbik/awesome-steam-frame) covers commercial
accessories and hardware more widely.

## Gaps

Areas where we found no good open answer, in case you are looking for something to build:

- A hand tracker that runs on the Frame at a CPU cost people will accept.
- A record of which community tools still work after each headset update. [COMPAT.md](COMPAT.md) is
  meant to be that, and it fills only as projects add `tested:` records.
- Independent test reports for anything Mac-hosted.

---

Part of [frame-commons](https://github.com/frame-commons). Not affiliated with Valve. "Steam" and
"Valve" are Valve's trademarks. This guide is CC0, like the catalog data: copy it into anything.
