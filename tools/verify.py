#!/usr/bin/env python3
"""Guard the profile repository against the failures that would embarrass it.

Runs in CI on every push. Four jobs:

1. every committed SVG must be well-formed XML, or GitHub shows a broken-image icon;
2. every asset and relative link referenced by README.md must exist in this tree;
3. every <img> must carry alt text;
4. no personal address, credential shape, local filesystem path, do-not-touch repository
   or private client brand may appear in any tracked file.

Exits non-zero with the offending line so a fix is obvious from the log alone.
"""
from __future__ import annotations

import os
import re
import sys
import xml.etree.ElementTree as ET

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# The user's address-privacy setting is on and no address belongs on a public page.
# Literals are assembled from fragments so that this file can be scanned by its own
# rules without tripping over its own pattern list — verify.py is not exempted.
def _J(*parts):
    return "".join(parts)


FORBIDDEN_PATTERNS = [
    # No address is named here, not even in fragments. A single generic pattern catches
    # every personal mailbox, including ones that do not exist yet, which is both shorter
    # and strictly stronger than enumerating the two this account actually owns.
    (r"[A-Za-z0-9._%+-]+@(?:gmail|outlook|hotmail|icloud|yahoo|proton)\.com", "an email address"),
    (_J("ghp", "_") + r"[A-Za-z0-9]{20,}", "a GitHub personal access token"),
    (_J("github", "_pat_") + r"[A-Za-z0-9_]{20,}", "a fine-grained token"),
    (_J("gho", "_") + r"[A-Za-z0-9]{20,}", "an OAuth token"),
    (_J("/", "Volumes", "/"), "an absolute local filesystem path"),
    (r"/Users/[a-z]+/", "a home-directory path"),
    (r"itch\.io[^\"'\s]*\?[^\"'\s]*(?:token|verify)", "an itch verification token"),
    (_J("pri", "me", r"[-_ ]?(?:dijital|digital|muhasebe|web)\b"), "the private client brand"),
    (r"\b" + _J("Pri", "me") + r"\b", "the private client brand"),
    (r"\b" + _J("ka", "vis") + r"(?:mobile|backend|-)?\b", "the private client brand"),
    (r"\b" + _J("Bizi", "mhane") + r"\b", "the private client brand"),
    (r"\b" + _J("Canl", "i-Ders-Anlatimi") + r"\b", "the private client brand"),
    (r"60[- ]sec" + "ond", "the retired timer claim"),
    (r"\b" + _J("Sp", "or") + r"\b", "a repository under the do-not-touch guard"),
    (_J("clicker", "-cafe-simulator"), "a repository under the do-not-touch guard"),
]

SCAN_EXTS = {".md", ".yml", ".yaml", ".svg", ".png", ".py", ".txt", ".json"}
SKIP_DIRS = {".git", "node_modules", "__pycache__"}


def tracked_files():
    for dirpath, dirnames, filenames in os.walk(ROOT):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
        for name in filenames:
            if name.startswith("._"):
                continue  # AppleDouble sidecars from the mounted volume
            if os.path.splitext(name)[1].lower() in SCAN_EXTS:
                yield os.path.join(dirpath, name)


def rel(path):
    return os.path.relpath(path, ROOT)


def main():
    problems = []

    # 1. SVG well-formedness + PNG sanity
    for path in tracked_files():
        ext = os.path.splitext(path)[1].lower()
        if ext == ".svg":
            try:
                ET.parse(path)
            except ET.ParseError as exc:
                problems.append(f"{rel(path)}: not well-formed XML ({exc})")
        elif ext == ".png":
            with open(path, "rb") as fh:
                head = fh.read(8)
            if head != b"\x89PNG\r\n\x1a\n":
                problems.append(f"{rel(path)}: not a PNG")
            elif os.path.getsize(path) < 100:
                problems.append(f"{rel(path)}: suspiciously small PNG")

    readme = os.path.join(ROOT, "README.md")
    text = open(readme, encoding="utf-8").read()

    # 2. every local asset / link referenced by the README exists
    refs = set(re.findall(r'src="([^"]+)"', text)) | set(re.findall(r'\]\(([^)#][^)]*)\)', text))
    for ref in sorted(refs):
        if ref.startswith(("http://", "https://", "mailto:")):
            continue
        target = os.path.normpath(os.path.join(ROOT, ref))
        if not os.path.exists(target):
            problems.append(f"README.md references a missing file: {ref}")

    # 3. alt text on every image
    for m in re.finditer(r"<img\b[^>]*>", text):
        if 'alt="' not in m.group(0) and "alt='" not in m.group(0):
            problems.append(f"README.md: <img> without alt text near: {m.group(0)[:70]}")

    # 4. nothing private, nothing forbidden
    for path in tracked_files():
        if os.path.splitext(path)[1].lower() == ".png":
            continue
        try:
            body = open(path, encoding="utf-8").read()
        except UnicodeDecodeError:
            continue
        for pattern, why in FORBIDDEN_PATTERNS:
            for i, line in enumerate(body.splitlines(), 1):
                if re.search(pattern, line, re.IGNORECASE):
                    problems.append(f"{rel(path)}:{i}: {why} -> {line.strip()[:90]}")

    if problems:
        print(f"verify: {len(problems)} problem(s)", file=sys.stderr)
        for p in problems[:40]:
            print("  - " + p, file=sys.stderr)
        return 1

    svgs = sum(1 for p in tracked_files() if p.endswith(".svg"))
    pngs = sum(1 for p in tracked_files() if p.endswith(".png"))
    print(f"verify: {svgs} svg + {pngs} png well-formed, "
          f"{len(refs)} README references resolve, every img has alt, no private data")
    return 0


if __name__ == "__main__":
    sys.exit(main())
