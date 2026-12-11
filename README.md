# Engincan Kelemci — Upstate Interactive

<div align="center">
  <img src="assets/banner.svg" width="100%" alt="Upstate Interactive banner: the studio mark, the wordmark UPSTATE INTERACTIVE, and the line solo game developer and full-stack engineer in Istanbul">
</div>

**Built solo, shipped whole.** One person, one pipeline: three playable games, three developer CLIs
and the CI that keeps them honest. Everything below is a repository you can clone, run and argue with.

<div align="center">
  <a href="https://github.com/engincanklmci/cafe-rush"><img src="assets/badges/license-mit.svg" alt="License: MIT"></a>
  <a href="https://github.com/engincanklmci/gitfit"><img src="assets/badges/dependencies-0.svg" alt="Zero dependencies"></a>
  <a href="https://github.com/engincanklmci/cafe-rush"><img src="assets/badges/build-step-none.svg" alt="No build step"></a>
  <a href="https://github.com/engincanklmci/aura-daily-flow"><img src="assets/badges/network-offline-first.svg" alt="Offline first"></a>
  <a href="https://github.com/engincanklmci/cafe-rush"><img src="assets/badges/languages-en-tr.svg" alt="Interface languages English and Turkish"></a>
  <a href="https://engincanklmci.github.io"><img src="assets/badges/location-istanbul-tr.svg" alt="Based in Istanbul, Turkey"></a>
  <a href="https://github.com/engincanklmci/gitfit/releases"><img src="assets/badges/releases-shipped.svg" alt="Tagged releases"></a>
  <a href="https://github.com/engincanklmci/engincanklmci/actions"><img src="assets/badges/ci-everypush.svg" alt="CI on every push"></a>
</div>

> **Türkçe:** Oyun ve uygulama geliştiriyorum. Prototipten yayına kadar tüm hattı kendim
> kuruyorum — Godot/Unity tarafında oyun, web tarafında React/TypeScript, otomasyonda Python ve
> Node. Grafiklerin tamamı bu deponun kendi Actions iş akışında üretilir; dış rozet servisi
> kullanılmaz.

**Start here** — [play KEYRING in your browser](https://engincanklmci.github.io/keyring/) ·
[play LAMPLIGHT in your browser](https://engincanklmci.github.io/lamplight/) ·
[play Cafe Rush in your browser](https://engincanklmci.github.io/cafe-rush/) ·
[browse the bilingual portfolio](https://engincanklmci.github.io) ·
[run gitfit on your own profile](https://github.com/engincanklmci/gitfit)

---

## Featured

Thirteen repositories are public; ten are listed here, and only the ones that do something when
you run them. Four open in a browser right now; three are command-line tools you can paste into
your own CI.

### 🎹 KEYRING — the newest

<div align="center">
  <a href="https://engincanklmci.github.io/keyring/">
    <img src="https://raw.githubusercontent.com/engincanklmci/keyring/main/docs/play.png" width="760" alt="KEYRING gameplay: four concentric lanes of note pills travelling a dark ring toward a strike mark at the bottom, with score, combo and bar counters above">
  </a>
</div>

A piano you play by tapping a ring. Four registers orbit one strike mark; a tap where a key crosses
it plays that note, so **the music you hear is the music you are playing**. Six original pieces are
composed at load from fixed seeds — no MIDI, no audio files, no note tables — and the piano itself is
synthesised on `AudioContext` with string resonance and a shared reverb tail.

Three misses collapse a piece, and every 100 clean keys opens an encore that doubles the score. Eight
ranks from `Sight-reader` to `Kapellmeister` are tuned against measured clean runs, and the hall of
fame is a nickname board: one name, stored on the device, no account and no server.

```bash
curl -O https://raw.githubusercontent.com/engincanklmci/keyring/main/index.html && open index.html
```

The release pass is a headless-Chrome harness, not a vibe check: five viewports, a bot that strikes
every key of all six pieces at its exact beat, 44 px tap-target floor, computed contrast per theme,
and the rank ladder mapped back onto the scores the bot actually reached.

[▶ Play the live demo](https://engincanklmci.github.io/keyring/) ·
[source](https://github.com/engincanklmci/keyring) ·
[CHANGELOG](https://github.com/engincanklmci/keyring/blob/main/CHANGELOG.md)

### 🔥 LAMPLIGHT — the one-button original

<div align="center">
  <a href="https://engincanklmci.github.io/lamplight/">
    <img src="https://raw.githubusercontent.com/engincanklmci/lamplight/main/docs/preview.png" width="760" alt="LAMPLIGHT gameplay: a ring of ten lamps around a dark field, a flare travelling it, the centre reading 3 633 warmth, combo x53, ring 6">
  </a>
</div>

One button again, opposite feel. A flare travels a ring of unlit lamps; you press while it is
passing the lamp that is primed. Light the whole ring and it grows — and the warmth you are
collecting **is** the timer, so every good press buys the run a little more life. Five flawless
combo thresholds escalate into screen flash, shake, particle burst and an extra audio layer, and
warmth buys one of six named titles — Matchstick to Sunkeeper — kept in a ten-run hall of fame that
stays on the device and says so.

The reason it exists is the constraint: it was built for the
[AI Browser Game Jam 6](https://itch.io/jam/ai-jam-6), and a single file has to carry the art
direction too, because there is no asset pipeline to hide behind. The theme is therefore a data
object — nouns, verbs and palette in one `SKIN` literal — so a reskin is an edit, not a rewrite.

The difficulty curve is a measurement, not a feeling. The game exposes `window.__probe()`,
`window.__autoTick()` and `window.__game`, and a headless Chrome harness plays it with an
autopilot whose aim is configurable:

| Autopilot | Result |
|---|---|
| Skilled, polled from Node (~16 ms) | ring 7, 4 631–5 187 warmth, 45 lamps, combo x57, ~12 s left |
| Skilled, polled every animation frame | ring 8, 6 853–7 028 warmth, 58–59 lamps, combo x72, timer reaches 0 |
| Early presser (fires past the window) | ring 1, 0 lamps lit, score 0, out before 21 s |

Two aim profiles, because a curve with only one end is not a curve — and the middle row is the
ceiling: a bot with perfect 60 Hz timing still cannot keep the run alive, it can only move the death
from ring 7 to ring 8. The bad run scores exactly zero, so the game cannot be won by mashing. The
range is quoted rather than one number because the harness is a real-time loop, not a replay.
Re-run it yourself with `node tools/test-lamplight.cjs`.

[▶ Play the live demo](https://engincanklmci.github.io/lamplight/) ·
[itch.io release](https://engincanklmci.itch.io/lamplight) ·
[source](https://github.com/engincanklmci/lamplight) ·
[devlog: how the curve was measured](https://engincanklmci.itch.io/lamplight/devlog/1849645/the-difficulty-curve-is-a-headless-chrome-run-not-a-feeling)

### ☕ Cafe Rush — the flagship

<div align="center">
  <a href="https://engincanklmci.github.io/cafe-rush/">
    <img src="https://raw.githubusercontent.com/engincanklmci/cafe-rush/main/docs/preview.png" width="760" alt="Cafe Rush gameplay: five customers queue at a cafe counter, each with an order bubble and a patience ring, above five item buttons labelled Espresso, Tea, Croissant, Cake and Matcha">
  </a>
</div>

A complete, dependency-free **one-button** HTML5 arcade game. Customers queue at the counter;
tap the matching item before their patience ring runs out. Correct serves build a combo, a wrong
tap breaks it, a walk-out costs a life, and coins buy upgrades that change the next run.

The whole game — rendering, state, procedural WebAudio sound effects, local high scores, the
EN/TR interface — is **one HTML file**. No build, no bundler, no network request. Double-click it
and it works from a USB stick.

```bash
curl -O https://raw.githubusercontent.com/engincanklmci/cafe-rush/main/index.html && open index.html
```

[▶ Play the live demo](https://engincanklmci.github.io/cafe-rush/) ·
[itch.io release](https://engincanklmci.itch.io/cafe-rush) ·
[source](https://github.com/engincanklmci/cafe-rush) ·
shipped at [v1.1.1](https://github.com/engincanklmci/cafe-rush/releases)

### Everything else that is real

| Project | What it is | Stack | Ship |
|---|---|---|---|
| [**keyring**](https://github.com/engincanklmci/keyring) | Ring-tap piano: six seeded pieces, synthesised audio, one offline file | HTML5 Canvas · WebAudio · JS | [▶ play](https://engincanklmci.github.io/keyring/) · [v1.0.0](https://github.com/engincanklmci/keyring/releases/tag/v1.0.0) |
| [**lamplight**](https://github.com/engincanklmci/lamplight) | One-button warmth arcade, zero assets, headless-tested difficulty | HTML5 Canvas · WebAudio · JS | [▶ play](https://engincanklmci.github.io/lamplight/) · [itch](https://engincanklmci.itch.io/lamplight) |
| [**cafe-rush**](https://github.com/engincanklmci/cafe-rush) | Finished arcade game, zero dependencies, one file | HTML5 Canvas · WebAudio · JS | [▶ play](https://engincanklmci.github.io/cafe-rush/) · [v1.1.1](https://github.com/engincanklmci/cafe-rush/releases) |
| [**cozy-arcade-sfx**](https://github.com/engincanklmci/cozy-arcade-sfx) | 24 procedural arcade/cozy UI sounds as 16-bit WAV, from a deterministic generator | Python · WebAudio | [free on itch](https://engincanklmci.itch.io/cozy-arcade-sfx) |
| [**gitfit**](https://github.com/engincanklmci/gitfit) | CLI that audits a GitHub profile the way a hiring manager reads it | Node (no deps) | [v1.1.0](https://github.com/engincanklmci/gitfit/releases) |
| [**readmefit**](https://github.com/engincanklmci/readmefit) | Scores any README /100, ranks the fixes, gates CI | Node (no deps) | [v1.0.3](https://github.com/engincanklmci/readmefit/releases) |
| [**shiplog**](https://github.com/engincanklmci/shiplog) | Turns a git log into a CHANGELOG you would actually ship | Node (no deps) | [v1.0.0](https://github.com/engincanklmci/shiplog/releases/tag/v1.0.0) |
| [**engincanklmci.github.io**](https://github.com/engincanklmci/engincanklmci.github.io) | Bilingual canvas-animated portfolio, zero dependencies | HTML5 Canvas · JS | [live](https://engincanklmci.github.io) |
| [**smart-planner**](https://github.com/engincanklmci/smart-planner) | Multi-tenant booking + CRM SaaS sold to real service businesses | Node · Supabase · Vercel · WhatsApp API | in production |
| [**aura-daily-flow**](https://github.com/engincanklmci/aura-daily-flow) | Client-side daily health tracker, local-first | React · Vite · Tailwind · Recharts | [demo](https://aura-healthtracker.vercel.app) |

## Receipts

The numbers on these four cards are not typed by hand. They are rendered into this repository by
[`.github/workflows/assets.yml`](https://github.com/engincanklmci/engincanklmci/actions/workflows/assets.yml) on a schedule and committed as
plain SVG files, so the page never depends on a badge service that can rate-limit or go down.
They count public activity only — the same figure you see on the contributions graph — and the
repository tiles describe the projects this page actually showcases.

<div align="center">
  <img src="assets/snake.svg" width="100%" alt="Contribution graph for the last twelve months, one column per week, with an animated snake walking the grid">
  <img src="assets/stats.svg" width="100%" alt="Statistics card: contributions, commits, featured repositories, stars, tagged releases, bytes of public code, current streak and active years">
  <img src="assets/languages.svg" width="100%" alt="Language breakdown across the featured repositories: HTML 61.8 percent, JavaScript 28.4 percent, CSS 4.4 percent, PLpgSQL 3.4 percent, Python 2.0 percent, 1.9M bytes total">
  <img src="assets/milestones.svg" width="100%" alt="Milestones: 6 MIT-licensed repositories, 4 zero-dependency tools, 11 tagged releases, 6 repositories with CI, 3 live on GitHub Pages, 18 months on GitHub">
</div>

## Writing

Notes from building the things above — measurements and dead ends, not tutorials.

| Where | Post | What it answers |
|---|---|---|
| itch.io | [The difficulty curve is a headless Chrome run, not a feeling](https://engincanklmci.itch.io/lamplight/devlog/1849645/the-difficulty-curve-is-a-headless-chrome-run-not-a-feeling) | How LAMPLIGHT's two skill profiles were measured instead of tuned by ear |
| itch.io | [One HTML file, zero assets: how Cafe Rush draws and sounds itself](https://engincanklmci.itch.io/cafe-rush/devlog/1849214/one-html-file-zero-assets-how-cafe-rush-draws-and-sounds-itself) | Where every sprite and every sound in a shipped game comes from if nothing is downloaded |
| itch.io | [Animated itch covers without CSS: what actually costs the bytes](https://engincanklmci.itch.io/cafe-rush/devlog/1849380/animated-itch-covers-without-css-what-actually-costs-the-bytes) | Why the animated cover is a GIF and what it costs |
| GitHub | [Cozy Arcade SFX build log](https://github.com/engincanklmci/cozy-arcade-sfx/blob/main/docs/DEVLOG.md) | Why peak-normalising 24 sounds still left them 7 dB apart, and a documentation error about my own constant |

## Quick start: thirty seconds, on you

```bash
npx github:engincanklmci/gitfit your-username        # audit the profile
npx github:engincanklmci/readmefit . --min 85        # audit the README
npx github:engincanklmci/shiplog . --dry-run         # audit the release notes
```

`gitfit` scores a GitHub profile the way a hiring manager reads it — weighted checks, a ranked
fix list, and exit codes you can gate in CI. It reads public data only, needs no install, and the
whole tool is one file you can argue with.

`readmefit` does the same for a README, and `shiplog` turns a git log into a CHANGELOG whose dry
run is byte-identical to what it writes. All three are MIT, offline by design, and each repo runs
them against itself on every push — including this page, which is scored by `readmefit` in
[`.github/workflows/quality.yml`](https://github.com/engincanklmci/engincanklmci/actions/workflows/quality.yml).

## How I work

- **Finish over polish-perpetual.** A repo on my profile is either shipped or clearly labelled a
  prototype. Half-done experiments stay private.
- **Deterministic over magical.** If an app shows a number, the formula is in the source and tested.
- **Local-first.** Where a product does not need a server, it does not get one. Your data staying on
  your device is a feature, not a limitation.
- **Artifacts, not instructions.** Builds produce a downloadable APK/zip/GLB, not a README that
  tells you to configure eleven things.

**The honest part.** This is a one-person operation, and it uses AI — for scaffolding, for the
long tail of test cases, for the second opinion on a diff. What that changes is the speed, not the
accountability: I read the code, I run the build, I ship the artifact, and I answer the issues.
Every repository here carries CI that fails when something is wrong, and the numbers in the
Receipts section come from the GitHub API rather than from my own optimism. If a claim on this page
turns out to be stale, [open an issue](https://github.com/engincanklmci/engincanklmci/issues/new) and I will correct it.

## Toolbelt

<div align="center">
  <img src="assets/tech/godot.svg" alt="Godot"> <img src="assets/tech/unity.svg" alt="Unity"> <img src="assets/tech/html5-canvas.svg" alt="HTML5 Canvas"> <img src="assets/tech/webaudio.svg" alt="WebAudio"> <img src="assets/tech/blender.svg" alt="Blender">
</div>
<div align="center">
  <img src="assets/tech/javascript.svg" alt="JavaScript"> <img src="assets/tech/typescript.svg" alt="TypeScript"> <img src="assets/tech/react.svg" alt="React"> <img src="assets/tech/nodejs.svg" alt="Node.js"> <img src="assets/tech/python.svg" alt="Python">
</div>
<div align="center">
  <img src="assets/tech/supabase.svg" alt="Supabase"> <img src="assets/tech/vercel.svg" alt="Vercel"> <img src="assets/tech/capacitor.svg" alt="Capacitor"> <img src="assets/tech/github-actions.svg" alt="GitHub Actions">
</div>

| Area | What it means in practice |
|---|---|
| **Games** | Godot · Unity (C#) · HTML5 Canvas · Blender/GLB pipeline · itch.io releases |
| **Front end** | React · TypeScript · Vite · Tailwind · Capacitor (Android) |
| **Back end** | Node · Python · Supabase/PostgreSQL · Vercel serverless · Cloudflare Workers |
| **Ops** | GitHub Actions CI · Vercel · signing & release flow |

## Connect

| | |
|---|---|
| 🐙 **GitHub** | [github.com/engincanklmci](https://github.com/engincanklmci) |
| 🎮 **itch.io** | [engincanklmci.itch.io](https://engincanklmci.itch.io/) |
| 🌐 **Portfolio** | [engincanklmci.github.io](https://engincanklmci.github.io) — bilingual EN/TR |
| 📍 **Where** | İstanbul / Türkiye · `Europe/Istanbul (UTC+3)` |

## License

The code in this profile repository — the README, the SVG generators in
[`tools/`](tools/render.py) and the workflows — is released under the **MIT** licence, the same
licence used by [cafe-rush](https://github.com/engincanklmci/cafe-rush),
[gitfit](https://github.com/engincanklmci/gitfit), [readmefit](https://github.com/engincanklmci/readmefit)
and [shiplog](https://github.com/engincanklmci/shiplog). Take the snake generator if you want it.

## Contributing

This repository is the profile itself, so there is no feature branch to send me. What does help:
a factual correction (a dead link, a version that moved, a number that stopped being true) as an
issue, or a pull request against [`tools/render.py`](tools/render.py) if you can make the cards
render faster or fail louder.

---

<div align="center">
  <sub>Banner and every card on this page are authored in the studio palette — <code>#151514</code> · <code>#1e1a16</code> · <code>#e5e1d8</code> · <code>#e8b04b</code> · <code>#dd4a4a</code> — and served from this repository, not from a badge endpoint.<br>
  Motion is wrapped in <code>prefers-reduced-motion</code>; still PNG fallbacks sit next to each SVG in <code>assets/</code>.<br>
  <b>Upstate Interactive</b> · İstanbul · since June 2025</sub>
</div>
