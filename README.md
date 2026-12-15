<p align="center">
  <img src="assets/logo.png" alt="ShkarpetTube" width="120">
</p>

<h1 align="center">ShkarpetTube</h1>

<p align="center">
  A native YouTube client for Windows, written in Rust.<br>
  No browser, no ads, no tracking. SponsorBlock, DeArrow and Return YouTube Dislike built in.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/platform-Windows%2010%2F11%20x64-0078D6" alt="Windows 10/11 x64">
  <img src="https://img.shields.io/github/v/release/NosochekShkarpetkovych/RustTube?include_prereleases&sort=semver&label=release" alt="Latest release">
  <a href="https://github.com/NosochekShkarpetkovych/RustTube/releases"><img src="https://img.shields.io/github/downloads/NosochekShkarpetkovych/RustTube/total?label=downloads&color=FF0033&cacheSeconds=3600" alt="Total downloads"></a>
  <img src="https://img.shields.io/badge/built%20with-Rust-B7410E" alt="Rust">
  <img src="https://img.shields.io/badge/license-MIT-green" alt="MIT license">
</p>

<p align="center">
  <img src="docs/screenshots/home.png" alt="Home feed" width="900">
</p>

> **A personal fan fork.** ShkarpetTube is a fan fork of a fork, made for one person's own use.
> It started from [amitskr/RustTube](https://github.com/amitskr/RustTube), which is a fork of
> [Stream-Tube-Desktop](https://github.com/Avaneesh-Inamdar/Stream-Tube-Desktop) by Avaneesh Inamdar.
> The changes below were made with the help of AI. This is the final build: it isn't actively
> maintained and comes with no support. If you want a project that is still being developed,
> use one of the two originals.

## Why

The original project was written to watch YouTube on the desktop without keeping a browser tab
open, and without ads, autoplaying junk and sponsor reads, and without a heavy Electron app.
ShkarpetTube keeps that idea: it is a single native app, the UI is drawn on the GPU with
[GPUI](https://github.com/zed-industries/zed/tree/main/crates/gpui), and video goes through
libmpv, so it starts fast and scrolls smoothly even with big feeds. This fork exists because
I wanted a few extra things for myself.

## What's different from the originals

- **Its own name and look**: ShkarpetTube, with its own logo, wordmark and app icon, and a choice of logo style in the settings (the new one, the old one, the Rust one, or none).
- **StopRU**: hides Russian-language videos, recognised by the letters ы, ъ, э and ё in the title or channel name (Bulgarian and Belarusian use some of them too, so those can be caught by mistake). It can also send YouTube "Not interested" or "Don't recommend channel" for them, a few seconds apart.
- **Like + comment button** under videos: likes the video and posts a comment picked from your own comment groups (*Settings → Comments*). Groups can be enabled or disabled, folded in settings, and used directly from the button's menu. A video gets at most one comment from the app; comments are sent immediately when allowed, with a 20-second minimum gap between sends. There is no batch mode.
- **Home feed cache**: the last Home recommendations are reused on startup when they are less than 45 minutes old. F5 and the refresh button still request a fresh feed.
- **Large playlist memory use**: playlist rows are virtualized, starting with 30 rows and expanding as you scroll, up to 100 rendered rows at a time. Rows outside that window are released as you move through the playlist.
- **Volume control**: the mouse wheel adjusts the volume when the pointer is over the music-player volume slider.
- **Updates only from this repository's releases**: the in-app updater ignores release files from any other repository, including the originals.

### Recent fixes and improvements

The latest Windows-focused update addresses **7 reported problem areas**:

- **Video statistics**: improved parsing of view counts and channel subscriber counts, so they can appear wherever YouTube provides them.
- **Live chat**: clearer chat filters (*Top chat* / *All messages*) and improved chat handling. Reading chat is supported; sending messages requires signing in to YouTube. Moderator tools are not included.
- **Channel avatars**: failed image requests can retry, helping avatars recover from temporary network errors instead of staying blank.
- **Playlist artwork**: corrected thumbnail sizing and cropping to prevent the preview from appearing pushed down with an unwanted black strip.
- **Watch history**: a video is considered watched based on playback progress, not merely because it appeared in history. The watched threshold is 90%.
- **Clear watched items**: improved the layout of the history action, and partial watches are no longer treated as completed views.
- **Ukrainian wording**: replaced confusing translations such as “короткі” with the familiar product name **Shorts**.

### Interface customization

ShkarpetTube also adds controls for a cleaner, more personal window layout:

- Choose whether to show the top toolbar settings control, the sidebar settings entry, or both.
- Show or hide the **+** (new tab), Back/Forward arrows, refresh and download buttons in the top bar.
- When toolbar controls are hidden, the video search / YouTube link field expands to use the freed space, while keeping a sensible maximum width instead of stretching across the entire bar.
- Toolbar elements appear and disappear with smooth animations in both directions.
- Optionally enable window dragging from the left sidebar strip, similar to Zen Browser. By default, toolbar buttons remain normal buttons; when the setting is enabled, dragging from that area can move the app window even if the pointer starts over a control. With the setting off, use an empty draggable area as usual.
- The account section in the left sidebar uses **“Ви”** instead of **“Ти”**.

These descriptions document the intended app behaviour. Live-chat sending still depends on YouTube sign-in and the request being accepted by YouTube; moderator tools are not part of this update.

Everything else below comes from the originals.

## What it does

**No ads, anywhere**
- No pre-roll, mid-roll or overlay ads: the app plays the video stream directly, so YouTube's ads are never loaded
- No promoted videos, banners or sponsored cards in Home, search or Shorts
- Sponsor reads inside videos are skipped too, with SponsorBlock (below)
- Nothing to install or keep updated: it isn't an ad blocker that YouTube can break, ads simply aren't part of how the app plays video

**Watching**
- Home, Shorts, Subscriptions, Explore categories, channels (including their courses and shows), and playlists
- Search with filters, suggestions, recent searches and more results as you scroll
- A personal Home without an account: "For you" recommends videos related to what you've watched and searched in the app, mixed with new uploads from your subscriptions. Signed in, Home is your own YouTube Home feed
- A *Recently uploaded* chip on Home, like youtube.com's: videos from your Home feed and subscriptions uploaded in the last two weeks, newest first
- Hover a video title in a grid or list to read the full title
- Ctrl+click a link, or middle-click a video or a sidebar item, to open it in a background tab. A video's menu also has *Open in new tab*. Switch with Ctrl+Tab, Ctrl+1…9 or a click. Ctrl+T or the + button in the top bar opens a new tab. Ctrl+W or a middle click on the tab closes it.
- Back and Forward buttons in the top bar, and your mouse's back and forward buttons work too
- Videos made for kids (YouTube Kids) play and download like any other video
- Old video annotations are back: notes, speech bubbles and clickable links from YouTube's annotation archive, drawn over the video where they used to be (turn them off in *Settings → Premium features* or from the player's gear menu)
- Arabic, Hebrew and other right-to-left text is shown in the right order
- Shorts follow your account's recommendations when you're signed in, or start from the Shorts you watched last
- Download the current Short from the vertical player's download button
- libmpv player with hardware decoding, codec preference (AV1, VP9 or H.264), 360p up to 4K, enhanced bitrate, speed control (remembered per channel if you want), captions you can style (font, colour, opacity, background and edge, with a live preview), chapters and seek-bar preview thumbnails
- A chapters panel beside the player, like youtube.com: click the chapter name in the player bar (or *View all* under the description) to list every chapter with its thumbnail, follow the one playing, and jump to any of them
- Timestamps in descriptions and comments seek the video and bring the player back into view
- Resumes where you left off, remembers your last quality, autoplays the next video or loops, and plays whole playlists as a queue
- Turn on *Original video titles* in Settings to show the creator's title when opening a video.
- Hover over the video to step through available resolutions or adjust playback speed in 0.5× increments. Click the speed to reset it to 1×.
- The picture-in-picture button opens the draggable in-app miniplayer or a floating window above other apps. Choose the mode in *Settings → Player*. Theater mode and fullscreen are also available, and the app remembers your theater setting.
- Keeps playing when minimized, or pauses and resumes when you come back. On Windows, active video playback keeps the display awake.
- Windows media controls can pause playback, resume it and move through the video queue.
- Music: signed in, *Explore → Music* shows YouTube's music picks for your account, and each song plays on as its mix. Music mode, offered when a mix starts or from the player's note button, works like YouTube Music: a player bar along the bottom of every page and a *Now playing* view with the cover art or the video beside what plays next. The player bar has a volume slider, and the mouse wheel over the bar changes the volume.
- On Windows, *Settings → General → Minimize to tray* keeps ShkarpetTube in the notification area when you minimize or close the window. Use the tray icon to reopen or quit the app.
- Start *Cast over LAN* in Settings and open the temporary link on a phone on the same trusted network. If the desktop has more than one local address, choose the one on your phone's network. Paste a YouTube video link to play it on the desktop.
- Turn on *Independent tab playback* and restart ShkarpetTube to play up to three tabs at once. Each tab keeps its own queue. Background tabs play audio, and a tab with a floating picture-in-picture window keeps showing video there.
- Live streams with live chat (Top chat or every message), and chatting when signed in
- Shorts in a vertical player that moves to the next one by itself, or open them in the regular player. Shorts comments work like a video's: replies open as threads, and you can like, reply and post comments there too
- Hold Space or press and hold the main video to play at 2x
- Press `+` / `-` or `>` / `<` to move to the next or previous 0.25x playback speed step
- Hover previews: rest the pointer on a thumbnail and it plays inside it, muted, with a seek bar to skip around
- Most replayed graph with "jump ahead", ambient glow around the player (on or off from the player's gear menu), force original audio instead of auto-dubbing
- Aspect ratio controls for ultrawide screens, like the Ultrawidify extension: *Auto* finds a film's black bars and crops them away so it fills a 21:9 or 32:9 monitor, or pick 21:9, 18:9 or 32:9, *Zoom to fill* or *Stretch*. Choose it from the player's gear menu or *Settings → Player*, or press *Z* to cycle
- A screenshot button in the player bar
- Step one frame at a time with `,` or `.` while paused, or with Previous frame and Next frame in the player's right-click menu
- Comments sorted by Top, Timed or Newest. *Timed* works like youtube.com: comments that mention a moment of the video appear as playback reaches it
- Comments show animated GIFs, stickers and channel emojis, and replies are drawn as threads, with answers to a reply nested under it. Long comments and channel descriptions are shortened with *Read more* / *Show more*
- Post comments and replies, and like comments, under videos and in Shorts. This uses a connected browser session: the *Connect to post comments* button in the comments sets one up
- Keyboard shortcuts for playback, seek, volume, captions, fullscreen, theater, picture-in-picture and the queue. Z changes the aspect ratio and Ctrl+←/→ changes chapters. Playback letter keys also work with the Russian layout.
- Shortcuts show what they did inside the video, like on youtube.com: a play or pause icon, the seconds skipped, the volume or the new playback speed
- "Open in external player" with no setup: it uses VLC or mpv if one is installed, otherwise your default video player, and continues from where you were
- Right-click the video for loop, copy link (optionally at the current time), screenshot and **Stats for nerds**: resolution, codecs, dropped frames, hardware decoding, bitrate, buffer health and connection speed, updated live (also *Shift+I*)

**Saves data**
- Audio only mode fetches just the audio stream, so podcasts, music and talks use a fraction of the data
- Pick a lower default quality, and turn off hover previews or seek-bar thumbnails if you're on a metered connection

**Premium features, free**
- No ads, background play, picture-in-picture, downloads, jump ahead and enhanced bitrate all work without YouTube Premium and without signing in

**Less noise**
- SponsorBlock with per-category behaviour: skip automatically, ask, only mark it on the seek bar, or ignore. Segments show on the seek bar in their category's colour, and hovering the seek bar names the segment under the pointer
- Use your own SponsorBlock private ID and see your contribution stats (segments, skips by others, time saved)
- DeArrow titles and thumbnails, so you see what a video is actually about
- Return YouTube Dislike counts
- Hide Shorts, live streams, premieres, members-only videos, watched videos, comments, related videos, description, chapters, channel avatars, view counts and Explore
- Block channels or keywords from every feed, and bring over the channels you blocked in FreeTube (*Settings → Content filters*)

**Your data stays yours**
- Subscriptions can live locally. The feed is built by fetching each channel directly, no account needed
- Sign in with your Google account to get your own Home feed, subscriptions, playlists, likes and subscribe button. ShkarpetTube opens youtube.com/activate in your default browser with the sign-in code already filled in, so you only pick your account and allow access. ShkarpetTube imports your YouTube watch history and recent searches automatically after sign-in
- Sign in to YouTube to open Watch later, Liked videos and any account Favorites playlist from the sidebar. The local playlists are available in Library.
- Signed in, a video that asks to confirm you're not a bot, or an age-restricted one, plays through YouTube's TV client as your account. Other videos start through the faster default client, and your views still reach the account. The JavaScript puzzles in YouTube's stream URLs are solved with the scripts from [yt-dlp/ejs](https://github.com/yt-dlp/ejs) in a built-in QuickJS engine, or in [Deno](https://deno.com) or [Node.js](https://nodejs.org) when one is installed, which is a few times faster
- Videos you watch in ShkarpetTube and the positions you stop at go back to your YouTube account through the same sign-in, so other devices resume where you left off. If you prefer, connect a browser session instead under *Settings → General → YouTube watch history*: sign in with a fresh browser profile (Chrome, Edge, Brave or Chromium) that is deleted afterwards, or load a `cookies.txt` file
- Your YouTube watch history refreshes in the background and when you return to ShkarpetTube
- History, watch later, favourites and playlists are stored in a local SQLite database, and you can pause or clear history at any time
- Import from YouTube Takeout, NewPipe, FreeTube or OPML. Export to NewPipe JSON, YouTube CSV, OPML or a full backup

**Downloads**
- Download video or audio in any quality through yt-dlp, with SponsorBlock chapters, from a download manager with progress
- Pick *MP4 (H.264 + AAC, 1080p)* in the Download menu, or as the default in *Settings → Downloads*, for files that TVs and older players can open
- Save a transcript as plain text (.txt) or timestamped subtitles (.srt) from the Download menu. A single caption track downloads immediately. If several tracks are available, choose the language; automatically generated tracks are labeled in the picker.
- Without yt-dlp it falls back to the built-in downloader (360p/720p or audio)
- yt-dlp and FFmpeg can be fetched from inside the app, on Windows and Linux (*Settings → Downloads*), with a progress bar, so nothing has to be installed by hand

**Open from the browser**
- The [Stream Tube userscript](userscript/stream-tube.user.js) adds an *Open in Stream Tube* button to youtube.com (or press Alt+S). The video continues in the app from where you were. Install it with Tampermonkey or Violentmonkey; it can also send every video to the app by itself
- `streamtube://open?url=<YouTube link>` links open the app, which is set up when you install it (or the first time the portable build runs)

**Network**
- A proxy setting (HTTP or SOCKS) that covers browsing, playback, thumbnails, downloads and sign-in
- On Linux, a choice of Wayland or X11, with an automatic switch to X11 if a Wayland window never shows up (ChromeOS)
- IPv4-only mode applies to new requests as soon as you change it. You can also choose a playback client (TV, visionOS, Android VR or yt-dlp).

**Looks the way you like**
- Dark, light or follow system (macOS / Windows / Linux)
- Seven accent colours used across the app, and the app icon changes colour to match, on the taskbar and on your desktop shortcuts too
- Interface scaling, density, thumbnail corner style, grid columns, start page, language and region
- English, Arabic, Azerbaijani, French, German, Japanese, Kazakh, Russian, Spanish (Latin America), Turkish, Ukrainian, Vietnamese, Simplified Chinese and Traditional Chinese in *Settings → General → App language*. YouTube has a separate language setting.
- Smooth page, dialog and menu transitions, and mouse-wheel scrolling that glides instead of jumping
- Scrollbars you can drag (shown on hover, or always), and pages scroll from the keyboard too: Page Up/Down, Home/End, the arrow keys and Space
- Fits narrow windows like youtube.com: the sidebar shrinks to icons and then opens as a slide-over menu, and Home's category chips scroll sideways with arrow buttons. The sidebar remembers whether you left it open

**Keeps itself up to date**
- Checks for new releases at startup and installs them in one click, and can update yt-dlp for you. Every download is checked against its SHA-256 before it is used

## Performance

ShkarpetTube versus youtube.com in Microsoft Edge (clean profile, no extensions) on
the same PC, playing the same video. Numbers are the working set of
every process involved, after browsing a few pages.

| | youtube.com in Edge | ShkarpetTube |
|---|---|---|
| Processes | 11–12 | 1 |
| RAM, idle on Home | 1,073 MB | **~405 MB** |
| RAM, playing a video | 1,203 MB | **~565 MB** |

ShkarpetTube uses less than half the RAM of the browser, and it stays flat as you
browse: thumbnails are kept at the size they're drawn and the ones you've scrolled
past are freed. While playing, part of the memory is a read-ahead buffer that keeps
seeking instant. Turn on *Settings → Player → Hardware decoding* to decode video on
the GPU like the browser does. Results depend on the video, resolution and hardware. The numbers were measured by the author of the upstream fork on their own build and have not been re-measured for ShkarpetTube.
## Screenshots

<table>
  <tr>
    <td><img src="docs/screenshots/live.png" alt="Live stream with live chat"></td>
    <td><img src="docs/screenshots/search.png" alt="Search results"></td>
  </tr>
  <tr>
    <td align="center">Live streams with chat</td>
    <td align="center">Search</td>
  </tr>
  <tr>
    <td><img src="docs/screenshots/settings.png" alt="General settings"></td>
    <td><img src="docs/screenshots/sponsorblock.png" alt="SponsorBlock settings"></td>
  </tr>
  <tr>
    <td align="center">Settings</td>
    <td align="center">SponsorBlock and DeArrow</td>
  </tr>
  <tr>
    <td colspan="2" align="center"><img src="docs/screenshots/stats.png" alt="Stats for nerds" width="60%"><br>Stats for nerds</td>
  </tr>
</table>

## Install

ShkarpetTube publishes **Windows 10/11 (64-bit) builds only**. Download the installer or
portable ZIP from the [Releases page](https://github.com/NosochekShkarpetkovych/RustTube/releases).
This is a final personal build, so there may be no future updates.

**Windows installer**: run `RustTube-<version>-setup.exe`. It installs for your user only
and creates the usual Start menu shortcut. The application name shown in Windows is
ShkarpetTube.

**Windows portable**: extract `RustTube-<version>-windows-x64.zip` and run `rusttube.exe`
from the extracted folder. Keep `libmpv-2.dll` beside the executable and leave the bundled
`vulkan` folder in place. The portable package includes the files needed to run without
installing the application. The package's `streamtube.portable` marker lets the in-app
updater recognize the portable installation. By default, user data remains in
`%APPDATA%\RustTube`; to store it beside the executable instead, create an empty
`portable.txt` next to `rusttube.exe`. The app will then use a `Data` folder there.

The macOS and Linux build workflows are not run by this personal fork. Users of those
platforms should visit the upstream projects for their current builds and support:
[amitskr/RustTube](https://github.com/amitskr/RustTube) and
[Stream-Tube-Desktop](https://github.com/Avaneesh-Inamdar/Stream-Tube-Desktop).
This fork's Windows changes have not been tested on macOS or Linux.

### Verifying a download

The Windows release is built by the public [Release workflow](.github/workflows/release.yml)
on GitHub Actions. Each release includes `SHA256SUMS.txt` with checksums for the published
files. The workflow also attempts to attach build provenance attestations. You can verify
checksums with a SHA-256 utility before running a download.

## Stream Tube for Android

> The Android app in this repository is carried over unchanged from Stream Tube. ShkarpetTube doesn't publish Android builds, and the app's own updater checks the original project's releases, not this repository's.

The `Android/StreamTube-Android/` directory contains the native Android app (version `1.2.0`, Android 8.0+ / API 26+), built with **Kotlin**, **Jetpack Compose (Material 3 + Material You)**, **Media3 (ExoPlayer)**, **Room**, and **NewPipeExtractor**. Download the signed **`StreamTube-Android-1.2.0.apk`** from the [Releases](https://github.com/Avaneesh-Inamdar/Stream-Tube-Desktop/releases) page.

<p align="center">
  <img src="docs/screenshots/android.png" alt="Stream Tube Android — Watch Player" width="260" />
  <img src="docs/screenshots/android-comments.png" alt="Stream Tube Android — Comments" width="260" />
  <img src="docs/screenshots/android-channel.png" alt="Stream Tube Android — Channel & Mini-Player" width="260" />
</p>

**Android features**
- **A Home that follows you**: built from what you watch and search for (in the app and, when signed in, on your Google account), mixed with your account's own recommendations and new uploads from your subscriptions. Pull to refresh for a fresh pick, and it keeps loading as you scroll
- **Live chat**: read a stream's Top chat or every message as it arrives, and chat when signed in
- **A player like YouTube's**: autoplay switch and captions button at the top, end screen cards, an "Up next" countdown, like / dislike / comments / save / share under the fullscreen seek bar, chapters and comments beside the video, and swipe up in fullscreen for more videos
- **Account sync**: signing in brings in your subscriptions, watch history and search history; pull down on the **You** tab to sync again
- **Navigation like YouTube's**: tap the current tab to jump to the top (again to refresh), tap it from a sub-page to go back to its main page; swipe the comments, description, chapters and queue panels down to close them
- **Ad-free playback**: DASH/HLS/progressive streams up to 4K, codec selection (AV1, VP9, H.264), audio-only mode, playback speed (with per-channel memory), chapters, seek-bar preview thumbnails, customizable captions, and `FLAG_KEEP_SCREEN_ON` during video, mini-player, and PiP playback
- **Smooth mini-player, PiP & background controls**: draggable YouTube-style mini-player, Picture-in-Picture with source-rect transitions, lock-screen / system-tray `MediaSessionService` controls, and automatic video-track suspension in the background to save battery
- **Gestures**: double-tap to seek, press-and-hold for 2x speed, swipe for brightness/volume, and swipe down to exit fullscreen
- **Shorts**: dedicated vertical Shorts player with interactive seekbar, hold-for-2x speed, half-to-full comments sheet, clickable channel navigation, and auto-advance
- **Comments**: sort by **Top**, **Timed**, or **Newest**, expandable reply threads, and a **Reply** option in the comment menu
- **SponsorBlock, Return YouTube Dislike & DeArrow**: full per-category SponsorBlock skipping, RYD dislike counts, and DeArrow community titles/thumbnails
- **Offline downloads**: background downloads via WorkManager (MP4 or M4A audio) to app storage or `Download/Stream Tube`
- **Your data stays local**: Room SQLite database for subscriptions, watch history, search history, and playlists; import/export via Google Takeout CSV, NewPipe JSON, FreeTube, OPML, or full JSON backup
- **Privacy, security & in-app updater**: HTTPS-only (`usesCleartextTraffic="false"` with system CA trust only), optional IPv4-only / HTTP / SOCKS5 proxy, Android Keystore-backed token storage, and an **in-app APK updater** that checks GitHub Releases on startup (or manually in *Settings → About*), verifies SHA-256 checksums, launches Android's native installer, and optionally deletes the downloaded APK afterwards

## Building

This personal fork's release workflow builds Windows 10/11 (x64) only. The build requires
[Rust](https://rustup.rs) and the Windows dependencies configured in
[`.github/workflows/windows.yml`](.github/workflows/windows.yml). To build the application
binary locally:

```powershell
cargo build --release --locked
```

To build the installer, install [Inno Setup 6](https://jrsoftware.org/isinfo.php) and run
the packaging workflow or use the same packaging steps from
[`.github/workflows/windows.yml`](.github/workflows/windows.yml). The portable ZIP also
needs the bundled libmpv and Vulkan loader files, so the GitHub Actions release workflow
is the recommended way to produce complete downloads.

## Where things are stored

On Windows, settings, history and subscriptions are stored in `%APPDATA%\RustTube\`
(`rusttube.db` and `settings.json`). The quick-comment groups are stored in the `kv`
settings table inside `rusttube.db` under the `quick_comments` key. They are local to the
Windows user and are not included in the release download.

To keep data beside the portable executable, create an empty `portable.txt` next to
`rusttube.exe`; the app will then use a `Data` folder beside it. The release ZIP also
contains `streamtube.portable`, which is used by the updater to recognize the portable
installation. `RUSTTUBE_DATA_DIR` (or the legacy `STREAMTUBE_DATA_DIR`) overrides the
default location. Existing StreamTube or Ferrotube data is migrated on first launch when found.

## Project layout

```
src/
  api/       Innertube client, stream extraction, sign-in, SponsorBlock/DeArrow/RYD
  player/    libmpv binding, playback controller, player UI, local stream proxy
  ui/        app shell, pages (home, watch, shorts, settings, ...), cards, PiP window
  i18n/      interface translations, one JSON file per language in locales/
  feed.rs    local subscription feed
  import.rs  Takeout / NewPipe / FreeTube / OPML import
  store.rs   SQLite storage
```

## Known issues

- YouTube sometimes answers with "Sign in to confirm you're not a bot". Signing in
  inside the app avoids it; otherwise updating yt-dlp usually fixes it.
- Windows 10/11 x64 is the only platform built for this final personal fork. macOS and Linux packages are not published or tested here; use the upstream projects linked under Credits instead.

## Contributing

This fork is a final build and isn't maintained, so issues and pull requests will probably
go unanswered. You are welcome to fork it and change whatever you like (the license allows
it). See [CONTRIBUTING.md](CONTRIBUTING.md) and [Building](#building) for how to build it.
For a version that is still developed, see the originals linked under Credits.

## Credits

ShkarpetTube is a fork of [amitskr/RustTube](https://github.com/amitskr/RustTube), which is itself a fork of
[Stream-Tube-Desktop](https://github.com/Avaneesh-Inamdar/Stream-Tube-Desktop) by Avaneesh Inamdar.
Most of the code comes from their work, and this fork keeps the same MIT license. Thank you to both of them.

ShkarpetTube also leans on a lot of other people's work:
[mpv](https://mpv.io), [yt-dlp](https://github.com/yt-dlp/yt-dlp),
[SponsorBlock](https://sponsor.ajay.app), [DeArrow](https://dearrow.ajay.app),
[Return YouTube Dislike](https://returnyoutubedislike.com),
[GPUI](https://www.gpui.rs), [FFmpeg](https://ffmpeg.org) and the annotation archive saved by
[Archive Team](https://wiki.archiveteam.org/index.php/YouTube/Annotations).

Thanks also to everyone who has sent fixes and features; each release's notes name
who did what, and the full list is on the [contributors page](https://github.com/Avaneesh-Inamdar/Stream-Tube-Desktop/graphs/contributors).

It's an independent project and isn't affiliated with or endorsed by YouTube or Google.

## License

[MIT](LICENSE)
