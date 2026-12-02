#!/usr/bin/env python3
"""Fold the markdown files of a round directory into two files.

usage:  python scripts/consolidate_round.py attacks/<round directory> [--dry-run]

A round produces many small markdown files: notes, proofs, one report per
referee. They are written separately on purpose (several agents write at the
same time, and no single write should be long). Before the pull request is
marked ready this script folds them, so that the round adds two files and not
a dozen:

  README.md     the notes file, followed by every other note and proof
  referees.md   every referee report (a file with "referee" in its name)

Each folded file becomes one section headed by its own name in lower case,
"# 02-referee-s42045", and its own headings move down one level. Nothing else
in the text is changed: a referee report is moved, never rewritten.

Pointers are rewritten to match, in ledger/cards, in ledger/attempts and in the
round directory itself:

  attacks/<round>/02-referee-S42045.md  ->  attacks/<round>/referees.md#02-referee-s42045

The "## Statement" section of a card is never touched. The folded files are
deleted. Files that are not markdown (scripts, logs, witnesses) stay as they
are. Run the ledger build afterwards. Running the script again later folds
only the files added since. Standard library only.
"""
import re
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
KEEP = ("README.md", "referees.md")
REFEREES_HEAD = ("# Referee reports\n\n"
                 "Each section below is one referee's report, moved here unchanged by "
                 "`scripts/consolidate_round.py` (only the heading levels were shifted).\n")
FENCE = re.compile(r"^\s*(```|~~~)")
HEADING = re.compile(r"^(#{1,5})(\s)")


def demote(text):
    """Shift every markdown heading down one level, outside code fences."""
    out, fenced = [], False
    for line in text.splitlines():
        if FENCE.match(line):
            fenced = not fenced
        elif not fenced:
            line = HEADING.sub(lambda m: m.group(1) + "#" + m.group(2), line)
        out.append(line)
    return "\n".join(out).strip() + "\n"


def repoint(text, old, new_file, anchor, bare=False):
    """Replace a pointer to the folded file. A pointer that already carried an
    anchor keeps that anchor, since the heading it names still exists. A bare
    file name is only replaced where it is not the tail of a longer path."""
    pat = re.compile((r"(?<![\w/.-])" if bare else "") + re.escape(old) + r"(#[A-Za-z0-9_.-]+)?")
    return pat.sub(lambda m: new_file + (m.group(1) or "#" + anchor), text)


def outside_statement(text, fn):
    """Apply fn to a card's text, leaving its '## Statement' section untouched."""
    m = re.search(r"^## Statement[ \t]*\r?\n.*?(?=^## |\Z)", text, re.S | re.M)
    if not m:
        return fn(text)
    return fn(text[:m.start()]) + m.group(0) + fn(text[m.end():])


def main(argv):
    args = [a for a in argv if not a.startswith("--")]
    dry = "--dry-run" in argv
    if len(args) != 1:
        sys.exit(__doc__)
    rnd = (REPO / args[0]).resolve()
    if not rnd.is_dir() or rnd.parent != REPO / "attacks":
        sys.exit(f"not a round directory under attacks/: {args[0]}")
    rel = rnd.relative_to(REPO).as_posix()
    files = sorted(p for p in rnd.glob("*.md") if p.name not in KEEP)
    if not files:
        print(f"{rel}: nothing to fold")
        return
    if not (rnd / "README.md").exists():
        sys.exit(f"{rel}: no README.md to fold the notes into")

    targets = {name: ((rnd / name).read_text(encoding="utf-8")
                      if (rnd / name).exists() else "") for name in KEEP}
    moves = []                                    # (path, target name, anchor)
    for p in files:
        target = "referees.md" if "referee" in p.stem.lower() else "README.md"
        anchor = p.stem.lower()
        if re.search(r"^# " + re.escape(anchor) + r"\s*$", targets[target], re.M):
            sys.exit(f"{rel}/{target} already has a section '{anchor}'; rename {p.name}")
        if target == "referees.md" and not targets[target]:
            targets[target] = REFEREES_HEAD
        targets[target] = (targets[target].rstrip() + f"\n\n# {anchor}\n\n"
                           + demote(p.read_text(encoding="utf-8")))
        moves.append((p, target, anchor))
        print(f"  {p.name} -> {target}#{anchor}")

    def fix(text, inside_round):
        for p, target, anchor in moves:
            text = repoint(text, f"{rel}/{p.name}", f"{rel}/{target}", anchor)
            if inside_round:                      # bare file names in the notes themselves
                text = repoint(text, p.name, target, anchor, bare=True)
        return text

    changed = {}
    for name, text in targets.items():
        if text:
            changed[rnd / name] = fix(text, True)
    for sub in ("ledger/cards", "ledger/attempts"):
        for p in sorted((REPO / sub).glob("*.md")):
            text = p.read_text(encoding="utf-8")
            if rel + "/" not in text:
                continue
            new = (outside_statement(text, lambda t: fix(t, False))
                   if sub == "ledger/cards" else fix(text, False))
            if new != text:
                changed[p] = new
    pointers = sum(1 for p in changed if p.parent != rnd)
    print(f"{rel}: {len(moves)} files folded, pointers rewritten in {pointers} ledger files"
          + (" (dry run, nothing written)" if dry else ""))
    if dry:
        return
    for p, text in changed.items():
        p.write_text(text, encoding="utf-8")
    for p, _, _ in moves:
        p.unlink()


if __name__ == "__main__":
    main(sys.argv[1:])
