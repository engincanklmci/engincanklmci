# Engincan Kelemci

**Game developer & full-stack engineer — Istanbul, Türkiye**

I build things that ship: playable games, offline-first apps, and the tooling that gets them out
the door. Most of my work starts as a prototype in a weekend and is expected to survive contact
with real users — so I care about the boring parts: state that persists, numbers you can verify,
builds that produce an artifact.

> Türkçe: Oyun ve uygulama geliştiriyorum. Prototipten yayına kadar tüm hattı kendim kuruyorum —
> Godot/Unity tarafında oyun, web tarafında React/TypeScript, otomasyon tarafında Python ve Node.

**Start here** — [play Cafe Rush for 60 seconds](https://engincanklmci.github.io/cafe-rush/) ·
[browse the bilingual portfolio](https://engincanklmci.github.io) ·
[run gitfit on your own profile](https://github.com/engincanklmci/gitfit) ·
[score your README](https://github.com/engincanklmci/readmefit)

---

## What I am working on

- **Cafe Rush** — a complete dependency-free HTML5 arcade game (order-matching under time pressure,
  combos, upgrades, procedural WebAudio SFX). Playable in the browser, no build step.
- **IRON JOURNAL** — offline-first training log with deterministic analytics and a CI pipeline that
  produces an Android APK on every push.
- **Smart Planner** — multi-tenant appointment/CRM SaaS being sold to real service businesses.

## Featured

| Project | What it is | Stack | Live |
|---|---|---|---|
| [**cafe-rush**](https://github.com/engincanklmci/cafe-rush) | Finished arcade game, zero dependencies | HTML5 Canvas · WebAudio · JS | [play](https://engincanklmci.github.io/cafe-rush/) |
| [**Spor / IRON JOURNAL**](https://github.com/engincanklmci/Spor) | Strength training log, 28k LOC, CI → APK | React · TypeScript · Capacitor · Supabase | — |
| [**smart-planner**](https://github.com/engincanklmci/smart-planner) | Multi-tenant booking + CRM SaaS | Node · Supabase · Vercel · WhatsApp API | — |
| [**aura-daily-flow**](https://github.com/engincanklmci/aura-daily-flow) | Client-side daily health tracker | React · Vite · Tailwind · Recharts | [demo](https://aura-healthtracker.vercel.app) |
| [**gitfit**](https://github.com/engincanklmci/gitfit) | CLI that audits a GitHub profile and fixes it | Node (no deps) | [v1.1.0](https://github.com/engincanklmci/gitfit/releases) |
| [**readmefit**](https://github.com/engincanklmci/readmefit) | Scores any README /100, ranks the fixes, gates CI | Node (no deps) | [v1.0.1](https://github.com/engincanklmci/readmefit/releases/tag/v1.0.1) |
| [**shiplog**](https://github.com/engincanklmci/shiplog) | Turns a git log into a CHANGELOG you would ship | Node (no deps) | [v1.0.0](https://github.com/engincanklmci/shiplog/releases/tag/v1.0.0) |

## Toolbelt

| | |
|---|---|
| **Games** | Godot · Unity (C#) · HTML5 Canvas · Blender/GLB pipeline · itch.io releases |
| **Front end** | React · TypeScript · Vite · Tailwind · Capacitor (Android) |
| **Back end** | Node · Python · Supabase/PostgreSQL · Vercel serverless · Cloudflare Workers |
| **Ops** | GitHub Actions CI · Vercel · signing & release flow |

## How I work

- **Finish over polish-perpetual.** A repo on my profile is either shipped or clearly labelled a
  prototype. Half-done experiments stay private.
- **Deterministic over magical.** If an app shows a number, the formula is in the source and tested.
- **Local-first.** Where a product does not need a server, it does not get one. Your data staying on
  your device is a feature, not a limitation.
- **Artifacts, not instructions.** Builds produce a downloadable APK/zip/GLB, not a README that
  tells you to configure eleven things.

---

## Thirty seconds, on you

```bash
npx github:engincanklmci/gitfit your-username        # audit the profile
npx github:engincanklmci/readmefit . --min 85        # audit the README
npx github:engincanklmci/shiplog . --dry-run         # audit the release notes
```

`gitfit` scores a GitHub profile the way a hiring manager reads it — nine weighted
checks, a ranked fix list, and exit codes you can gate in CI. It reads public data
only, needs no install, and the whole tool is one file you can argue with.

`readmefit` does the same for a README, and `shiplog` turns a git log into a
CHANGELOG whose dry run is byte-identical to what it writes. All three are MIT,
offline by design, and each repo runs them against itself on every push.

📫 [LinkedIn](https://www.linkedin.com/in/engincanklmci/) · 🌐 [engincanklmci.github.io](https://engincanklmci.github.io) · 📍 İstanbul / Türkiye
