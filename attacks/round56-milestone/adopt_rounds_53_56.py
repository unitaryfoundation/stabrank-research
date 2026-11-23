"""Adopt rounds 53-56 into ledger/cards/ and settle S1125, S37024, S36475.

    uv run python attacks/round56-milestone/adopt_rounds_53_56.py [--dry-run]

Same mechanical rules as attacks/round52-first-rungs/adopt_round52.py, plus:
  * kinds outside build.KINDS are mapped (reduction, corollary, ... -> theorem);
  * a reduction whose hypothesis is now a theorem moves it to `uses`; a card left with
    only one of assumes/concludes moves the other to `related`;
  * the conjecture cards proved in rounds 55-56 (S1125 in the ledger, S37024 and S36475
    in round 55) become refereed theorems pointing at their proofs and referee files;
  * ledger cards that assume a settled card are repaired the same way.
Cards written by referees stay `proved` unless EXTRA_REFS names an independent referee.
"""
import re
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
LEDGER = REPO / "ledger" / "cards"
sys.path.insert(0, str(REPO / "ledger"))
import build  # noqa: E402

TODAY = "2026-11-23"
R53, R54 = "attacks/round53-pg/", "attacks/round54-second-layer/"
R55, R56 = "attacks/round55-beyond-linear/", "attacks/round56-milestone/"
# round dir, label, attack line -> referee files (int = resolve "NN-referee*.md")
ROUNDS = [
    (R53, "round 53", {1: [5], 2: [8], 3: [7], 4: [6], 9: [11], 10: [14], 12: [15], 13: [16]}),
    (R54, "round 54", {1: ["08-referee-01.md"], 2: ["06-referee-02.md", "07-referee-02b.md"],
                       3: ["09-referee-03.md"], 4: ["05-referee-04.md"],
                       10: ["16-referee-10.md"], 11: ["13-referee-11.md"],
                       12: ["14-referee-12.md", "15-referee-12b.md"],
                       17: ["19-referee-17.md"], 18: ["20-referee-18.md"]}),
    (R55, "round 55", {1: ["06-referee-01.md"], 2: ["08-referee-02.md"], 3: ["07-referee-03.md"],
                       4: ["05-referee-04.md"], 10: ["14-referee-10a.md", "15-referee-10b.md"],
                       11: ["13-referee-11.md"], 12: ["16-referee-12.md"],
                       17: ["20-referee-17.md", "23-referee-17b.md"],
                       18: ["22-referee-18.md"], 19: ["21-referee-19.md"]}),
    (R56, "round 56", {1: ["08-referee-01a.md", "09-referee-01b.md"],
                       2: ["05-referee-02a.md", "06-referee-02b.md"], 3: ["07-referee-03.md"],
                       4: ["11-referee-04a.md", "12-referee-04b.md"]}),
]
# round 53 referee 07: of line 03 adopt only these
SKIP = {f"S{i}" for i in range(35300, 35340)} - {"S35304", "S35305", "S35310", "S35312"}
DEPRECATE = {  # card -> successor (duplicate, wrong range, or restated by a referee)
    "S35220": "S33171", "S35346": "S33171", "S35223": "S35343", "S35224": "S35344",
    "S35225": "S35347", "S35226": "S35349", "S35650": "S35610", "S35653": "S35610",
    "S35654": "S35610", "S35658": "S35615", "S35357": "S35410", "S35542": "S35690",
    "S35549": "S35691", "S35657": "S35750", "S35260": "S35470",
    "S35783": "S36030", "S35904": "S35940", "S35860": "S36060", "S36172": "S36240",
    "S35825": "S36095", "S35866": "S4103",
    "S36593": "S36633", "S36591": "S36632", "S36515": "S36720", "S36860": "S36991",
    "S37343": "S37481",
}
REFUTE = {"S35824": "S35970", "S36863": "S37101"}
DOWNGRADE = {"S35266": "its key claim is SKETCH per the round-53 referee of line 02"}
EXTRA_REFS = {  # independent referees beyond the line referee (cross-round allowed)
    "S36660": [R55 + "09-referee-UC.md", R56 + "10-referee-foundations.md"],
    "S36661": [R55 + "09-referee-UC.md"],
    "S36750": [R56 + "10-referee-foundations.md"],
    "S36900": [R56 + "10-referee-foundations.md"],
    "S36820": [R56 + "10-referee-foundations.md"],
    "S35820": [R56 + "10-referee-foundations.md"],
    "S37023": [R56 + "06-referee-02b.md"],
    "S37025": [R56 + "06-referee-02b.md"],
}
SETTLE = {  # conjecture cards now proved: kind -> theorem, status -> refereed
    "S1125": dict(
        proofs=[R56 + "04-many-centres.md", R56 + "01-ull-window.md", R56 + "02-ull-adversary.md"],
        referees=[R56 + f for f in ("11-referee-04a.md", "12-referee-04b.md", "08-referee-01a.md",
                                    "09-referee-01b.md", "05-referee-02a.md", "06-referee-02b.md")],
        uses=["S37385"], related=["S37263", "S37303", "S37421"],
        note="proved in round 56: S37385 gives chi(D^n_2) >= n^{6/5-o(1)} (referees 11, 12); "
             "independent proofs S37263 (n^{8/7-o(1)}, referees 08, 09) and S37303 "
             "(every eps < 0.0718, referees 05, 06); NORM-BASED via S2303(2); kind changed "
             "from conjecture to theorem"),
    "S37024": dict(
        proofs=[R56 + "02-ull-adversary.md"],
        referees=[R56 + "05-referee-02a.md", R56 + "06-referee-02b.md"],
        uses=["S37302"], related=["S37261"],
        note="proved in round 56 by S37302 (frame change S37300), C=7, A=4; S37261 gives C=2; "
             "kind changed from conjecture to theorem"),
    "S36475": dict(
        proofs=[R55 + "06-referee-01.md"], referees=[R55 + "09-referee-UC.md"],
        uses=["S36660"], related=["S36750"],
        note="proved by S36660 (round 55 referee 06), refereed in 09; kind changed from "
             "conjecture to theorem"),
}
KIND_MAP = {"reduction": "theorem", "corollary": "theorem", "barrier": "theorem",
            "construction": "theorem", "claim": "theorem", "result": "theorem",
            "counterexample": "theorem", "observation": "lemma", "remark": "lemma",
            "fact": "lemma", "note": "lemma", "problem": "question"}
ID_FIELDS = ("uses", "assumes", "concludes", "related")


def norm_kind(k):
    k = (k or "").strip().lower()
    if k in build.KINDS:
        return k
    if k in KIND_MAP:
        return KIND_MAP[k]
    for frag, out in (("conj", "conjecture"), ("quest", "question"), ("def", "definition")):
        if frag in k:
            return out
    return "theorem"


def norm_status(s, has_assumes):
    s = (s or "").strip().lower()
    if s in build.RANK:
        return s
    if s in ("false", "disproved", "refuted-by-counterexample"):
        return "refuted"
    if s in ("proven", "done"):
        return "proved"
    if s == "conditional" and has_assumes:
        return "proved"
    return "stated"


def set_field(front, key, value):
    """Replace `key: ...` (and any '- item' block-list lines under it), or append it."""
    lines, out, i, done = front.split("\n"), [], 0, False
    while i < len(lines):
        ln = lines[i]
        if not done and re.match(re.escape(key) + r"\s*:", ln):
            out.append(f"{key}: {value}")
            done, i = True, i + 1
            while i < len(lines) and lines[i][:1] in (" ", "\t") and lines[i].strip().startswith("- "):
                i += 1
            continue
        out.append(ln)
        i += 1
    if not done:
        out.append(f"{key}: {value}")
    return "\n".join(out)


def fmt(lst):
    return "[" + ", ".join(lst) + "]"


def split_card(text):
    m = re.match(r"\A(---\r?\n)(.*?)(\r?\n---\r?\n)(.*)\Z", text, re.S)
    return (m.group(2), m.group(4)) if m else None


def add_history(body, line):
    body = body.rstrip("\n")
    if not re.search(r"^## History\s*$", body, re.M):
        body += "\n\n## History\n"
    return body + "\n" + line + "\n"


def resolve(rdir, entry):
    if isinstance(entry, int):
        hits = sorted((REPO / rdir).glob(f"{entry:02d}-referee*.md"))
        if len(hits) != 1:
            raise SystemExit(f"cannot resolve referee {rdir}{entry:02d}-referee*.md: {hits}")
        return rdir + hits[0].name
    return entry if entry.startswith("attacks/") else rdir + entry


def fallback_proof(rdir, tag, is_line):
    pat = f"{tag:02d}-*.md" if isinstance(tag, int) else f"{tag}-*.md"
    hits = [h for h in sorted((REPO / rdir).glob(pat)) if ("referee" in h.name) != is_line]
    return rdir + hits[0].name if hits else None


def fix_fields(cid, kind, fields, kinds, known, notes):
    """Normalize id fields in place; return list of dropped unknown ids."""
    if kind in build.OPEN_KINDS:
        if fields["assumes"] or fields["concludes"]:
            fields["related"] += fields["assumes"] + fields["concludes"]
            notes.append("assumes/concludes moved to related (open card)")
        fields["assumes"], fields["concludes"] = [], []
    for k in ("uses", "assumes", "concludes"):
        out = []
        for d in fields[k]:
            succ = DEPRECATE.get(d)
            if succ is None or d == cid or succ not in known:
                out.append(d)
            elif succ == cid:
                fields["related"].append(d)
            else:
                out.append(succ)
        fields[k] = list(dict.fromkeys(out))
    gone = []
    for k in ID_FIELDS:
        gone += [d for d in fields[k] if d not in known or d == cid]
        fields[k] = [d for d in fields[k] if d in known and d != cid]
    if kind not in build.OPEN_KINDS:
        settled = [d for d in fields["assumes"] if kinds.get(d) not in build.OPEN_KINDS]
        if settled:
            fields["assumes"] = [d for d in fields["assumes"] if d not in settled]
            fields["uses"] += settled
            notes.append("hypothesis now a theorem, moved to uses: " + ", ".join(settled))
        if bool(fields["assumes"]) != bool(fields["concludes"]):
            moved = fields["assumes"] + fields["concludes"]
            fields["related"] += moved
            fields["assumes"], fields["concludes"] = [], []
            notes.append("one-sided assumes/concludes moved to related: " + ", ".join(moved))
        hyp = set(fields["assumes"]) | set(fields["concludes"])
        new_uses = []
        for d in dict.fromkeys(fields["uses"]):
            if d in hyp:
                continue
            if kinds.get(d) in build.OPEN_KINDS:
                fields["related"].append(d)
                notes.append(f"open card {d} moved from uses to related")
            else:
                new_uses.append(d)
        fields["uses"] = new_uses
    fields["related"] = [d for d in dict.fromkeys(fields["related"])
                         if d not in fields["uses"] and d != cid]
    return gone


def load_rounds():
    cards, skipped = {}, []
    for rdir, label, line_ref in ROUNDS:
        for p in sorted((REPO / rdir).glob("cards-*/S*.md")):
            tag_s = p.parent.name.split("-", 1)[1]
            tag = int(tag_s) if tag_s.isdigit() else tag_s
            text = p.read_text(encoding="utf-8")
            fm, _ = build.parse_front(text)
            if not fm or "id" not in fm or split_card(text) is None:
                print("SKIP, unreadable frontmatter:", p.relative_to(REPO))
                continue
            cid = build.as_str(fm["id"])
            if cid in SKIP:
                skipped.append(cid)
                continue
            if not (p.name.startswith(cid + "-") or p.name == cid + ".md"):
                print("WARN filename does not start with its id:", p.relative_to(REPO), cid)
            if cid in cards:
                raise SystemExit(f"duplicate id {cid}: {p} and {cards[cid]['path']}")
            cards[cid] = dict(path=p, text=text, fm=fm, rdir=rdir, label=label, tag=tag,
                              is_line=tag in line_ref,
                              refs=[resolve(rdir, e) for e in line_ref.get(tag, [])])
    return cards, skipped


def decide_status(cid, c, kind, status, referees, notes, report):
    """Return (status, referees, superseded_by or None)."""
    if cid in REFUTE:
        notes.append(f"refuted: see {REFUTE[cid]}")
        report["special"].append((cid, "refuted"))
        return "refuted", referees, None
    if cid in DEPRECATE:
        if DEPRECATE[cid] in c["known"]:
            notes.append(f"deprecated in favour of {DEPRECATE[cid]} (referee)")
            report["special"].append((cid, "deprecated -> " + DEPRECATE[cid]))
            return "deprecated", referees, DEPRECATE[cid]
        notes.append(f"duplicate of or superseded by {DEPRECATE[cid]}, not in the ledger; status kept")
        report["special"].append((cid, "successor missing: " + DEPRECATE[cid]))
    if kind in build.OPEN_KINDS:
        if status in ("proved", "refereed"):
            notes.append("open card: status set to stated")
            return "stated", referees, None
        return status, referees, None
    if cid in DOWNGRADE:
        notes.append("downgraded to stated: " + DOWNGRADE[cid])
        report["special"].append((cid, "downgraded"))
        return "stated", referees, None
    refs = (c["refs"] if c["is_line"] else []) + EXTRA_REFS.get(cid, [])
    if refs and status in ("proved", "refereed"):
        notes.append("refereed by " + ", ".join(refs) + " (fixes listed there)")
        return "refereed", list(dict.fromkeys(referees + refs)), None
    if status == "refereed" and not referees:
        return "proved", referees, None
    if status == "proved":
        notes.append("proved; no independent referee yet" if not c["is_line"]
                     else "proved; no referee confirmation recorded")
    return status, referees, None


def main(dry):
    ledger_ids, ledger_kind, ledger_files = set(), {}, {}
    for p in LEDGER.glob("*.md"):
        fm, _ = build.parse_front(p.read_text(encoding="utf-8"))
        if fm and "id" in fm:
            cid = build.as_str(fm["id"])
            ledger_ids.add(cid)
            ledger_kind[cid] = build.as_str(fm.get("kind"))
            ledger_files[cid] = p
    cards, skipped = load_rounds()
    clash = sorted(set(cards) & ledger_ids)
    if clash:
        print("ERROR: ids already in the ledger:", clash)
        return 1
    known = ledger_ids | set(cards)
    kinds = dict(ledger_kind)
    kinds.update({cid: norm_kind(build.as_str(c["fm"].get("kind"))) for cid, c in cards.items()})
    kinds.update({cid: "theorem" for cid in SETTLE})
    stats = {}
    report = {"kind": [], "status": [], "dropped": [], "proofs": [], "special": []}
    for cid, c in sorted(cards.items(), key=lambda kv: int(kv[0][1:])):
        c["known"] = known
        front, body = split_card(c["text"])
        fm, notes, kind = c["fm"], [], kinds[cid]
        raw_kind = build.as_str(fm.get("kind"))
        if kind != raw_kind:
            report["kind"].append((cid, raw_kind, kind))
            front = set_field(front, "kind", kind)
        fields = {k: list(build.as_list(fm.get(k))) for k in ID_FIELDS}
        st = SETTLE.get(cid)
        if st:
            fields["uses"] += st["uses"]
            fields["related"] += st["related"]
        raw_status = build.as_str(fm.get("status"))
        status = norm_status(raw_status, bool(fields["assumes"]))
        if status != raw_status:
            report["status"].append((cid, raw_status, status))
        gone = sorted(set(fix_fields(cid, kind, fields, kinds, known, notes)))
        if gone:
            report["dropped"].append((cid, gone))
            notes.append("cites cards not adopted: " + ", ".join(gone))
        for k in ID_FIELDS:
            front = set_field(front, k, fmt(fields[k]))
        proofs = list(build.as_list(fm.get("proofs")))
        referees = list(build.as_list(fm.get("referees")))
        if st:
            status = "refereed"
            proofs = list(dict.fromkeys(proofs + st["proofs"]))
            referees = list(dict.fromkeys(referees + st["referees"]))
            notes.append(st["note"])
            report["special"].append((cid, "settled"))
        else:
            status, referees, succ = decide_status(cid, c, kind, status, referees, notes, report)
            if succ:
                front = set_field(front, "superseded_by", succ)
        if status in ("proved", "refereed") and kind != "definition" and not proofs:
            fb = fallback_proof(c["rdir"], c["tag"], c["is_line"])
            if fb:
                proofs = [fb]
                report["proofs"].append((cid, fb))
            else:
                status = "stated"
                notes.append("no proof pointer found: set to stated")
        if status == "refereed" and not referees:
            status = "proved"
        front = set_field(front, "proofs", fmt(proofs))
        front = set_field(front, "referees", fmt(referees))
        front = set_field(front, "status", status)
        if not build.as_str(fm.get("title")):
            front = set_field(front, "title", c["path"].stem.split("-", 1)[-1].replace("-", " "))
        stats[status] = stats.get(status, 0) + 1
        hist = (f"- {TODAY} adopted into the ledger from {c['label']} (`{c['rdir']}`)"
                + ("; " + "; ".join(notes) if notes else "") + ".")
        if not dry:
            (LEDGER / c["path"].name).write_text(
                "---\n" + front.strip("\n") + "\n---\n" + add_history(body, hist), encoding="utf-8")
    for cid, p in sorted(ledger_files.items()):   # settle S1125; repair reductions assuming settled cards
        text = p.read_text(encoding="utf-8")
        fm, _ = build.parse_front(text)
        if cid not in SETTLE and not any(d in SETTLE for d in build.as_list(fm.get("assumes"))):
            continue
        front, body = split_card(text)
        notes, st = [], SETTLE.get(cid)
        kind = "theorem" if st else build.as_str(fm.get("kind"))
        fields = {k: list(build.as_list(fm.get(k))) for k in ID_FIELDS}
        if st:
            fields["uses"] += st["uses"]
            fields["related"] += st["related"]
        fix_fields(cid, kind, fields, kinds, known, notes)
        for k in ID_FIELDS:
            front = set_field(front, k, fmt(fields[k]))
        if st:
            front = set_field(front, "kind", "theorem")
            front = set_field(front, "status", "refereed")
            front = set_field(front, "proofs", fmt(st["proofs"]))
            front = set_field(front, "referees", fmt(st["referees"]))
            notes.append(st["note"] + "; the earlier referees entry (a statement check) is in History")
        report["special"].append((cid, "ledger card updated"))
        hist = f"- {TODAY} rounds 53-56 adoption: " + "; ".join(notes) + "."
        if not dry:
            p.write_text("---\n" + front.strip("\n") + "\n---\n" + add_history(body, hist), encoding="utf-8")
    print(f"{len(cards)} round cards adopted, {len(skipped)} skipped (round 53 line 03); status counts {stats}")
    for key in ("special", "kind", "status", "proofs"):
        print(f"{key}: {len(report[key])}")
        for row in report[key]:
            print("   ", *row)
    print(f"cards citing ids not adopted: {len(report['dropped'])}")
    for cid, g in report["dropped"][:60]:
        print("   ", cid, g)
    return 0


if __name__ == "__main__":
    sys.exit(main("--dry-run" in sys.argv))
