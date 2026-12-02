#!/usr/bin/env python3
"""
Ledger builder (standard library only).

    uv run python ledger/build.py

Reads every ledger/cards/*.md, validates it, seals the "## Statement" section
of new cards (writes statement_sha into the frontmatter), computes the
*effective* status of every card from the dependency DAG, and regenerates

    ledger/INDEX.md     one row per card, declared vs effective status
    ledger/FRONTIER.md  errors, tainted cards, weights (which open cards reach
                        the goal through reduction cards), what is ready to
                        attack, what awaits a referee
    ledger/GRAPH.md     the DAG as a Mermaid diagram (renders in Obsidian)
    ledger/graph.dot    the same for Graphviz
    ledger/OBJECTS.md   the table of object indexes
    ledger/objects/     object-<id>.md, one per definition card: every card about
                        that object, refuted and deprecated ones included
    ledger/dossiers/    dossier-<id>.md, one per live card: its statement, its
                        reduction chains, what it rests on, what uses it, and the
                        dead ends linked to it (read this, not INDEX or FRONTIER,
                        when working on one card)

The optional frontmatter field `lean:` records which Lean declarations of the
private project `lean/` (or of the public library, prefix `LeanProofs`)
discharge a card's Statement; the builder resolves every name to its module
file and declaration, and reports them in INDEX.md, FRONTIER.md
("Formalized"), and the graphs.  It never changes a card's status.

Exit status is 1 when any error was found.  Never edit the generated files.
"""
import datetime
import hashlib
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
CARDS = ROOT / "cards"
REPO = ROOT.parent

KINDS = {"definition", "lemma", "proposition", "theorem", "computation",
         "conjecture", "question"}
OPEN_KINDS = {"conjecture", "question"}
STATUSES = ["refuted", "deprecated", "stated", "claimed", "proved", "refereed"]
RANK = {s: i for i, s in enumerate(STATUSES)}
SETTLED = RANK["proved"]
REQUIRED = ["id", "kind", "title", "status", "uses"]
PRIORITIES = ["goal", "milestone", "high", "normal", "parked", "archived"]
# milestone = an open card worth proving in its own right, whether or not a chain reaches
#   the goal from it; Weights lists the reduction chains into milestones as well as into goals;
# parked = an open card kept but never offered as frontier;
# archived = a true result kept for the record whose route is abandoned (results only)
CHAIN_CAP = 30          # reduction chains collected per card and endpoint class in Weights
DFS_BUDGET = 50000      # edge visits per card and endpoint class while collecting chains
ID_RE = re.compile(r"^S\d{4,5}$")       # S0001 ... S99999 (round 52 uses five digits)
EXTERNAL_PREFIXES = ("literature:", "memory:", "user:", "http://", "https://")

# Attempts: what was tried on a card and did not settle it, one line per method:
#   - YYYY-MM-DD `file with the notes` **outcome**: the method in a phrase; where it broke
# A line lives in its own file ledger/attempts/<card id>-<date>-<slug>.md, so that two
# pull requests recording attempts on one card never edit the same file. Lines written
# into a card's "## Attempts" section before ATTEMPT_FILES_FROM stay there and are read too.
# stalled  no proof and no obstruction found
# reduced  the card was reduced to other open cards (cite the reduction card)
# barrier  the method provably cannot reach the card (cite the card that says so)
# partial  a weaker statement was proved (cite it)
ATTEMPT_OUTCOMES = ("stalled", "reduced", "barrier", "partial")
ATTEMPT_RE = re.compile(r"^- (\d{4}-\d{2}-\d{2}) `([^`]+)` \*\*(\w+)\*\*: (.+)$", re.S)
ATTEMPTS_SINCE = "2026-11-24"           # attempts are logged from this date; no wholesale backfill
ATTEMPTS = ROOT / "attempts"
ATTEMPT_FILE_RE = re.compile(r"^(S\d{4,5})-(\d{4}-\d{2}-\d{2})-[a-z0-9][a-z0-9-]*\.md$")
ATTEMPT_FILES_FROM = "2026-12-04"       # later attempts belong in ledger/attempts/, not in the card

# lean: field.  Entry grammar:  <verdict>: <Module.decl>[, <Module.decl> ...] [(which part)]
#   proved   the Statement is the conclusion of the named theorem(s)
#   partial  only the part named in the parenthesis is formalized (parenthesis required)
#   defined  definition cards: the Lean counterpart of the object
LEAN_ROOT = REPO / "lean"                                        # private Lean project
LEAN_PUBLIC = {"LeanProofs": REPO.parent / "stabrank" / "lean_proofs"}   # public library (sibling checkout)
LEAN_VERDICTS = ("proved", "partial", "defined")
LEAN_ENTRY_RE = re.compile(r"^(proved|partial|defined):\s*([^()]*?)\s*(?:\((.*)\))?$", re.S)
LEAN_DECL_RE = r"(?:theorem|lemma|def|abbrev|structure|class|inductive|instance|opaque)\s+{}(?![\w'.])"

# --------------------------------------------------------------------------
# frontmatter (YAML subset: scalars, [a, b] lists, "- item" block lists)
# --------------------------------------------------------------------------


def clean(v):
    v = v.strip()
    if len(v) >= 2 and v[0] == v[-1] and v[0] in "\"'":
        v = v[1:-1]
    return v


def split_inline_list(inner):
    """Split 'a, "b, c", d' on commas outside quotes."""
    items, cur, quote = [], "", None
    for ch in inner:
        if quote:
            cur += ch
            if ch == quote:
                quote = None
        elif ch in "\"'":
            quote = ch
            cur += ch
        elif ch == ",":
            items.append(cur)
            cur = ""
        else:
            cur += ch
    items.append(cur)
    return [clean(x) for x in items if x.strip()]


def parse_front(text):
    m = re.match(r"\A---\r?\n(.*?)\r?\n---\r?\n(.*)\Z", text, re.S)
    if not m:
        return None, text
    fm, key = {}, None
    for line in m.group(1).splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if line[0] in " \t" and line.strip().startswith("- ") and key is not None:
            if not isinstance(fm.get(key), list):
                fm[key] = [] if fm.get(key) in (None, "") else [fm[key]]
            fm[key].append(clean(line.strip()[2:]))
            continue
        k, sep, v = line.partition(":")
        if not sep:
            continue
        key, v = k.strip(), v.strip()
        if v == "":
            fm[key] = []
        elif v.startswith("[") and v.endswith("]"):
            inner = v[1:-1].strip()
            fm[key] = split_inline_list(inner) if inner else []
        else:
            fm[key] = clean(v)
    return fm, m.group(2)


def as_list(v):
    if v is None:
        return []
    return v if isinstance(v, list) else [v]


def as_str(v):
    if v is None:
        return ""
    if isinstance(v, list):
        return v[0] if v else ""
    return v


def section(body, name):
    m = re.search(r"^## " + re.escape(name) + r"[ \t]*\r?\n(.*?)(?=^## |\Z)",
                  body, re.S | re.M)
    return m.group(1) if m else None


def statement_hash(s):
    return hashlib.sha256(" ".join(s.split()).encode()).hexdigest()[:16]


def seal(path, text, h):
    """Insert statement_sha into the frontmatter (first build of a card)."""
    new = re.sub(r"\A(---\r?\n.*?)(\r?\n---\r?\n)",
                 lambda m: m.group(1) + "\nstatement_sha: " + h + m.group(2),
                 text, count=1, flags=re.S)
    path.write_text(new, encoding="utf-8")


def parse_attempts(body, rel, warnings):
    """Entries of the '## Attempts' section as dicts (date, pointer, outcome, text).
    An entry is a line starting with '- '; indented lines continue it.  Anything else
    in the section (a blank line, a line of prose) ends the current entry and is ignored.
    A malformed entry is reported as a warning and skipped."""
    text = section(body, "Attempts")
    if not text:
        return []
    out = parse_attempt_lines(text, rel, warnings)
    for a in out:
        if a["date"] >= ATTEMPT_FILES_FROM:
            warnings.append(f"{rel}: attempt of {a['date']} is written in the card; move it to "
                            f"ledger/attempts/<card id>-{a['date']}-<slug>.md")
    return out


def parse_attempt_lines(text, rel, warnings):
    """Attempt entries in a piece of text: a card's Attempts section or an attempt file."""
    entries, cur = [], None
    for line in text.splitlines():
        if line.startswith("- "):
            cur = [line.rstrip()]
            entries.append(cur)
        elif cur is not None and line[:1] in (" ", "\t") and line.strip():
            cur.append(line.strip())
        else:
            cur = None
    out = []
    for parts in entries:
        entry = " ".join(parts)
        m = ATTEMPT_RE.match(entry)
        if not m or m.group(3) not in ATTEMPT_OUTCOMES:
            warnings.append(f"{rel}: bad attempt line, want '- YYYY-MM-DD `file` "
                            f"**{'|'.join(ATTEMPT_OUTCOMES)}**: text', got: {entry[:80]}")
            continue
        date, ptr, outcome, txt = m.groups()
        if outcome != "stalled" and not re.search(r"\bS\d{4,5}\b", txt):
            warnings.append(f"{rel}: attempt of {date} is marked {outcome} but cites no card")
        if not ptr.startswith(EXTERNAL_PREFIXES) and not (REPO / ptr.split("#", 1)[0]).exists():
            warnings.append(f"{rel}: attempt pointer not found on disk: {ptr}")
        out.append(dict(date=date, pointer=ptr, outcome=outcome, text=txt.strip()))
    return out


def attempt_line(a):
    return f"{a['date']} **{a['outcome']}** `{a['pointer']}`: {a['text']}"


# --------------------------------------------------------------------------
# loading and validation
# --------------------------------------------------------------------------


def load_cards():
    cards, errors, warnings, sealed = {}, [], [], []
    def numeric(p):                        # numeric id order, so S32800 follows S4584
        m = re.match(r"S(\d+)", p.name)
        return (int(m.group(1)) if m else 10 ** 9, p.name)

    for p in sorted(CARDS.glob("*.md"), key=numeric):
        text = p.read_text(encoding="utf-8")
        rel = p.relative_to(REPO).as_posix()
        fm, body = parse_front(text)
        if fm is None:
            errors.append(f"{rel}: no YAML frontmatter")
            continue
        for k in REQUIRED:
            if k not in fm:
                errors.append(f"{rel}: missing field '{k}'")
        cid = as_str(fm.get("id"))
        if not ID_RE.match(cid):
            errors.append(f"{rel}: bad id '{cid}' (want S0000 or S00000 form)")
            continue
        if cid in cards:
            errors.append(f"{rel}: duplicate id {cid} (also {cards[cid]['file']})")
            continue
        if not (p.name.startswith(cid + "-") or p.name == cid + ".md"):
            errors.append(f"{rel}: filename must start with '{cid}-'")
        kind, status = as_str(fm.get("kind")), as_str(fm.get("status"))
        if kind not in KINDS:
            errors.append(f"{rel}: unknown kind '{kind}'")
        if status not in RANK:
            errors.append(f"{rel}: unknown status '{status}'")
        stmt = section(body, "Statement")
        if stmt is None or not stmt.strip():
            errors.append(f"{rel}: no '## Statement' section")
            stmt = ""
        h = statement_hash(stmt)
        old = as_str(fm.get("statement_sha"))
        if old and old != h:
            errors.append(f"{rel}: STATEMENT EDITED after sealing (sha {old} -> {h}). "
                          "Statements are immutable: revert the edit, or deprecate "
                          "this card and create a new one.")
        elif not old and stmt.strip():
            seal(p, text, h)
            sealed.append(cid)
        if status == "deprecated" and not as_str(fm.get("superseded_by")):
            errors.append(f"{rel}: deprecated without superseded_by")
        if status in ("proved", "refereed") and kind != "definition" \
                and not as_list(fm.get("proofs")):
            errors.append(f"{rel}: status {status} but no 'proofs' pointer")
        if status == "refereed" and kind != "definition" \
                and not as_list(fm.get("referees")):
            errors.append(f"{rel}: status refereed but no 'referees' pointer")
        if kind in OPEN_KINDS and status in ("proved", "refereed"):
            errors.append(f"{rel}: a {kind} cannot be {status}; make a theorem card")
        for ptr in as_list(fm.get("proofs")) + as_list(fm.get("referees")):
            if ptr.startswith(EXTERNAL_PREFIXES):
                continue
            target = REPO / ptr.split("#", 1)[0]
            if not target.exists():
                warnings.append(f"{rel}: pointer not found on disk: {ptr}")
        priority = as_str(fm.get("priority")) or "normal"
        if priority not in PRIORITIES:
            errors.append(f"{rel}: unknown priority '{priority}' (want {'/'.join(PRIORITIES)})")
            priority = "normal"                # report the error instead of crashing later
        if priority == "archived" and kind in OPEN_KINDS:
            errors.append(f"{rel}: an open {kind} cannot be archived; use priority parked")
        cards[cid] = dict(
            id=cid, file=rel, stem=p.stem, fm=fm, kind=kind, status=status, priority=priority,
            title=as_str(fm.get("title")), uses=as_list(fm.get("uses")),
            related=as_list(fm.get("related")), round=as_str(fm.get("round")),
            date=as_str(fm.get("date")), superseded_by=as_str(fm.get("superseded_by")),
            tags=as_list(fm.get("tags")), statement=stmt.strip(),
            attempts=parse_attempts(body, rel, warnings),
            assumes=as_list(fm.get("assumes")), concludes=as_list(fm.get("concludes")))
    load_attempt_files(cards, errors, warnings)
    for c in cards.values():
        check_lean(c, errors, warnings)
        for d in c["uses"] + c["related"]:
            if d not in cards:
                errors.append(f"{c['file']}: references unknown card {d}")
        if c["superseded_by"] and c["superseded_by"] not in cards:
            errors.append(f"{c['file']}: superseded_by unknown card {c['superseded_by']}")
        if c["id"] in c["uses"]:
            errors.append(f"{c['file']}: uses itself")
        check_reduction(c, cards, errors)
    return cards, errors, warnings, sealed


def load_attempt_files(cards, errors, warnings):
    """Add the attempts recorded in ledger/attempts/<card id>-<date>-<slug>.md to their cards.
    One file per pull request and card, so concurrent pull requests never edit the same file."""
    if not ATTEMPTS.is_dir():
        return
    for p in sorted(ATTEMPTS.glob("*.md")):
        if p.name == "README.md":
            continue
        rel = p.relative_to(REPO).as_posix()
        m = ATTEMPT_FILE_RE.match(p.name)
        if not m:
            errors.append(f"{rel}: bad attempt file name "
                          "(want '<card id>-YYYY-MM-DD-<slug>.md', slug in lower case)")
            continue
        cid = m.group(1)
        if cid not in cards:
            errors.append(f"{rel}: attempt file for unknown card {cid}")
            continue
        found = parse_attempt_lines(p.read_text(encoding="utf-8"), rel, warnings)
        if not found:
            warnings.append(f"{rel}: no attempt line found")
        have = {(a["date"], a["pointer"], a["outcome"]) for a in cards[cid]["attempts"]}
        for a in found:
            if (a["date"], a["pointer"], a["outcome"]) in have:
                warnings.append(f"{rel}: attempt of {a['date']} is also recorded on the card")
                continue
            cards[cid]["attempts"].append(a)
        cards[cid]["attempts"].sort(key=lambda a: a["date"])


def resolve_lean(name):
    """'Dicke.W.Pairing.w_theorem' -> (module file or None, declaration, is_public).
    The module is the longest prefix of the dotted name that is a .lean file."""
    parts = name.split(".")
    public = parts[0] in LEAN_PUBLIC
    root = LEAN_PUBLIC[parts[0]] if public else LEAN_ROOT
    for i in range(len(parts) - 1, 0, -1):
        f = root.joinpath(*parts[:i]).with_suffix(".lean")
        if f.is_file():
            return f, ".".join(parts[i:]), public
    return None, name, public


def check_lean(c, errors, warnings):
    """Parse and validate the `lean:` field; store entries on the card."""
    f, entries = c["file"], []
    for raw in as_list(c["fm"].get("lean")):
        m = LEAN_ENTRY_RE.match(raw.strip())
        names = [x.strip() for x in m.group(2).split(",") if x.strip()] if m else []
        if not m or not names:
            errors.append(f"{f}: bad lean entry '{raw}' (want 'proved|partial|defined: "
                          "Module.decl[, Module.decl] (which part)')")
            continue
        verdict, note = m.group(1), (m.group(3) or "").strip()
        if (verdict == "defined") != (c["kind"] == "definition"):
            errors.append(f"{f}: lean '{verdict}' on a {c['kind']} card "
                          "(definitions take 'defined', theorem-kinds 'proved' or 'partial')")
        if verdict == "partial" and not note:
            errors.append(f"{f}: lean 'partial' must say which part, in parentheses")
        if verdict == "proved" and c["status"] not in ("proved", "refereed"):
            errors.append(f"{f}: lean 'proved' but status {c['status']}; attach the proof and set proved")
        files = []
        for name in names:
            mod, decl, public = resolve_lean(name)
            report = warnings if public else errors
            if mod is None:
                report.append(f"{f}: lean module of '{name}' not found under "
                              f"{'the public library' if public else 'lean/'}")
                continue
            if not re.search(LEAN_DECL_RE.format(re.escape(decl)), mod.read_text(encoding="utf-8")):
                report.append(f"{f}: lean declaration '{decl}' not found in {mod.name} (from '{name}')")
            if not public:
                files.append(mod.relative_to(REPO).as_posix())
        entries.append(dict(verdict=verdict, names=names, note=note, files=files))
    c["lean"] = entries
    verdicts = [e["verdict"] for e in entries]
    c["lean_verdict"] = next((v for v in LEAN_VERDICTS if v in verdicts), "")


def check_reduction(c, cards, errors):
    """A reduction card: a theorem-kind card stating 'assumes (jointly) imply concludes'."""
    A, C = c["assumes"], c["concludes"]
    if not A and not C:
        return
    f = c["file"]
    if not A or not C:
        errors.append(f"{f}: 'assumes' and 'concludes' must both be given")
    if c["kind"] in OPEN_KINDS or c["kind"] == "definition":
        errors.append(f"{f}: a {c['kind']} cannot carry assumes/concludes; make a theorem card")
    for d in A + C:
        if d not in cards:
            errors.append(f"{f}: assumes/concludes unknown card {d}")
        elif d == c["id"]:
            errors.append(f"{f}: assumes/concludes itself")
        elif d in c["uses"]:
            errors.append(f"{f}: {d} is in assumes/concludes and in uses; a hypothesis or "
                          "conclusion of a reduction is not a dependency of its proof")
    for d in A:
        if d in cards and cards[d]["kind"] not in OPEN_KINDS:
            errors.append(f"{f}: assumes {d}, which is not a conjecture or question")
        if d in C:
            errors.append(f"{f}: {d} is both assumed and concluded")
    for d in C:
        if d in cards and cards[d]["kind"] == "definition":
            errors.append(f"{f}: concludes {d}, which is a definition")


# --------------------------------------------------------------------------
# effective status
# --------------------------------------------------------------------------
# A card's effective status is the weakest link of its dependency chain:
#   refuted / deprecated           -> itself
#   any dependency refuted/deprecated/tainted/in a cycle -> "tainted"
#   definition                     -> refereed (no proof to check)
#   conjecture / question          -> "open"
#   theorem-kinds                  -> min(own status, dependencies), where a
#                                     dependency that is "open" counts as stated
BAD = {"refuted", "deprecated", "tainted", "cycle"}


def rank_of(label):
    return RANK.get(label, RANK["stated"])


def compute_effective(cards, errors):
    eff = {}

    def visit(cid, stack):
        if cid in eff:
            return eff[cid]
        if cid in stack:
            errors.append("cycle: " + " -> ".join(stack[stack.index(cid):] + [cid]))
            return ("cycle", cid)
        c = cards[cid]
        if c["status"] in ("refuted", "deprecated"):
            eff[cid] = (c["status"], cid)
            return eff[cid]
        stack.append(cid)
        if c["kind"] == "definition":
            label = "refereed"
        elif c["kind"] in OPEN_KINDS:
            label = "open"
        else:
            label = c["status"]
        link = cid
        for d in c["uses"]:
            if d not in cards:
                continue
            dl, dlink = visit(d, stack)
            if dl in BAD:
                label, link = "tainted", (d if dl == "cycle" else dlink)
                break
            if label == "open":
                continue
            if rank_of(dl) < rank_of(label):
                label, link = ("stated" if dl == "open" else dl), dlink
        stack.pop()
        eff[cid] = (label, link)
        return eff[cid]

    for cid in cards:
        visit(cid, [])
    return eff


# --------------------------------------------------------------------------
# reports
# --------------------------------------------------------------------------


def wl(c):
    """Obsidian wikilink to a card, displayed as its id."""
    return f"[[{c['stem']}|{c['id']}]]"


def header(title):
    today = datetime.date.today().isoformat()
    return (f"# {title}\n\n_Generated by `ledger/build.py` on {today}. "
            "Do not edit; edit the cards in `ledger/cards/` and rebuild._\n\n")


def write_index(cards, eff):
    out = [header("Ledger index")]
    counts = {}
    for cid in cards:
        counts[eff[cid][0]] = counts.get(eff[cid][0], 0) + 1
    out.append(f"{len(cards)} cards. Effective status: " +
               ", ".join(f"{k} {v}" for k, v in sorted(counts.items())) + ". " +
               lean_summary(cards) + "\n\n")
    out.append("| id | kind | title | declared | effective | priority | lean | weakest link | uses | where |\n")
    out.append("|---|---|---|---|---|---|---|---|---|---|\n")
    for cid, c in cards.items():
        label, link = eff[cid]
        weak = "" if link == cid else wl(cards[link])
        uses = " ".join(wl(cards[d]) for d in c["uses"] if d in cards)
        pri = "" if c["priority"] == "normal" else c["priority"]
        out.append(f"| {wl(c)} | {c['kind']} | {c['title']} | {c['status']} | "
                   f"**{label}** | {pri} | {lean_cell(c)} | {weak} | {uses} | `{c['round']}` |\n")
    (ROOT / "INDEX.md").write_text("".join(out), encoding="utf-8")


def lean_names(c):
    return " ".join(f"`{n}`" for e in c["lean"] for n in e["names"])


def lean_cell(c):
    return f"{c['lean_verdict']} {lean_names(c)}" if c["lean_verdict"] else ""


def lean_summary(cards):
    n = {v: sum(1 for c in cards.values() if c["lean_verdict"] == v) for v in LEAN_VERDICTS}
    return f"Lean: proved {n['proved']}, partial {n['partial']}, defined {n['defined']}."


def write_formalized(out, cards):
    out.append("## Formalized\n\n")
    out.append("Cards whose `lean:` field names a kernel-checked declaration of the private Lean "
               "project `lean/` (axioms audited in `lean/Dicke/Audit.lean` and "
               "`lean/Dicke/W/Audit.lean`: only propext, Classical.choice, Quot.sound) or of the "
               "public library (`LeanProofs`). `proved`: the Statement is the theorem's conclusion. "
               "`partial`: only the part in parentheses is formalized. `defined`: the Lean "
               "counterpart of a definition. The field does not change a card's status; a Lean "
               "module may also be cited under `referees:` (the kernel as referee). "
               + lean_summary(cards) + "\n\n")
    for verdict, title in (("proved", "Proved in Lean"), ("partial", "Partially formalized"),
                           ("defined", "Definitions with a Lean counterpart")):
        out.append(f"### {title}\n\n")
        rows = []
        for c in cards.values():
            for e in c["lean"]:
                if e["verdict"] != verdict:
                    continue
                s = f"{wl(c)} **{c['title']}**: " + ", ".join(f"`{n}`" for n in e["names"])
                if e["note"]:
                    s += f" ({e['note']})"
                rows.append(s)
        out.extend(f"- {r}\n" for r in rows) if rows else out.append("_none_\n")
        out.append("\n")


def is_open(c):
    return c["kind"] in OPEN_KINDS and c["status"] in ("stated", "claimed")


def reduction_edges(cards, eff, settled_only):
    """hypothesis -> [(conclusion, reduction card)], over reduction cards that are not
    tainted; with settled_only, over those whose effective status is proved or refereed."""
    out = {}
    for rid, r in cards.items():
        if not r["assumes"] or eff[rid][0] in BAD:
            continue
        if settled_only and rank_of(eff[rid][0]) < SETTLED:
            continue
        for a in r["assumes"]:
            for c in r["concludes"]:
                if a in cards and c in cards:
                    out.setdefault(a, []).append((c, rid))
    return out


def bfs(edges, src):
    """Shortest reduction paths from src: target -> [(reduction, conclusion), ...]."""
    paths, queue = {src: []}, [src]
    while queue:
        x = queue.pop(0)
        for c, rid in edges.get(x, []):
            if c not in paths:
                paths[c] = paths[x] + [(rid, c)]
                queue.append(c)
    return paths


def all_chains(edges, concl, src, targets):
    """Every simple reduction chain from src that ends at a card in targets, by depth-first
    search; a chain may run on past one target to another.  A chain that one of its own
    reduction cards shortcuts (the card also concludes a later card of the chain) is
    padding and is skipped.  Returns (chains, capped): at most CHAIN_CAP chains, capped
    when the cap or the search budget was hit.  concl: reduction card -> its concludes."""
    found, budget = [], [DFS_BUDGET]

    def dfs(x, path, seen):
        for c, rid in edges.get(x, []):
            budget[0] -= 1
            if budget[0] < 0 or len(found) >= CHAIN_CAP:
                return
            if c in seen or any(c in concl[r] for r, _ in path):
                continue
            step = path + [(rid, c)]
            if c in targets:
                found.append(step)
            dfs(c, step, seen | {c})

    dfs(src, [], {src})
    return found, (budget[0] < 0 or len(found) >= CHAIN_CAP)


def chain_settled(path, eff):
    return all(rank_of(eff[rid][0]) >= SETTLED for rid, _ in path)


def compute_weights(cards, eff):
    """One record per open non-parked card: every reduction chain from it to a final goal
    card and to a milestone card, and the open cards it would settle.  A goal card that
    itself reaches another goal card is an intermediate; goal chains are measured to the
    goal cards that reach no other.  Chain length is reported, never used to rank."""
    strong, weak = reduction_edges(cards, eff, True), reduction_edges(cards, eff, False)
    goals = [cid for cid, c in cards.items() if c["priority"] == "goal"]
    reach = {g: bfs(weak, g) for g in goals}
    final = {g for g in goals if not any(h != g and h in reach[g] for h in goals)}
    milestones = {cid for cid, c in cards.items() if c["priority"] == "milestone"}
    concl = {rid: set(r["concludes"]) for rid, r in cards.items() if r["assumes"]}
    rows = []
    for cid, c in cards.items():
        if not is_open(c) or c["priority"] == "parked":
            continue
        ps, pw = bfs(strong, cid), bfs(weak, cid)
        groups = {}
        for name, targets in (("goal", final - {cid}), ("milestone", milestones - {cid})):
            found, capped = all_chains(weak, concl, cid, targets)
            chains = sorted(((p, chain_settled(p, eff)) for p in found),
                            key=lambda ps_: (not ps_[1], len(ps_[0])))
            groups[name] = (chains, capped)
        chains = groups["goal"][0] + groups["milestone"][0]
        if cid in final or any(s for _, s in chains):
            conn = 0                           # a chain with every reduction proved or refereed
        elif chains:
            conn = 1                           # only chains through an unproved reduction
        else:
            conn = 2                           # no chain to a goal or milestone
        settles = [(d, d in ps) for d in pw if d != cid and is_open(cards[d])]
        rows.append(dict(id=cid, final=cid in final, groups=groups, conn=conn,
                         settles=sorted(settles)))
    for r in rows:                         # open cards that would settle this one
        r["implied_by"] = sorted(q["id"] for q in rows if r["id"] in [d for d, _ in q["settles"]])
    order = {p: i for i, p in enumerate(PRIORITIES)}
    rows.sort(key=lambda r: (order[cards[r["id"]]["priority"]], not r["final"], r["conn"],
                             -len(r["settles"]), r["id"]))
    return rows


def chain_text(cards, eff, cid, path):
    steps, prev = [], cid
    for rid, concl in path:
        others = [a for a in cards[rid]["assumes"] if a != prev and a in cards]
        joint = (", jointly with " + " ".join(wl(cards[a]) for a in others)) if others else ""
        steps.append(f"{wl(cards[rid])} ({eff[rid][0]}{joint}) -> {wl(cards[concl])}")
        prev = concl
    return f"{len(path)} hop{'s' if len(path) > 1 else ''}: " + "; ".join(steps)


def group_text(cards, eff, cid, label, chains, capped):
    """'3 chains to the goal (hops: 1, 2, 4; 2 with every reduction proved or refereed): ...'"""
    hops = ", ".join(str(h) for h in sorted({len(p) for p, _ in chains}))
    good = sum(1 for _, s in chains if s)
    n = len(chains)
    head = (f"{n} chain{'s' if n > 1 else ''} to {label} (hops: {hops}; "
            f"{good} with every reduction proved or refereed"
            + (f"; listing stopped at {n}" if capped else "") + ")")
    return head + ": " + " | ".join(chain_text(cards, eff, cid, p) for p, _ in chains)


def write_weights(out, cards, eff, rows):
    out.append("## Weights\n\n")
    out.append("Open non-parked cards with every reduction chain from them to a final "
               "`priority: goal` card and to a `priority: milestone` card (a statement worth "
               "proving in its own right, whether or not it reaches the goal). A chain is a "
               "sequence of reduction cards (`assumes`/`concludes`), written "
               "`reduction (effective status) -> conclusion`; hops counts the reduction cards. "
               "Chains of every length are listed and length is never used to rank: an "
               "interesting statement usually sits several open steps from the goal. A chain that "
               "one of its own reduction cards shortcuts (the card also concludes a later card of "
               "the chain) is padding and is not listed. "
               "Order: priority (goal, milestone, high, normal); within a priority, cards with a "
               "chain whose reductions are all proved or refereed, then cards whose chains all "
               "pass through a reduction that is only stated or claimed, then cards with no chain; "
               "then cards that would settle more open cards first. Within a card, chains whose "
               "reductions are all proved or refereed come first. "
               "Under 'would settle', `*` marks a card reached only through a reduction that is not proved. "
               "'Implied by' lists the open cards that would settle this one: a card with no chain "
               "that is implied by a card with a chain is necessary for that route.\n\n")
    if not rows:
        out.append("_none_\n\n")
        return
    for r in rows:
        c = cards[r["id"]]
        s = f"{wl(c)} **{c['title']}** (priority {c['priority']}): "
        parts = ["final goal"] if r["final"] else []
        for name, label in (("goal", "the goal"), ("milestone", "a milestone")):
            chains, capped = r["groups"][name]
            if chains:
                parts.append(group_text(cards, eff, r["id"], label, chains, capped))
        s += ". ".join(parts) if parts else "no chain to a goal or milestone"
        if r["settles"]:
            s += ". Would settle: " + " ".join(wl(cards[d]) + ("" if ok else "*")
                                               for d, ok in r["settles"])
        if r["implied_by"]:
            s += ". Implied by: " + " ".join(wl(cards[d]) for d in r["implied_by"])
        out.append(f"- {s}\n")
    out.append("\n")


def write_frontier(cards, eff, errors, warnings, rows):
    out = [header("Frontier")]
    out.append("Working on one card: read its dossier `ledger/dossiers/dossier-<id>.md` instead "
               "of this file. Stating a new card: search `ledger/OBJECTS.md` and the object "
               "indexes it lists.\n\n")

    def block(title, items, note=""):
        out.append(f"## {title}\n\n")
        if note:
            out.append(note + "\n\n")
        if not items:
            out.append("_none_\n\n")
        else:
            out.extend(f"- {it}\n" for it in items)
            out.append("\n")

    def row(c, extra=""):
        s = f"{wl(c)} **{c['title']}** ({c['kind']}, `{c['round']}`)"
        return s + (f" — {extra}" if extra else "")

    block("Errors", errors,
          "Fix these before trusting anything below.") if errors else None
    goal_links = [
        f"{c['title']} ([{c['id']}](cards/{c['stem']}.md), "
        f"[known reductions](dossiers/dossier-{c['id']}.md))"
        for c in cards.values() if c["priority"] == "goal" and is_open(c)
    ]
    block("Open project goals", goal_links)
    if warnings:
        block("Warnings", warnings)

    tainted = [row(c, f"weakest link {wl(cards[eff[cid][1]])} is {eff[eff[cid][1]][0] if eff[cid][1] in eff else '?'}")
               for cid, c in cards.items() if eff[cid][0] == "tainted"]
    block("Tainted: depends on something refuted or deprecated", tainted,
          "Repair the chain (new card for the dependency) or deprecate these.")

    write_weights(out, cards, eff, rows)

    def deps_settled(c):
        return all(d in cards and eff[d][0] not in BAD and
                   (eff[d][0] == "refereed" or rank_of(eff[d][0]) >= SETTLED)
                   for d in c["uses"])

    order = {p: i for i, p in enumerate(PRIORITIES)}
    ready = [row(c, f"priority {c['priority']}")
             for cid, c in sorted(cards.items(), key=lambda kv: order[kv[1]["priority"]])
             if c["kind"] in OPEN_KINDS and c["status"] == "stated" and deps_settled(c)
             and c["priority"] != "parked"]
    block("Ready to attack: open conjectures and questions whose dependencies are settled", ready,
          "Sorted by priority (goal, high, normal). Parked cards are listed at the end.")

    blocked = []
    for cid, c in cards.items():
        if c["kind"] in OPEN_KINDS and c["status"] == "stated" and not deps_settled(c) \
                and eff[cid][0] != "tainted" and c["priority"] != "parked":
            weak = [wl(cards[d]) + f" ({eff[d][0]})" for d in c["uses"]
                    if d in cards and not (eff[d][0] == "refereed" or rank_of(eff[d][0]) >= SETTLED)]
            blocked.append(row(c, "waiting on " + ", ".join(weak)))
    block("Open but blocked: a dependency is itself unsettled", blocked)

    attempted = []
    for cid, c in sorted(cards.items(), key=lambda kv: -len(kv[1]["attempts"])):
        if not (is_open(c) and c["priority"] != "parked" and c["attempts"]):
            continue
        tally = {}
        for a in c["attempts"]:
            tally[a["outcome"]] = tally.get(a["outcome"], 0) + 1
        last = max(a["date"] for a in c["attempts"])
        attempted.append(row(c, f"{len(c['attempts'])} attempts, last {last}: "
                                + ", ".join(f"{k} {v}" for k, v in sorted(tally.items()))))
    block("Attempts recorded on open cards", attempted,
          "Most-attempted first, from `ledger/attempts/` and each card's `## Attempts` section; "
          "the lines themselves "
          f"are in the card's dossier. Attempts are logged from {ATTEMPTS_SINCE}: an open card "
          "missing here has no reported attempt since then, not necessarily none before.")

    sorry = [row(c) for cid, c in cards.items()
             if c["kind"] not in OPEN_KINDS and c["kind"] != "definition"
             and c["status"] == "stated"]
    block("Statements without a proof (the `sorry` list)", sorry,
          "Theorem-kind cards whose proof has not been attached.")

    claimed = [row(c) for cid, c in cards.items() if c["status"] == "claimed"]
    block("Claimed: someone is working on it", claimed)

    conditional = [row(c, f"rests on {wl(cards[eff[cid][1]])} ({eff[eff[cid][1]][0]})")
                   for cid, c in cards.items()
                   if c["kind"] not in OPEN_KINDS and c["kind"] != "definition"
                   and c["status"] in ("proved", "refereed")
                   and eff[cid][0] in ("stated", "claimed")]
    block("Conditional: declared proved, but a dependency is only stated/claimed", conditional,
          "These are 'proved modulo X'. They become unconditional when X does.")

    referee = [row(c, f"declared proved; chain bottoms out at {wl(cards[eff[cid][1]])}"
                      if eff[cid][1] != cid else "declared proved")
               for cid, c in cards.items()
               if c["kind"] != "definition" and c["status"] == "proved"
               and eff[cid][0] == "proved" and c["priority"] != "archived"]
    block("Proved, awaiting a referee", referee,
          "A referee file in `referees:` and status `refereed` close these.")

    weakened = [row(c, f"declared refereed, effective {eff[cid][0]} via {wl(cards[eff[cid][1]])}")
                for cid, c in cards.items()
                if c["status"] == "refereed" and c["kind"] != "definition"
                and eff[cid][0] not in ("refereed", "tainted")]
    block("Refereed cards resting on unrefereed dependencies", weakened)

    parked = [row(c) for cid, c in cards.items()
              if c["priority"] == "parked" and c["status"] in ("stated", "claimed")]
    block("Parked: open, but deliberately not on the frontier", parked,
          "Kept so nobody re-discovers them; see each card's History for why.")

    archived = [row(c) for cid, c in sorted(cards.items())
                if c["priority"] == "archived" and c["status"] not in ("refuted", "deprecated")]
    block("Archived: true results on an abandoned route", archived,
          "Correct and kept for the record, but their route is closed (see each card's History). "
          "Cite them freely; they are not offered for refereeing or extension.")

    write_formalized(out, cards)

    (ROOT / "FRONTIER.md").write_text("".join(out), encoding="utf-8")


COLORS = {  # effective status -> (fill, stroke)
    "refereed": ("#b7e4b7", "#2e7d32"),
    "proved": ("#bcd8f5", "#1565c0"),
    "claimed": ("#fff3b0", "#b08900"),
    "stated": ("#e0e0e0", "#616161"),
    "open": ("#ffffff", "#616161"),
    "tainted": ("#ffd59e", "#e65100"),
    "refuted": ("#f5b7b1", "#b71c1c"),
    "deprecated": ("#f5b7b1", "#b71c1c"),
    "cycle": ("#f5b7b1", "#b71c1c"),
}


def lean_mark(c):
    """Suffix for graph labels: [Lean] for proved/defined, [Lean partial] for partial."""
    v = c["lean_verdict"]
    return "" if not v else (" [Lean partial]" if v == "partial" else " [Lean]")


def mermaid_label(c):
    t = (c["title"].replace('"', "'").replace("<=", "≤").replace(">=", "≥")
         .replace("<", "‹").replace(">", "›").replace("#", ""))
    return f'{c["id"]}["{c["id"]} {t}{lean_mark(c)}"]'


def write_graph(cards, eff):
    out = [header("Dependency graph")]
    out.append("Arrows point from a card to the cards whose proofs use it. "
               "Dotted arrows are `related:` (no logical dependency). "
               "Thick arrows are reductions: hypothesis to reduction card to conclusion "
               "(`assumes`/`concludes`; purple and bold in `graph.dot`). "
               "Colour = effective status: green refereed, blue proved, yellow claimed, "
               "grey stated, white open, orange tainted, red refuted/deprecated. "
               "A label ending in [Lean] has its Statement kernel-checked (field `lean:`), "
               "[Lean partial] a part of it; in `graph.dot` these nodes have a double border.\n\n")
    out.append("```mermaid\ngraph LR\n")
    for cid, c in cards.items():
        out.append(f"  {mermaid_label(c)}:::{eff[cid][0]}\n")
    for cid, c in cards.items():
        for d in c["uses"]:
            if d in cards:
                out.append(f"  {d} --> {cid}\n")
        for d in c["related"]:
            if d in cards:
                out.append(f"  {d} -.-> {cid}\n")
        for d in c["assumes"]:
            if d in cards:
                out.append(f"  {d} ==> {cid}\n")
        for d in c["concludes"]:
            if d in cards:
                out.append(f"  {cid} ==> {d}\n")
    for label, (fill, stroke) in COLORS.items():
        out.append(f"  classDef {label} fill:{fill},stroke:{stroke},color:#000\n")
    out.append("```\n")
    (ROOT / "GRAPH.md").write_text("".join(out), encoding="utf-8")

    dot = ["digraph ledger {\n  rankdir=LR; node [shape=box, style=filled, fontname=Helvetica];\n"]
    for cid, c in cards.items():
        fill, stroke = COLORS[eff[cid][0]]
        t = c["title"].replace('"', "'") + lean_mark(c)
        per = ", peripheries=2" if c["lean_verdict"] else ""
        dot.append(f'  {cid} [label="{cid}\\n{t}", fillcolor="{fill}", color="{stroke}"{per}];\n')
    for cid, c in cards.items():
        for d in c["uses"]:
            if d in cards:
                dot.append(f"  {d} -> {cid};\n")
        for d in c["related"]:
            if d in cards:
                dot.append(f"  {d} -> {cid} [style=dotted, arrowhead=none];\n")
        for d in c["assumes"]:
            if d in cards:
                dot.append(f'  {d} -> {cid} [style=bold, color="#6a1b9a"];\n')
        for d in c["concludes"]:
            if d in cards:
                dot.append(f'  {cid} -> {d} [style=bold, color="#6a1b9a"];\n')
    dot.append("}\n")
    (ROOT / "graph.dot").write_text("".join(dot), encoding="utf-8")


# --------------------------------------------------------------------------
# object indexes and dossiers: reading the ledger along the DAG
# --------------------------------------------------------------------------
# An agent working on one card should not have to read INDEX.md or FRONTIER.md.
#   ledger/dossiers/dossier-<id>.md   one per live card: its statement, its reduction
#                                     chains, what it rests on, what uses it, and the
#                                     refuted and deprecated cards linked to it
#   ledger/objects/object-<id>.md     one per definition card: every card about that
#                                     object, refuted and deprecated ones included
#   ledger/OBJECTS.md                 the table of object indexes
LIST_CAP = 80           # rows per list in a dossier or in OBJECTS.md
STATEMENT_CAP = 25      # direct dependencies whose Statement a dossier quotes
OBJECT_GROUPS = [       # effective status -> section title, in reading order
    ("open", "Open: conjectures and questions"),
    ("stated", "Stated: no proof attached, or resting on an open card"),
    ("claimed", "Claimed"),
    ("tainted", "Tainted"),
    ("proved", "Proved, not refereed"),
    ("refereed", "Refereed"),
    ("refuted", "Refuted: do not state these again"),
    ("deprecated", "Deprecated: withdrawn statements"),
]


BIG_INDEX = 200         # an object index above this many cards is also split by tag
TAG_CAP = 40            # OBJECTS.md lists twice this many tags
TAG_MIN, TAG_MAX = 15, 200   # a tag gets a page when this many cards of the index carry it
TAG_PAGES = 30          # tag pages per big object index, most frequent tags first
TAG_STOP = {            # kind and status words: no topic, so no page
    "open", "conjecture", "question", "definition", "computation", "reduction", "theorem",
    "lemma", "proposition", "refuted", "deprecated", "successor",
}


def topic_tags(c):
    """A card's tags as topic keys: lower-cased, without round labels and kind or status words."""
    out = {}
    for t in c["tags"]:
        k = t.strip().lower()
        if k and k not in TAG_STOP and not re.match(r"round\d+$", k):
            out[k] = True
    return list(out)


def status_groups(out, cards, eff, rows):
    """Append rows = [(card, inherited)] grouped by effective status, dead cards last."""
    for label, title in OBJECT_GROUPS:
        group = [(cid, inh) for cid, inh in rows if eff[cid][0] == label]
        if not group:
            continue
        out.append(f"## {title} ({len(group)})\n\n")
        out.extend(f"- {card_row(cards, eff, cid, inh)}\n" for cid, inh in group)
        out.append("\n")


def view_header(title):
    """Header without a date, so that an unchanged view is byte-identical across builds."""
    return (f"# {title}\n\n_Generated by `ledger/build.py`. Do not edit; edit the cards in "
            "`ledger/cards/` and rebuild._\n\n")


def tag_counts(cards, ids):
    """[(tag, number of the given cards carrying it)], most frequent first."""
    counts = {}
    for cid in ids:
        for t in dict.fromkeys(cards[cid]["tags"]):
            counts[t] = counts.get(t, 0) + 1
    return sorted(counts.items(), key=lambda kv: (-kv[1], kv[0]))


def uniq(ids, cards):
    """ids without repeats, in order, keeping only the ids of existing cards."""
    return [d for d in dict.fromkeys(ids) if d in cards]


def is_dead(c):
    return c["status"] in ("refuted", "deprecated")


def compute_objects(cards):
    """card -> (definitions it is about, inherited).  A card is about the definition
    cards it lists in `uses`.  A card that lists none inherits the definitions of the
    cards it uses (inherited = True), so every card with a dependency lands in an index."""
    memo = {}

    def visit(cid, stack):
        if cid in memo:
            return memo[cid]
        if cid in stack:                       # a cycle is already reported as an error
            return ((), True)
        deps = uniq(cards[cid]["uses"], cards)
        direct = [d for d in deps if cards[d]["kind"] == "definition"]
        if direct:
            memo[cid] = (tuple(direct), False)
            return memo[cid]
        stack.add(cid)
        acc = {}
        for d in deps:
            for o in visit(d, stack)[0]:
                acc[o] = True
        stack.discard(cid)
        memo[cid] = (tuple(acc), True)
        return memo[cid]

    for cid in cards:
        visit(cid, set())
    return memo


def object_members(cards, objects):
    """definition -> [(card about it, inherited)], in card order."""
    members = {}
    for cid in cards:
        ids, inherited = objects[cid]
        for o in ids:
            members.setdefault(o, []).append((cid, inherited))
    return members


def card_row(cards, eff, cid, inherited=False):
    """'[[S0017]] **refereed** title (theorem, priority high, declared proved)'"""
    c, label = cards[cid], eff[cid][0]
    notes = [c["kind"]]
    if c["priority"] != "normal":
        notes.append("priority " + c["priority"])
    if c["kind"] not in OPEN_KINDS and c["kind"] != "definition" and c["status"] != label:
        notes.append("declared " + c["status"])
    if inherited:
        notes.append("inherited")
    s = f"{wl(c)} **{label}** {c['title']} ({', '.join(notes)})"
    if c["superseded_by"] in cards:
        s += f", superseded by {wl(cards[c['superseded_by']])}"
    return s


def capped(lines):
    if len(lines) <= LIST_CAP:
        return lines
    return lines[:LIST_CAP] + [f"and {len(lines) - LIST_CAP} more"]


def bullets(out, lines, empty="_none_"):
    if lines:
        out.extend(f"- {x}\n" for x in capped(lines))
    else:
        out.append(empty + "\n")
    out.append("\n")


def clear_generated(folder, pattern):
    """Empty a folder of generated files (only files this builder names)."""
    folder.mkdir(exist_ok=True)
    for p in folder.glob(pattern):
        p.unlink()


def write_objects(cards, eff, objects, members):
    folder = ROOT / "objects"
    clear_generated(folder, "object-S*.md")
    table, tagpages = [], {}           # tagpages: (definition, tag) -> (page name, cards)
    for oid, c in cards.items():
        if c["kind"] != "definition" or oid not in members:
            continue
        rows = members[oid]
        counts = {}
        for cid, _ in rows:
            counts[eff[cid][0]] = counts.get(eff[cid][0], 0) + 1
        out = [view_header(f"Object index: {oid} {c['title']}")]
        out.append(f"Every card about {wl(c)}: the cards that list it in `uses`, and the cards "
                   "that list no definition and inherit this one from the cards they use "
                   f"(marked inherited). {len(rows)} cards: "
                   + ", ".join(f"{k} {v}" for k, v in sorted(counts.items())) + ". "
                   "Search this page before stating a new card about this object. Refuted and "
                   "deprecated cards come last.\n\n")
        if len(rows) > BIG_INDEX:
            by_tag = {}
            for cid, inh in rows:
                for t in topic_tags(cards[cid]):
                    by_tag.setdefault(t, []).append((cid, inh))
            banded = sorted(((t, m) for t, m in by_tag.items() if TAG_MIN <= len(m) <= TAG_MAX),
                            key=lambda kv: (-len(kv[1]), kv[0]))[:TAG_PAGES]
            links, slugs = [], set()
            for t, m in banded:
                slug = re.sub(r"[^a-z0-9]+", "-", t).strip("-")
                if not slug or slug in slugs:
                    continue
                slugs.add(slug)
                name = f"object-{oid}--{slug}"
                page = [view_header(f"Object index: {oid} {c['title']}, tag {t}")]
                page.append(f"The {len(m)} cards of [[object-{oid}]] tagged `{t}` (case ignored), "
                            "by effective status. Refuted and deprecated cards come last.\n\n")
                status_groups(page, cards, eff, m)
                (folder / f"{name}.md").write_text("".join(page), encoding="utf-8")
                tagpages[(oid, t)] = (name, len(m))
                links.append(f"[[{name}|{t}]] ({len(m)})")
            out.append("This index is too long to read in one pass. Read the page of the tag you "
                       "need instead: " + ", ".join(links) + f". A tag has a page when {TAG_MIN} to "
                       f"{TAG_MAX} cards of this index carry it; round labels and kind or status "
                       "words have none.\n\n")
        out.append("## Definition\n\n" + c["statement"] + "\n\n")
        status_groups(out, cards, eff, rows)
        (folder / f"object-{oid}.md").write_text("".join(out), encoding="utf-8")
        dead = counts.get("refuted", 0) + counts.get("deprecated", 0)
        table.append(f"| {wl(c)} | {c['title']} | {len(rows)} | {counts.get('open', 0)} | "
                     f"{dead} | [[object-{oid}]] |\n")

    out = [view_header("Object indexes")]
    out.append("One index per definition card that some card is about: "
               "`ledger/objects/object-<id>.md`. A card is about the definitions it lists in "
               "`uses`; a card that lists none inherits the definitions of the cards it uses. "
               "Before stating a new card, search the index of each object it involves, the "
               "shortest first. Refuted and deprecated cards are in the indexes, so a statement "
               "that already failed is found there.\n\n")
    out.append("| definition | title | cards | open | refuted or deprecated | index |\n")
    out.append("|---|---|---|---|---|---|\n")
    out.extend(table)
    out.append("\n")
    unused = [cid for cid, c in cards.items() if c["kind"] == "definition" and cid not in members]
    if unused:
        out.append("## Definitions no card is about\n\n")
        bullets(out, [card_row(cards, eff, d) for d in unused])
    homeless = [cid for cid, c in cards.items() if c["kind"] != "definition" and not objects[cid][0]]
    if homeless:
        out.append(f"## Cards in no object index ({len(homeless)})\n\n"
                   "No definition is reachable through their `uses`. Add the definitions the "
                   "statement is about to `uses` (frontmatter is not sealed).\n\n")
        bullets(out, [card_row(cards, eff, d) for d in homeless])
    tags = tag_counts(cards, list(cards))
    out.append(f"## Tags ({len(tags)} in use)\n\n"
               "Most frequent first, with the number of cards carrying each.\n\n"
               + ", ".join(f"{t} ({k})" for t, k in tags[:2 * TAG_CAP]) + "\n")
    (ROOT / "OBJECTS.md").write_text("".join(out), encoding="utf-8")
    return len(table), tagpages


def has_dossier(c):
    """Live cards: open and not parked, or marked goal or milestone."""
    if is_dead(c):
        return False
    if is_open(c):
        return c["priority"] != "parked"
    return c["priority"] in ("goal", "milestone")


def cone_depths(cards, cid):
    """card in the `uses` cone of cid -> its distance from cid, nearest first."""
    depth, queue = {cid: 0}, [cid]
    while queue:
        x = queue.pop(0)
        for d in uniq(cards[x]["uses"], cards):
            if d not in depth:
                depth[d] = depth[x] + 1
                queue.append(d)
    del depth[cid]
    return depth


def write_dossiers(cards, eff, rows, objects, members, tagpages):
    folder = ROOT / "dossiers"
    clear_generated(folder, "dossier-S*.md")
    used_by, related_by, red_in, red_out, replaces = {}, {}, {}, {}, {}
    for cid, c in cards.items():
        for d in uniq(c["uses"], cards):
            used_by.setdefault(d, []).append(cid)
        for d in uniq(c["related"], cards):
            related_by.setdefault(d, []).append(cid)
        for d in uniq(c["concludes"], cards):
            red_in.setdefault(d, []).append(cid)
        for d in uniq(c["assumes"], cards):
            red_out.setdefault(d, []).append(cid)
        if c["superseded_by"] in cards:
            replaces.setdefault(c["superseded_by"], []).append(cid)
    weight = {r["id"]: r for r in rows}

    def row(d):
        return card_row(cards, eff, d)

    def links(ids):
        return " ".join(wl(cards[d]) for d in uniq(ids, cards))

    n = 0
    for cid, c in cards.items():
        if not has_dossier(c):
            continue
        label, link = eff[cid]
        out = [view_header(f"Dossier: {cid} {c['title']}")]
        out.append("Start here when you work on this card. It collects what the ledger's graph "
                   "says about it, so that `INDEX.md` and `FRONTIER.md` need not be read. Before "
                   "stating a new card, search the object indexes listed at the end.\n\n")

        out.append("## The card\n\n")
        facts = [f"file `{c['file']}`", f"kind {c['kind']}", f"declared {c['status']}",
                 f"effective {label}" + (f" (weakest link {wl(cards[link])})" if link != cid else ""),
                 f"priority {c['priority']}", f"round `{c['round']}`"]
        if c["tags"]:
            facts.append("tags " + ", ".join(c["tags"]))
        out.append(f"{wl(c)}: " + "; ".join(facts) + ".\n\n")
        out.append("### Statement\n\n" + c["statement"] + "\n\n")

        out.append("## Attempts so far\n\n"
                   "Methods already tried on this card that did not settle it. Read the notes "
                   "before taking the same route.\n\n")
        bullets(out, [attempt_line(a) for a in sorted(c["attempts"], key=lambda a: a["date"],
                                                      reverse=True)],
                f"_none recorded. Attempts are logged from {ATTEMPTS_SINCE}; for earlier work "
                f"read the card's History and the README of `{c['round']}`._")
        hops = [a for rid in red_in.get(cid, []) for a in cards[rid]["assumes"]] \
            + [d for rid in red_out.get(cid, []) for d in cards[rid]["concludes"]]
        nearby = [f"{wl(cards[d])}: {attempt_line(a)}" for d in uniq(hops, cards) if d != cid
                  for a in cards[d]["attempts"]]
        if nearby:
            out.append("### On cards one reduction away\n\n")
            bullets(out, nearby)

        out.append("## Chains to the goal and to milestones\n\n")
        r = weight.get(cid)
        if r is None:
            out.append("Not an open card, so no reduction chains are computed from it.\n\n")
        else:
            lines = ["this card is a final goal"] if r["final"] else []
            for name, target in (("goal", "the goal"), ("milestone", "a milestone")):
                chains, stopped = r["groups"][name]
                for p, ok in chains:
                    lines.append(f"to {target}, {chain_text(cards, eff, cid, p)}"
                                 + ("" if ok else " (passes through a reduction that is not proved)"))
                if stopped:
                    lines.append(f"the listing of chains to {target} stopped at {len(chains)}")
            bullets(out, lines, "No chain of reduction cards leads from this card to a goal or a milestone.")
            if r["settles"]:
                out.append("Proving it would settle: "
                           + " ".join(wl(cards[d]) + ("" if ok else "*") for d, ok in r["settles"])
                           + " (`*`: only through a reduction that is not proved).\n\n")
            if r["implied_by"]:
                out.append("Open cards that would settle it: " + links(r["implied_by"]) + ".\n\n")

        depth = cone_depths(cards, cid)
        direct = [d for d in depth if depth[d] == 1]
        deeper = [d for d in depth if depth[d] > 1]
        out.append(f"## What it rests on ({len(depth)} cards in the `uses` cone)\n\n")
        if not direct:
            out.append("_nothing: `uses` is empty_\n\n")
        for d in direct[:STATEMENT_CAP]:
            out.append(f"### {row(d)}\n\n{cards[d]['statement']}\n\n")
        rest = direct[STATEMENT_CAP:] + deeper
        if rest:
            out.append(f"### Further cards of the cone ({len(rest)})\n\n")
            bullets(out, [f"depth {depth[d]}: {row(d)}" for d in rest])

        out.append("## What uses it\n\n")
        bullets(out, [row(d) for d in used_by.get(cid, []) if not is_dead(cards[d])],
                "_no live card lists it in `uses`_")

        out.append("## Reductions\n\n")
        lines = [f"into it: {row(rid)}; assumes {links(cards[rid]['assumes'])}"
                 for rid in red_in.get(cid, []) if not is_dead(cards[rid])]
        lines += [f"out of it: {row(rid)}; assumes {links(cards[rid]['assumes'])}; "
                  f"concludes {links(cards[rid]['concludes'])}"
                  for rid in red_out.get(cid, []) if not is_dead(cards[rid])]
        bullets(out, lines, "_no live reduction card names it_")

        rel = uniq(c["related"] + related_by.get(cid, []), cards)
        out.append("## Related\n\n")
        bullets(out, [row(d) for d in rel if not is_dead(cards[d])])

        near = uniq(used_by.get(cid, []) + rel + replaces.get(cid, []) + red_in.get(cid, [])
                    + red_out.get(cid, []) + list(depth), cards)
        out.append("## Dead ends nearby\n\n"
                   "Refuted and deprecated cards linked to this one. Read their Evidence before "
                   "trying the same statement.\n\n")
        bullets(out, [row(d) for d in near if is_dead(cards[d])],
                "_none linked; the object indexes below list every refuted card about the same objects_")

        out.append("## Object indexes\n\n"
                   "Every card about the same objects, refuted ones included. Search these before "
                   "stating a new card; the shortest index is the most specific.\n\n")
        objs = sorted(objects[cid][0], key=lambda o: len(members.get(o, [])))
        lines = []
        for o in objs:
            s = f"[[object-{o}]] {cards[o]['title']}: {len(members.get(o, []))} cards"
            mine = [f"[[{tagpages[(o, t)][0]}|{t}]] ({tagpages[(o, t)][1]})"
                    for t in topic_tags(c) if (o, t) in tagpages]
            if mine:
                s += "; by this card's tags: " + ", ".join(mine)
            lines.append(s)
        bullets(out, lines,
                "_no definition is reachable through `uses`; add the definitions the statement is about_")

        (folder / f"dossier-{cid}.md").write_text("".join(out), encoding="utf-8")
        n += 1
    return n


# --------------------------------------------------------------------------
# handoff bundle: the frontier, its dependency cone, and the files they cite
# --------------------------------------------------------------------------


def handoff(cards, eff, out_dir):
    """Copy a minimal, self-contained package for a collaborator into out_dir."""
    out = Path(out_dir)
    if not out.is_absolute():
        out = REPO / out
    if out.exists():
        shutil.rmtree(out)
    out.mkdir(parents=True)

    seeds = [cid for cid, c in cards.items()
             if c["kind"] in OPEN_KINDS and c["status"] in ("stated", "claimed")
             and c["priority"] != "parked"]
    cone, order = set(), []

    def dfs(cid):
        if cid in cone or cid not in cards:
            return
        cone.add(cid)
        for d in cards[cid]["uses"] + cards[cid]["related"] + cards[cid]["assumes"] \
                + cards[cid]["concludes"]:
            dfs(d)
        order.append(cid)

    live = ["goal", "milestone", "high", "normal"]
    for s in sorted(seeds, key=lambda s: live.index(cards[s]["priority"])
                    if cards[s]["priority"] in live else 9):
        dfs(s)
    for cid, c in cards.items():          # definitions are always cheap to include
        if c["kind"] == "definition" or c["assumes"]:   # and so are the reduction cards
            dfs(cid)

    files, rounds = set(), set()
    for cid in seeds:
        if cards[cid]["priority"] == "goal":
            files.add(f"ledger/dossiers/dossier-{cid}.md")
    for cid in cone:
        fm = cards[cid]["fm"]
        for ptr in as_list(fm.get("proofs")) + as_list(fm.get("referees")):
            if ptr.startswith(EXTERNAL_PREFIXES):
                continue
            rel = ptr.split("#", 1)[0]
            if (REPO / rel).is_file():
                files.add(rel)
                if rel.endswith(".tex"):
                    pdf = rel[:-4] + ".pdf"
                    if (REPO / pdf).is_file():
                        files.add(pdf)
        for e in cards[cid]["lean"]:       # the Lean modules named by lean:
            files.update(e["files"])
        r = cards[cid]["round"]
        if r and (REPO / r).is_dir():
            rounds.add(r)
    for r in rounds:                       # orientation files of the rounds involved
        for name in ("00-brief.md", "README.md"):
            if (REPO / r / name).is_file():
                files.add(f"{r}/{name}")
    for extra in ("LITERATURE.md",):
        if (REPO / extra).is_file():
            files.add(extra)

    # the ledger itself (all cards, generated reports, protocol, builder)
    (out / "ledger" / "cards").mkdir(parents=True, exist_ok=True)
    for p in ROOT.iterdir():
        if p.is_file():
            shutil.copy2(p, out / "ledger" / p.name)
    for p in CARDS.glob("*.md"):
        shutil.copy2(p, out / "ledger" / "cards" / p.name)
    for rel in sorted(files):
        dst = out / rel
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(REPO / rel, dst)

    today = datetime.date.today().isoformat()
    lines = [f"# Handoff ({today})\n\n",
             "A self-contained snapshot for a collaborator: the open frontier, every statement it "
             "depends on, and the files those statements cite as proofs or referee reports. "
             "Generated by `uv run python ledger/build.py --handoff <dir>`; regenerate rather than edit.\n\n",
             "## Reading order\n\n",
             "1. `ledger/README.md`: how the cards work (immutable statements, computed status).\n",
             "2. `ledger/FRONTIER.md`: what is open, what is tainted, what awaits a referee.\n",
             "3. The frontier cards and their dependency chain, bottom-up:\n"]
    for cid in order:
        c = cards[cid]
        lines.append(f"   - `ledger/cards/{c['stem']}.md` [{eff[cid][0]}] {c['title']}\n")
    lines.append("4. `ledger/INDEX.md` and `ledger/GRAPH.md` (Mermaid; renders in Obsidian) for the whole picture.\n")
    lines.append("5. The round briefs listed below for the current line of attack.\n\n")
    lines.append("## Files included\n\n")
    lines.append(f"{len(cone)} of {len(cards)} cards are in the frontier's cone; all cards are included anyway. "
                 f"Cited files ({len(files)}):\n\n")
    for rel in sorted(files):
        lines.append(f"- `{rel}`\n")
    lines.append("\n## Not included\n\nEverything in `attacks/` not cited by a card in the cone "
                 "(superseded routes, logs, data), parked questions' sources, and scripts. "
                 "Ask for a specific file by the path given on its card.\n")
    (out / "HANDOFF.md").write_text("".join(lines), encoding="utf-8")
    return len(cone), len(files)


def main():
    if not CARDS.is_dir():
        print(f"no cards directory at {CARDS}", file=sys.stderr)
        return 1
    cards, errors, warnings, sealed = load_cards()
    eff = compute_effective(cards, errors)
    rows = compute_weights(cards, eff)
    write_index(cards, eff)
    write_frontier(cards, eff, errors, warnings, rows)
    write_graph(cards, eff)
    objects = compute_objects(cards)
    members = object_members(cards, objects)
    nobjects, tagpages = write_objects(cards, eff, objects, members)
    ndossiers = write_dossiers(cards, eff, rows, objects, members, tagpages)
    if "--handoff" in sys.argv:
        i = sys.argv.index("--handoff")
        target = sys.argv[i + 1] if len(sys.argv) > i + 1 else "ledger/handoff"
        ncone, nfiles = handoff(cards, eff, target)
        print(f"handoff: {ncone} cards in the frontier cone, {nfiles} cited files -> {target}/HANDOFF.md")

    counts = {}
    for cid in cards:
        counts[eff[cid][0]] = counts.get(eff[cid][0], 0) + 1
    print(f"{len(cards)} cards; effective: " +
          ", ".join(f"{k} {v}" for k, v in sorted(counts.items())))
    if sealed:
        print(f"sealed {len(sealed)} new statement(s): {' '.join(sealed)}")
    for w in warnings:
        print("warning:", w)
    for e in errors:
        print("ERROR:", e)
    print("wrote INDEX.md, FRONTIER.md, GRAPH.md, graph.dot, OBJECTS.md, "
          f"{nobjects} object indexes, {len(tagpages)} tag pages, {ndossiers} dossiers")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
