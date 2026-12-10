# Engincan Kelemci — Upstate Interactive

<div align="center">
  <img src="assets/banner.svg" width="100%" alt="Upstate Interactive banner: the studio mark, the wordmark UPSTATE INTERACTIVE, and the line solo game developer and full-stack engineer in Istanbul">
</div>

**Built solo, shipped whole.** One person, one pipeline: a playable game, three developer CLIs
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

**Start here** — [play Cafe Rush in your browser](https://engincanklmci.github.io/cafe-rush/) ·
[on itch.io](https://engincanklmci.itch.io/cafe-rush) ·
[browse the bilingual portfolio](https://engincanklmci.github.io) ·
[run gitfit on your own profile](https://github.com/engincanklmci/gitfit)

---

## Featured

Ten repositories are public; seven are listed here, and only the ones that do something when
you run them. Two are playable in a browser right now; three are command-line tools you can
paste into your own CI.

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
| [**cafe-rush**](https://github.com/engincanklmci/cafe-rush) | Finished arcade game, zero dependencies, one file | HTML5 Canvas · WebAudio · JS | [▶ play](https://engincanklmci.github.io/cafe-rush/) · [v1.1.1](https://github.com/engincanklmci/cafe-rush/releases) |
| [**gitfit**](https://github.com/engincanklmci/gitfit) | CLI that audits a GitHub profile the way a hiring manager reads it | Node (no deps) | [v1.1.0](https://github.com/engincanklmci/gitfit/releases) |
| [**readmefit**](https://github.com/engincanklmci/readmefit) | Scores any README /100, ranks the fixes, gates CI | Node (no deps) | [v1.0.3](https://github.com/engincanklmci/readmefit/releases) |
| [**shiplog**](https://github.com/engincanklmci/shiplog) | Turns a git log into a CHANGELOG you would actually ship | Node (no deps) | [v1.0.0](https://github.com/engincanklmci/shiplog/releases/tag/v1.0.0) |
| [**engincanklmci.github.io**](https://github.com/engincanklmci.github.io) | Bilingual canvas-animated portfolio, zero dependencies | HTML5 Canvas · JS | [live](https://engincanklmci.github.io) |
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
  <img src="assets/languages.svg" width="100%" alt="Language breakdown across the featured repositories: JavaScript 67.8 percent, HTML 13.4 percent, CSS 10.5 percent, PLpgSQL 8.3 percent">
  <img src="assets/milestones.svg" width="100%" alt="Milestones: 5 MIT-licensed repositories, 4 zero-dependency tools, 11 tagged releases, 5 repositories with CI, 2 live on GitHub Pages, 18 months on GitHub">
</div>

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
| 💼 **LinkedIn** | [linkedin.com/in/engincanklmci](https://www.linkedin.com/in/engincanklmci/) |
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
