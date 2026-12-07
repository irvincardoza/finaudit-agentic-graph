"""Make a double-blind copy of this repository for a review submission (an anonymous supplementary zip or repository).

    python scripts/make_anonymous_copy.py OUT_DIR [--zip]

What it does: copies the files (never .git, .env, runs/, caches), renames the package `finaudit` to `anonpkg`, replaces the
project name, the author's name and user name with neutral words, and then scans the copy for any identifying string left.
It exits with an error and lists the files if the scan finds one. It does not touch the original.
Review the copy yourself before uploading: the scan only knows the strings listed below (add yours to IDENTIFIERS).
"""
from __future__ import annotations

import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKIP_DIRS = {".git", ".venv", "runs", "__pycache__", ".pytest_cache", "node_modules", "finaudit_agentic_graph.egg-info"}
SKIP_FILES = {".env", "make_anonymous_copy.py"}  # this script lists the very strings it removes, so it is not shipped
TEXT = {".py", ".md", ".toml", ".txt", ".json", ".jsonl", ".html", ".yml", ".yaml", ".cfg", ".example", ""}
# order matters: longest first
REPLACE = [("finaudit-agentic-graph", "anonymous-repo"), ("finaudit_agentic_graph", "anonymous_repo"), ("Fin Audit AI", "Anonymous Project"),
           ("Fin Audit", "Anonymous Project"), ("Simon Fraser University", "Anonymous University"), ("SFU", "Anonymous University"),
           ("irvincardoza", "anonymous"), ("Irvin Cardoza", "Anonymous Author"), ("Cardoza", "Author"), ("finaudit", "anonpkg"),
           ("FINAUDIT", "ANONPKG"),
           # the afbrecon reconstruction (src/anonpkg/recon, data/recon, docs/recon): team names, its repository, related projects.
           # Applied to file and folder names too (configs/recon/experiments/irvin_t1/ ...), so paths and code stay consistent.
           ("auditfraudbench-recon", "reconstruction-repo"), ("FinAudit", "Anonymous Project"), ("IntelliAudit", "Prior System"), ("PreState", "Prior System 2"), ("Prestate", "Prior System 2"), ("prestate", "prior-system-2"),
           ("Irvin", "Author1"), ("irvin", "author1"), ("IRVIN", "AUTHOR1"),
           ("Manish Madishetty", "Author 2"), ("Madishetty", "Author2"), ("Manish", "Author2"), ("manish", "author2"),
           ("manmad-web", "anonymous"),
           ("Daksh Kashyap", "Author 3"), ("Kashyap", "Author3"), ("Daksh", "Author3"), ("daksh", "author3")]
IDENTIFIERS = [r"irvin", r"cardoza", r"finaudit", r"fin audit", r"\bSFU\b", r"simon fraser", r"prestate", r"auditfraudbench-recon",
               r"intelliaudit", r"noreply\.github\.com", r"manish", r"madishetty", r"manmad-web", r"daksh", r"kashyap"]


def _anon(text: str) -> str:
    for a, b in REPLACE:
        text = text.replace(a, b)
    return text


def copy(out: Path) -> list[Path]:
    files = []
    for p in sorted(ROOT.rglob("*")):
        rel = p.relative_to(ROOT)
        if p.is_dir() or set(rel.parts) & SKIP_DIRS or p.name in SKIP_FILES or p.suffix in (".pyc",):
            continue
        dest = out / Path(*[("anonpkg" if part == "finaudit" else _anon(part)) for part in rel.parts])
        dest.parent.mkdir(parents=True, exist_ok=True)
        if p.suffix in TEXT or p.name in ("LICENSE", ".gitignore"):
            dest.write_text(_anon(p.read_text(errors="replace")))
        else:
            shutil.copyfile(p, dest)
        files.append(dest)
    return files


def scan(files: list[Path], out: Path) -> list[str]:
    rx = re.compile("|".join(IDENTIFIERS), re.I)
    hits = []
    for f in files:
        names = str(f.relative_to(out))
        if rx.search(names):
            hits.append(f"{names} (file name)")
        if f.suffix in TEXT or f.name == "LICENSE":
            m = rx.search(f.read_text(errors="replace"))
            if m:
                hits.append(f"{names}: {m.group(0)!r}")
    return hits


def main(argv: list[str]) -> int:
    if not argv:
        print(__doc__)
        return 2
    out = Path(argv[0]).resolve()
    if out.exists() and any(out.iterdir()):
        print(f"{out} exists and is not empty", file=sys.stderr)
        return 2
    out.mkdir(parents=True, exist_ok=True)
    files = copy(out)
    hits = scan(files, out)
    print(f"copied {len(files)} files to {out}")
    if "--zip" in argv:
        print("zip:", shutil.make_archive(str(out), "zip", out))
    if hits:
        print("IDENTIFYING TEXT LEFT, fix before uploading:\n  " + "\n  ".join(hits), file=sys.stderr)
        return 1
    print("scan clean: none of the listed identifiers remain")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
