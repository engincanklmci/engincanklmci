#!/usr/bin/env python3
"""Regenerate the data-driven SVGs on the engincanklmci profile README.

Everything is rendered *into the repository* by GitHub Actions and committed, so the
README only ever references raw.githubusercontent.com files that live in this repo.
No badge service, no runtime endpoint, nothing that can rate-limit a visitor.

Standard library only. Refuses to overwrite existing assets when the API is unhappy,
so a failed run can never leave a broken image behind.
"""
from __future__ import annotations

import json
import os
import re
import sys
import urllib.request
import urllib.error
import xml.etree.ElementTree as ET
from datetime import date, datetime, timezone

OWNER = "engincanklmci"
TOKEN = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN") or ""

BG = "#151514"
PANEL = "#1e1a16"
PANEL2 = "#241f1a"
CREAM = "#e5e1d8"
AMBER = "#e8b04b"
RED = "#dd4a4a"
GREEN = "#7fb069"
BLUE = "#4a6b8a"

# Nothing here enumerates private repositories by name: putting those names in a public
# file would itself be the leak. Two mechanisms do the work instead. The REST call below
# asks for type=public, so a private repo can never enter the dataset, and the rendered
# SVGs are scanned against the shared pattern list in verify.py before anything is written.
# The two repositories under the do-not-touch guard are public and are simply never named:
# no generator here writes a repository name into an image at all.
import verify as _guard  # noqa: E402  (sibling module, same directory)

# The repositories this profile features. Lower-cased; matched against the public repo list.
FEATURED = {
    "cafe-rush", "lamplight", "gitfit", "readmefit", "shiplog",
    "engincanklmci.github.io", "smart-planner", "aura-daily-flow", "cozy-arcade-sfx",
}

LEVELS = ["#1e1a16", "#4a3f2c", "#8a6a2c", "#c79138", "#e8b04b"]
LANG_COLORS = [AMBER, RED, BLUE, GREEN, "#f27d9f", "#7fb069", "#c79138", "#8a8578"]

# Attribute values are double-quoted in XML, so the font stacks must use single
# quotes for multi-word families or the attribute terminates early.
MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, 'Liberation Mono', monospace"
SERIF = "Spectral, Georgia, 'Times New Roman', serif"


# --------------------------------------------------------------------------- api

def _req(url: str, body=None):
    req = urllib.request.Request(url, data=body)
    req.add_header("User-Agent", "profile-assets-workflow")
    req.add_header("Accept", "application/vnd.github+json")
    if TOKEN:
        req.add_header("Authorization", f"Bearer {TOKEN}")
    with urllib.request.urlopen(req, timeout=45) as fh:
        return json.loads(fh.read().decode("utf-8"))


def rest(path: str):
    return _req(f"https://api.github.com{path}")


def graphql(query: str, variables=None):
    payload = {"query": query}
    if variables:
        payload["variables"] = variables
    body = json.dumps(payload).encode()
    req = urllib.request.Request("https://api.github.com/graphql", data=body, method="POST")
    req.add_header("User-Agent", "profile-assets-workflow")
    req.add_header("Content-Type", "application/json")
    req.add_header("Authorization", f"Bearer {TOKEN}")
    with urllib.request.urlopen(req, timeout=45) as fh:
        payload = json.loads(fh.read().decode("utf-8"))
    if "errors" in payload:
        raise RuntimeError(f"graphql errors: {payload['errors'][0].get('message')}")
    return payload["data"]


# ----------------------------------------------------------------------- collect

# No `from` argument: the default window is exactly what GitHub's own profile page
# reports as "contributions in the last year", so the card cannot drift from it.
#
# Token scope matters here, which is why the scheduled workflow is the renderer of record.
# The Actions token can only see public activity, so it reports the same number a visitor
# sees on the profile graph. A local run with a broad user token reads higher, because
# private repositories count towards it. Regenerate locally to check a layout, then leave
# the committed assets to CI rather than publishing a figure nobody can verify.
CALENDAR = """
{
  user(login: "%s") {
    contributionsCollection {
      totalCommitContributions totalIssueContributions totalPullRequestContributions
      totalPullRequestReviewContributions totalRepositoryContributions
      contributionYears
      contributionCalendar { totalContributions weeks { contributionDays {
        contributionCount date weekday } } }
    }
  }
}
""" % OWNER


def collect():
    user = rest(f"/users/{OWNER}")
    # type=public means a private repository can never enter this dataset. Beyond that,
    # the cards describe the repositories this page actually showcases, so a project the
    # owner keeps off the profile does not end up describing them through the back door.
    # The label on every card says "featured" for exactly this reason.
    repos = [r for r in rest(f"/users/{OWNER}/repos?per_page=100&type=public&sort=pushed")
             if not r.get("fork") and r["name"].lower() in FEATURED]
    for r in repos:
        r["langs"] = rest(f"/repos/{OWNER}/{r['name']}/languages")
        try:
            r["releases"] = len(rest(f"/repos/{OWNER}/{r['name']}/releases?per_page=100"))
        except Exception:
            r["releases"] = 0
        try:
            r["workflows"] = rest(f"/repos/{OWNER}/{r['name']}/actions/workflows?per_page=10")["total_count"]
        except Exception:
            r["workflows"] = 0

    today = datetime.now(timezone.utc)
    cal = graphql(CALENDAR)["user"]["contributionsCollection"]
    # ContributionCalendarDay has no isFuture flag, so mark the trailing cells that
    # belong to the current week but have not happened yet.
    today_iso = today.date().isoformat()
    for week in cal["contributionCalendar"]["weeks"]:
        for day in week["contributionDays"]:
            day["isFuture"] = day["date"] > today_iso
    cal["today"] = today_iso

    return {"user": user, "repos": repos, "cal": cal, "generated": today.date().isoformat()}


def streaks(seq):
    """Current and longest run of consecutive days carrying a contribution."""
    longest = run = 0
    for _, count, future in seq:
        if future:
            continue
        run = run + 1 if count > 0 else 0
        longest = max(longest, run)
    current = 0
    for _, count, future in reversed(seq):
        if future:
            continue
        if count > 0:
            current += 1
        elif current == 0:
            continue  # a gap before today does not kill the streak
        else:
            break
    return current, longest


# ----------------------------------------------------------------------- helpers

def esc(text) -> str:
    return (str(text).replace("&", "&amp;").replace("<", "&lt;")
            .replace(">", "&gt;").replace('"', "&quot;"))


def human(n: int) -> str:
    if n >= 1000000:
        return f"{n / 1000000:.1f}M".replace(".0", "")
    if n >= 1000:
        return f"{n / 1000:.1f}k".replace(".0", "")
    return str(n)


def shell(w, h, title, extra=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
            f'viewBox="0 0 {w} {h}" role="img" aria-label="{esc(title)}">\n'
            f'<title>{esc(title)}</title>\n{extra}')


def card(w, h, label):
    out = [f'<rect width="{w}" height="{h}" fill="{BG}"/>',
           f'<rect x=".5" y=".5" width="{w - 1}" height="{h - 1}" fill="none" stroke="{CREAM}" stroke-opacity=".22"/>',
           f'<rect width="{w}" height="3" fill="{AMBER}"/>',
           f'<text x="22" y="36" font-family="{MONO}" font-size="14" letter-spacing="1.6" '
           f'fill="{CREAM}" fill-opacity=".92">{esc(label)}</text>',
           f'<text x="{w - 22}" y="36" text-anchor="end" font-family="{MONO}" font-size="11" '
           f'fill="{CREAM}" fill-opacity=".38">upstate interactive</text>']
    return "\n".join(out)


def footer(w, h, text):
    return (f'<text x="22" y="{h - 16}" font-family="{MONO}" font-size="11" '
            f'fill="{CREAM}" fill-opacity=".42">{esc(text)}</text>')


# ------------------------------------------------------------------ stats card

def render_stats(data):
    cal, repos = data["cal"], data["repos"]
    stars = sum(r["stargazers_count"] for r in repos)
    forks = sum(r["forks_count"] for r in repos)
    loc = sum(v for r in repos for v in r["langs"].values())
    releases = sum(r["releases"] for r in repos)
    cur, longest = streaks(
        [(d["date"], d["contributionCount"], bool(d.get("isFuture")))
         for w in cal["contributionCalendar"]["weeks"] for d in w["contributionDays"]])

    tiles = [
        ("contributions", human(cal["contributionCalendar"]["totalContributions"]), AMBER, "last 12 months"),
        ("commits", human(cal["totalCommitContributions"]), CREAM, "authored"),
        ("repos", str(len(repos)), CREAM, "featured"),
        ("stars", str(stars), AMBER, f"{forks} forks"),
        ("releases", str(releases), CREAM, "tagged"),
        ("code", human(loc), CREAM, "bytes, public"),
        ("streak", str(cur), RED, f"best {longest}d"),
        ("years", str(len(cal.get("contributionYears") or [])), CREAM, "on GitHub"),
    ]

    w, h, bw, bh, gap, x0, y0 = 880, 268, 200, 62, 12, 22, 58
    body = [shell(w, h, "Profile statistics for engincanklmci"), card(w, h, "STATS / LAST 12 MONTHS")]
    for i, (label, value, accent, sub) in enumerate(tiles):
        col, row = i % 4, i // 4
        x, y = x0 + col * (bw + gap), y0 + row * (bh + gap + 26)
        body.append(f'<g transform="translate({x} {y})">')
        body.append(f'<rect width="{bw}" height="{bh}" fill="{PANEL}"/>')
        body.append(f'<rect width="3" height="{bh}" fill="{accent}"/>')
        body.append(f'<text x="14" y="24" font-family="{MONO}" font-size="11" letter-spacing="1.2" '
                    f'fill="{CREAM}" fill-opacity=".5">{esc(label)}</text>')
        body.append(f'<text x="14" y="50" font-family="{MONO}" font-size="21" font-weight="600" '
                    f'fill="{accent}">{esc(value)}</text>')
        body.append(f'<text x="{bw - 14}" y="50" text-anchor="end" font-family="{MONO}" font-size="11" '
                    f'fill="{CREAM}" fill-opacity=".45">{esc(sub)}</text>')
        body.append("</g>")
    body.append(footer(w, h, f"counted from the public GitHub API on {data['generated']}"))
    body.append("</svg>")
    return "\n".join(body)


# ------------------------------------------------------------------- snake card

def render_snake(data, cell=13, gap=3, step=0.085):
    weeks = data["cal"]["contributionCalendar"]["weeks"]
    pitch = cell + gap
    x0, y0 = 46, 62
    cols = len(weeks)
    w = x0 + cols * pitch + 22
    h = y0 + 7 * pitch + 44

    body = [shell(w, h, "Animated contribution graph for engincanklmci"),
            f'<rect width="{w}" height="{h}" fill="{BG}"/>',
            f'<rect x=".5" y=".5" width="{w - 1}" height="{h - 1}" fill="none" stroke="{CREAM}" stroke-opacity=".22"/>',
            f'<rect width="{w}" height="3" fill="{AMBER}"/>',
            f'<text x="22" y="36" font-family="{MONO}" font-size="14" letter-spacing="1.6" '
            f'fill="{CREAM}" fill-opacity=".92">CONTRIBUTIONS / {data["cal"]["contributionCalendar"]["totalContributions"]} IN 12 MONTHS</text>']

    # grid, column by column; the snake walks a serpentine through the same order
    cells, seen_months = [], set()
    for ci, week in enumerate(weeks):
        days = week["contributionDays"]
        order = range(7) if ci % 2 == 0 else range(6, -1, -1)
        for ri in order:
            if ri >= len(days):
                continue
            d = days[ri]
            x, y = x0 + ci * pitch, y0 + ri * pitch
            count = d["contributionCount"]
            # The calendar API exposes counts only, so the quartiles are derived here
            # with the same shape GitHub uses for its own ramp.
            level = 0 if count == 0 else (1 if count <= 3 else 2 if count <= 8 else 3 if count <= 16 else 4)
            dim = ' opacity=".45"' if d.get("isFuture") else ""
            body.append(f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" fill="{LEVELS[level]}"{dim} '
                        f'stroke="{CREAM}" stroke-opacity=".07" stroke-width="1"/>')
            cells.append((x + cell / 2, y + cell / 2))
        # month label on the first week that contains the 1st-6th of a month
        first = days[0]["date"]
        key = first[:7]
        day = int(first[8:10])
        if key not in seen_months and day <= 7:
            seen_months.add(key)
            label = date(int(first[:4]), int(first[5:7]), 1).strftime("%b").upper()
            body.append(f'<text x="{x0 + ci * pitch}" y="54" font-family="{MONO}" font-size="10" '
                        f'fill="{CREAM}" fill-opacity=".45">{label}</text>')
    for ri, name in ((1, "MON"), (3, "WED"), (5, "FRI")):
        body.append(f'<text x="10" y="{y0 + ri * pitch + 10}" font-family="{MONO}" font-size="10" '
                    f'fill="{CREAM}" fill-opacity=".45">{name}</text>')

    # legend
    lx, ly = w - 76 - (5 * pitch), h - 26
    body.append(f'<text x="{lx - 66}" y="{ly + 10}" font-family="{MONO}" font-size="10" '
                f'fill="{CREAM}" fill-opacity=".45">LESS</text>')
    for i, col in enumerate(LEVELS):
        body.append(f'<rect x="{lx + i * pitch}" y="{ly}" width="{cell}" height="{cell}" fill="{col}"/>')
    body.append(f'<text x="{lx + 5 * pitch + 6}" y="{ly + 10}" font-family="{MONO}" font-size="10" '
                f'fill="{CREAM}" fill-opacity=".45">MORE</text>')

    n = len(cells)
    total = n * step
    # One shared keyframe track; every body segment uses it with a different
    # negative delay, which is what makes the tail follow the head exactly.
    frames = []
    for i, (cx, cy) in enumerate(cells):
        pct = i / n * 100
        frames.append(f"{pct:.3f}%{{transform:translate({cx:.1f}px,{cy:.1f}px)}}")
    frames.append(f"100%{{transform:translate({cells[0][0]:.1f}px,{cells[0][1]:.1f}px)}}")
    segs = []
    for i in range(9):
        delay = -((n - i) * step)
        color = RED if i == 0 else AMBER
        r = 5.6 if i == 0 else 5.0 - i * 0.28
        op = 1 if i == 0 else max(0.34, 0.95 - i * 0.075)
        segs.append(f'.sg{i}{{animation-delay:{delay:.3f}s}}')
        body.append(f'<circle class="sg sg{i}" r="{r:.2f}" fill="{color}" opacity="{op}" '
                    f'cx="0" cy="0" transform="translate({cells[0][0]:.1f},{cells[0][1]:.1f})"/>')
    style = (
        "<style>\n"
        "@keyframes walk{" + "".join(frames) + "}\n"
        "@media (prefers-reduced-motion: no-preference){\n"
        + f".sg{{animation:walk {total:.2f}s linear infinite;}}" + "".join(segs) + "\n"
        "}\n</style>\n"
    )
    body.insert(1, style)
    body.append(f'<text x="22" y="{h - 26}" font-family="{MONO}" font-size="11" fill="{CREAM}" '
                f'fill-opacity=".42">the snake walks the grid; motion stops under '
                f'prefers-reduced-motion</text>')
    body.append("</svg>")
    return "\n".join(body)


# --------------------------------------------------------------- languages card

def render_languages(data):
    totals = {}
    for r in data["repos"]:
        for lang, bytes_ in r["langs"].items():
            totals[lang] = totals.get(lang, 0) + bytes_
    ranked = sorted(totals.items(), key=lambda kv: -kv[1])
    top = ranked[:6]
    rest_total = sum(v for _, v in ranked[6:])
    if rest_total:
        top = top + [("Other", rest_total)]
    grand = sum(totals.values()) or 1

    w, h = 880, 300
    body = [shell(w, h, "Language breakdown across the featured public repositories"),
            card(w, h, "LANGUAGES / FEATURED REPOS")]
    cx, cy, rad = 150, 168, 66
    circ = 2 * 3.141592653589793 * rad
    acc = 0.0
    body.append(f'<circle cx="{cx}" cy="{cy}" r="{rad}" fill="none" stroke="{PANEL}" stroke-width="30"/>')
    for i, (lang, bytes_) in enumerate(top):
        frac = bytes_ / grand
        dash = frac * circ
        body.append(f'<circle cx="{cx}" cy="{cy}" r="{rad}" fill="none" '
                    f'stroke="{LANG_COLORS[i % len(LANG_COLORS)]}" stroke-width="30" '
                    f'stroke-dasharray="{dash:.2f} {circ - dash:.2f}" '
                    f'stroke-dashoffset="{-acc:.2f}" transform="rotate(-90 {cx} {cy})"/>')
        acc += dash
    body.append(f'<text x="{cx}" y="{cy - 2}" text-anchor="middle" font-family="{MONO}" '
                f'font-size="22" fill="{CREAM}">{human(grand)}</text>')
    body.append(f'<text x="{cx}" y="{cy + 18}" text-anchor="middle" font-family="{MONO}" '
                f'font-size="10" letter-spacing="1.2" fill="{CREAM}" fill-opacity=".5">BYTES</text>')

    bx, by, bw_max = 300, 84, 360
    for i, (lang, bytes_) in enumerate(top):
        pct = bytes_ / grand * 100
        y = by + i * 32
        col = LANG_COLORS[i % len(LANG_COLORS)]
        body.append(f'<text x="{bx}" y="{y + 12}" font-family="{MONO}" font-size="13" '
                    f'fill="{CREAM}" fill-opacity=".85">{esc(lang)}</text>')
        body.append(f'<rect x="{bx + 130}" y="{y}" width="{bw_max}" height="12" fill="{PANEL}"/>')
        body.append(f'<rect x="{bx + 130}" y="{y}" width="{max(3, bw_max * pct / 100):.1f}" '
                    f'height="12" fill="{col}"/>')
        body.append(f'<text x="{bx + 130 + bw_max + 14}" y="{y + 11}" font-family="{MONO}" '
                    f'font-size="12" fill="{CREAM}" fill-opacity=".55">{pct:.1f}%</text>')
    body.append(footer(w, h, "byte totals from the GitHub languages API across the featured repositories"))
    body.append("</svg>")
    return "\n".join(body)


# ------------------------------------------------------------- milestone card

def render_milestones(data):
    repos = data["repos"]
    cal = data["cal"]
    mit = sum(1 for r in repos if (r.get("license") or {}).get("spdx_id") == "MIT")
    def topics_of(r):
        # REST hands back plain strings, GraphQL hands back {"topic": ...} objects.
        out = []
        for t in (r.get("topics") or []):
            out.append(t if isinstance(t, str) else t.get("topic", ""))
        return [t.lower() for t in out if t]

    deps0 = sum(1 for r in repos if "zero-dependencies" in topics_of(r))
    pages = sum(1 for r in repos if (r.get("homepage") or "").startswith("https://engincanklmci.github.io"))
    releases = sum(r["releases"] for r in repos)
    ci = sum(1 for r in repos if r["workflows"])
    years = len(cal.get("contributionYears") or [])
    stars = sum(r["stargazers_count"] for r in repos)
    created = date.fromisoformat(data["user"]["created_at"][:10])
    months = max(1, (date.today().year - created.year) * 12 + (date.today().month - created.month))

    tiles = [
        ("MIT", f"{mit} repos", "licensed clean", AMBER),
        ("0 DEPS", f"{deps0} tools", "nothing to install", GREEN),
        ("RELEASES", f"{releases} tagged", "shipped, not sketched", CREAM),
        ("CI", f"{ci} repos", "quality on every push", BLUE),
        ("LIVE", f"{pages} on Pages", "playable in a browser", RED),
        ("SINCE", f"{months} months", f"{years} active years · {stars} stars", CREAM),
    ]

    w, h, tw, th, gap, x0, y0 = 22 + 6 * 184 + 5 * 12 + 22, 158, 184, 92, 12, 22, 52
    body = [shell(w, h, "Verified milestones for engincanklmci"),
            card(w, h, "MILESTONES / COUNTED, NOT CLAIMED")]
    for i, (kicker, value, sub, accent) in enumerate(tiles):
        x = x0 + i * (tw + gap)
        body.append(f'<g transform="translate({x} {y0})">')
        body.append(f'<rect width="{tw}" height="{th}" fill="{PANEL2}"/>')
        # octagonal corners, cut the same way as the studio emblem
        body.append(f'<path d="M{tw - 14} 0h14v14z M0 {th - 14}L14 {th}H0z" fill="{BG}"/>')
        body.append(f'<rect width="{tw}" height="2" fill="{accent}" fill-opacity=".8"/>')
        body.append(f'<text x="14" y="24" font-family="{MONO}" font-size="10" letter-spacing="1.4" '
                    f'fill="{CREAM}" fill-opacity=".45">{esc(kicker)}</text>')
        body.append(f'<text x="14" y="54" font-family="{MONO}" font-size="22" font-weight="600" '
                    f'fill="{accent}">{esc(value)}</text>')
        body.append(f'<text x="14" y="76" font-family="{MONO}" font-size="11" '
                    f'fill="{CREAM}" fill-opacity=".6">{esc(sub)}</text>')
        body.append("</g>")
    body.append("</svg>")
    return "\n".join(body)


# ------------------------------------------------------------------------------

def main():
    out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), os.pardir, "assets")
    out_dir = os.path.abspath(out_dir)
    os.makedirs(out_dir, exist_ok=True)

    if not TOKEN:
        print("no GITHUB_TOKEN in the environment; refusing to render", file=sys.stderr)
        return 2
    try:
        data = collect()
    except (urllib.error.URLError, RuntimeError, KeyError, TimeoutError) as exc:
        # Leave the previously committed assets in place: a stale card beats a 404.
        print(f"API collection failed, keeping existing assets: {exc}", file=sys.stderr)
        return 0

    renders = {
        "stats.svg": render_stats(data),
        "snake.svg": render_snake(data),
        "languages.svg": render_languages(data),
        "milestones.svg": render_milestones(data),
    }
    for name, svg in renders.items():
        low = svg.lower()
        for needle, _why in _guard.FORBIDDEN_PATTERNS:
            if re.search(needle, svg, re.IGNORECASE):
                print(f"refusing to write {name}: matched guard {needle!r}", file=sys.stderr)
                return 3
        # A malformed SVG renders as a broken-image icon on the profile, which is the
        # exact failure this repo exists to avoid. Parse it before it can be committed.
        try:
            ET.fromstring(svg)
        except ET.ParseError as exc:
            print(f"refusing to write {name}: not well-formed XML ({exc})", file=sys.stderr)
            return 4
        path = os.path.join(out_dir, name)
        before = open(path, encoding="utf-8").read() if os.path.exists(path) else None
        if before != svg:
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(svg)
            print(f"wrote {name} ({len(svg)} bytes)")
        else:
            print(f"unchanged {name}")
    print(f"assets rendered for {data['user']['login']} on {data['generated']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
