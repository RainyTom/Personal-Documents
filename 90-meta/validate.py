#!/usr/bin/env python3
"""Vault structural lint: frontmatter contract, status enums, file naming, wikilinks.

Pure stdlib. Run from anywhere: python 90-meta/validate.py
Exit 1 on contract violations; unresolved wikilinks are warnings only.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EXEMPT = {"log.md", "欢迎.md", "AGENTS.md"}

CONTENT_DIRS = {
    "10-papers",
    "20-concepts",
    "30-ideas",
    "40-experiments",
    "50-writing",
    "60-projects",
}

NAMING = {
    "10-papers": re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+){2,}$"),
    "20-concepts": re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$"),
    "30-ideas": re.compile(r"^idea-[a-z0-9]+(?:-[a-z0-9]+)*$"),
    "40-experiments": re.compile(r"^exp-\d{8}-[a-z0-9]+(?:-[a-z0-9]+)*$"),
    "50-writing": re.compile(r"^draft-[a-z0-9]+(?:-[a-z0-9]+)*$"),
    "60-projects": re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$"),
}

BASE_FIELDS = ["type", "status", "created", "updated"]

STATUS = {
    "paper": {"inbox", "skimmed", "read", "processed"},
    "concept": {"stub", "solid"},
    "idea": {"raw", "testing", "supported", "refuted", "parked"},
    "experiment": {"planned", "running", "done", "failed", "abandoned"},
    "writing": {"outline", "draft", "review", "final"},
    "project": {"active", "paused", "done"},
    "daily": {"open", "closed"},
}

EXTRA = {
    "paper": ["title", "key_claim"],
    "concept": [],
    "idea": ["hypothesis"],
    "experiment": ["date", "seed", "metrics"],
    "writing": ["target"],
    "project": ["goal"],
    "daily": ["date"],
}

FM_RE = re.compile(r"\A---\r?\n(.*?)\r?\n---", re.S)
KEY_RE = re.compile(r"^([A-Za-z_][A-Za-z0-9_]*):", re.M)
LINK_RE = re.compile(r"!?\[\[([^\]|#]+)(?:[|#][^\]]*)?\]\]")


def frontmatter_keys(text: str) -> set[str] | None:
    m = FM_RE.match(text)
    if not m:
        return None
    return set(KEY_RE.findall(m.group(1)))


def frontmatter_block(text: str) -> str:
    m = FM_RE.match(text)
    return m.group(1) if m else ""


def scalar(block: str, key: str) -> str:
    m = re.search(rf"^{key}:\s*(.*)$", block, re.M)
    return m.group(1).strip().strip("\"'") if m else ""


def main() -> int:
    notes = sorted(p for p in ROOT.rglob("*.md") if ".obsidian" not in p.parts and "11-papers-pdf" not in p.parts)
    names = {p.stem for p in notes}
    names |= {p.stem for p in ROOT.rglob("*.base")}
    names |= {p.stem for p in (ROOT / "attachments").rglob("*") if p.is_file()}

    errors: list[str] = []
    warnings: list[str] = []

    for path in notes:
        rel = path.relative_to(ROOT)
        top = rel.parts[0]
        if top in {".git", ".trash", "90-meta", "attachments"}:
            continue
        if rel.as_posix() in EXEMPT:
            continue

        text = path.read_text(encoding="utf-8", errors="replace")
        keys = frontmatter_keys(text)

        if keys is None:
            if top == "00-inbox":
                warnings.append(f"{rel}: unfiled capture (no frontmatter)")
            else:
                errors.append(f"{rel}: missing frontmatter")
            continue

        missing = [k for k in BASE_FIELDS if k not in keys]
        ntype = scalar(frontmatter_block(text), "type")
        if ntype not in STATUS:
            errors.append(f"{rel}: unknown type '{ntype}'")
        else:
            missing += [k for k in EXTRA[ntype] if k not in keys]
            status = scalar(frontmatter_block(text), "status")
            if status not in STATUS[ntype]:
                errors.append(f"{rel}: status '{status}' not valid for {ntype}")
        if missing:
            errors.append(f"{rel}: missing fields {missing}")

        if top in NAMING and not NAMING[top].match(path.stem):
            errors.append(f"{rel}: filename does not match naming rule")

        for target in LINK_RE.findall(text):
            t = target.strip()
            if t.endswith((".md", ".base", ".png", ".jpg", ".jpeg", ".gif", ".webp", ".svg", ".pdf", ".excalidraw.md")):
                t = t[:-3] if t.endswith(".md") else t.rsplit(".", 1)[0]
            if t not in names:
                warnings.append(f"{rel}: unresolved [[{target.strip()}]]")

    for w in warnings:
        print(f"WARN  {w}")
    for e in errors:
        print(f"ERROR {e}")
    print(f"\n{len(notes)} notes scanned, {len(errors)} errors, {len(warnings)} warnings")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())