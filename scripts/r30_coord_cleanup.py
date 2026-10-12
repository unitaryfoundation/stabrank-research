#!/usr/bin/env python3
"""Coordinator: ledger review cleanups of 2026-10-12 (frontmatter and History only; no Statement is touched).

Usage: uv run python scripts/r30_coord_cleanup.py
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CARDS = ROOT / "ledger" / "cards"
D = "2026-10-12"
LR = "coordinator (ledger review)"

EXCHANGE = ("correct, but it serves the universal exchange law or the qubit-count bounds on $a_{\\max}$, "
            "both closed by [[S0664]] and [[S0667]]; no open card depends on it")
EDITS = {
    # id: (frontmatter changes, history line)
    "S0641": ({"status": "deprecated", "superseded_by": "S0663"},
              f"{D} deprecated by the {LR}: an exact computer check, for $2\\le L\\le8$, of the proved theorem "
              "[[S0663]], which supersedes it; the data remain cited in S0663's Evidence."),
    "S0668": ({"status": "deprecated", "superseded_by": "S0663"},
              f"{D} deprecated by the {LR}: an exact computer check, on random chains at $L=2,3,4$, of the proved "
              "theorem [[S0663]], which supersedes it; the data remain cited in S0663's Evidence."),
    "S0035": ({"status": "deprecated", "superseded_by": "S0371"},
              f"{D} deprecated by the {LR}: implied by the exact table [[S0371]] together with "
              "$\\chi(D^n_k)=\\chi(D^n_{n-k})$ (the cells with $k\\le n/2$ are $(n,1)$ for $n\\le4$, $(4,2)$, "
              "$(5,2)$ and $(6,3)$, all of rank $\\le2$ there)."),
    "S0057": ({"priority": "parked"},
              f"{D} parked by the {LR}: not a well-posed statement (\"find a structural constraint\"); its "
              "content is carried by the sharp open forms [[S0925]], [[S0727]] and [[S1726]]."),
    "S0159": ({"priority": "parked"},
              f"{D} parked by the {LR}: a question of the round-25 exchange programme, whose aim, the universal "
              "exchange law, is refuted ([[S0664]]); no open card depends on it."),
    "S0390": ({"priority": "parked"},
              f"{D} parked by the {LR}: a single-class analogue of the refuted log law [[S0426]], kept open but off "
              "the frontier; no open card depends on it."),
    "S0407": ({"priority": "parked"},
              f"{D} parked by the {LR}: the invariant-sub-web route gave only negative results at the layer "
              "([[S0400]], [[S0406]]) and no open card depends on this question."),
    "S0066": ({"priority": "parked"},
              f"{D} parked by the {LR}, together with [[S0361]]: its only link to the goal is the unproved "
              "reduction S0361, and no round since the Dicke draft has worked on WHC. Unpark if S0361 is proved."),
    "S0361": ({"priority": "parked"},
              f"{D} parked by the {LR}, together with [[S0066]]: the reduction has no proof attached; unpark "
              "when one is written."),
    "S0131": ({"status": "stated"},
              f"{D} {LR}: the round-26 claim lapsed (no route has worked on it since 2026-10-06); status reset "
              "to stated. Still open: the two-strand chains of [[S0663]] that refute [[S0426]] are not rigid, "
              "since they carry $|\\Sigma(V)|=6L>4L+2=\\dim V$ stabilizer rays for $L\\ge2$ ([[S0641]])."),
    "S0134": ({"status": "stated"},
              f"{D} {LR}: the round-26 claim lapsed (no route has worked on it since 2026-10-06); status reset "
              "to stated."),
    "S0211": ({"status": "stated"},
              f"{D} {LR}: the round-26 claim lapsed (no route has worked on it since 2026-10-06); status reset "
              "to stated."),
    "S0683": ({"priority": "archived"}, f"{D} archived by the {LR}: {EXCHANGE}."),
    "S0690": ({"priority": "archived"},
              f"{D} archived by the {LR}: {EXCHANGE}; the sharper enlargement form is [[S0826]]."),
    "S0706": ({"priority": "archived"}, f"{D} archived by the {LR}: {EXCHANGE}."),
    "S0707": ({"priority": "archived"}, f"{D} archived by the {LR}: {EXCHANGE}."),
    "S0708": ({"priority": "archived"}, f"{D} archived by the {LR}: {EXCHANGE}."),
    "S0709": ({"priority": "archived"}, f"{D} archived by the {LR}: {EXCHANGE}."),
}
EVIDENCE = {
    "S0663": "- Exact computer checks (deprecated into this card on 2026-10-12): [[S0641]] ($2\\le L\\le8$, "
             "$|\\Sigma(V)|=6L$, $e^{\\min}(V,t_k)=2(k+1)$) and [[S0668]] (random chains at $L=2,3,4$).",
}


def set_field(text, key, val):
    head, sep, body = text.partition("\n---\n")
    pat = re.compile(rf"^{key}:.*$", re.M)
    if pat.search(head):
        head = pat.sub(f"{key}: {val}", head, count=1)
    else:
        head = re.sub(r"^(status:.*)$", rf"\1\n{key}: {val}", head, count=1, flags=re.M)
    return head + sep + body


def main():
    for cid, (fields, hist) in EDITS.items():
        (p,) = CARDS.glob(cid + "-*.md")
        t = p.read_text(encoding="utf-8")
        for k, v in fields.items():
            t = set_field(t, k, v)
        assert "## History" in t, cid
        t = t.rstrip("\n") + "\n- " + hist + "\n"
        p.write_text(t, encoding="utf-8")
        print("edited", cid, fields)
    for cid, line in EVIDENCE.items():
        (p,) = CARDS.glob(cid + "-*.md")
        t = p.read_text(encoding="utf-8")
        a, b = t.split("## Evidence", 1)
        nxt = b.find("\n## ")
        b = b[:nxt].rstrip("\n") + "\n" + line + "\n" + b[nxt:]
        p.write_text(a + "## Evidence" + b, encoding="utf-8")
        print("evidence", cid)


if __name__ == "__main__":
    main()
