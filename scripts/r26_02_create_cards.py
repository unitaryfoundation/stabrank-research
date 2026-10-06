import os
import glob

for f in glob.glob("ledger/cards/S0385-*.md") + glob.glob("ledger/cards/S0386-*.md") + glob.glob("ledger/cards/S0387-*.md") + glob.glob("ledger/cards/S0388-*.md") + glob.glob("ledger/cards/S0389-*.md") + glob.glob("ledger/cards/S0390-*.md"):
    os.remove(f)

cards = {
    "S0385": {
        "title": "reformulations of the K<=3 lattice lemma",
        "kind": "theorem",
        "status": "proved",
        "uses": ["S0141", "S0151"],
        "statement": "Conjecture 4.1 ($a_{\\max} \\le C$ for independent families of multiplicity $\\le 3$) is equivalent to $e^{\\min} \\le C$ for integral vectors with rank-attaining decompositions of multiplicity $\\le 3$. It implies the exchange-stable form of S0147. Unconditionally, independent families of multiplicity $\\le 2$ have $a_{\\max} \\le 2$.",
        "description": "See attacks/round26-towers/02-tall-towers.md Prop 4.2."
    },
    "S0386": {
        "title": "target-relative exchange law (0/1 targets)",
        "kind": "question",
        "status": "stated",
        "uses": ["S0112"],
        "statement": "Let $A_{01}(M) = \\sup \\{e^{\\min}(t) : t \\in \\{0,1\\}^{2^n}, \\chi(t)=M\\}$. Is $A_{01}(M) \\le C M^\\theta$ for some $\\theta < 3/10$? Is $A_{01}(M) = A(M)$?",
        "description": "If $A_{01}(M) < A(M)$, the 0/1 constraint is a genuine lever for S0112. If $A_{01}(M) = A(M)$, the exchange route is as hard as bounding A(M) uniformly."
    },
    "S0387": {
        "title": "single-protrusion quadric chains have lattice depth <= 2",
        "kind": "theorem",
        "status": "proved",
        "uses": [],
        "statement": "If a quadric chain has at every level a single stabilizer state protrusion, it resolves to a stabilizer state, and $e^{\\min}(V, t+w) \\le 2$ for every $w \\in L_S(V)$.",
        "description": "The depth of a single-protrusion quadric chain is 'fake' since the protrusion is in V. See Prop 4.4 in route 02."
    },
    "S0388": {
        "title": "K <= 3 lattice lemma",
        "kind": "conjecture",
        "status": "stated",
        "uses": [],
        "statement": "There is an absolute constant $C$ (possibly $C=2$) such that $a_{\\max}(V) \\le C$ for every $V$ spanned by an independent family of stabilizer pieces of multiplicity $\\le 3$.",
        "description": "See attacks/round26-towers/02-tall-towers.md Conjecture 4.1."
    },
    "S0389": {
        "title": "properties of single-class unit lifts (parity, connected graphs)",
        "kind": "theorem",
        "status": "proved",
        "uses": ["S0144"],
        "statement": "The single-class law (SC) is equivalent to its minimality-free version (SC'): every independent family $J$ with unit lift $g$ has $h(J,g) \\le 2\\log_2|J|$. If $h \\ge 1$, the 2-point graph has fixed phase ratios. If connected, $h \\le 2\\log_2\\mu^*$. Exact 2-covers have $h \\le 2$. Height is bounded by the number of components.",
        "description": "See Props 3.2, 3.4, 3.7 and Cor 3.5 in route 02."
    },
    "S0390": {
        "title": "single-class law is 2 log J",
        "kind": "theorem",
        "status": "proved",
        "uses": ["S0389"],
        "statement": "Every independent family $J$ of pieces and every unit lift $g \\in (R^\\times)^J$ satisfy $h(J,g) \\le 2\\log_2|J|$. Thus, every single-class rank-attaining decomposition of an integral vector has $e \\le 2\\log_2|J_0|$.",
        "description": "Stated as SC' and confirmed up to 4 pieces exactly."
    }
}

for c, d in cards.items():
    with open(f"ledger/cards/{c}-{d['title'].replace(' ', '-').replace('<', '').replace('=', '').replace('/', '-')}.md", "w") as f:
        f.write(f"---\n")
        f.write(f"id: {c}\n")
        f.write(f"aliases: [{c}]\n")
        f.write(f"kind: {d['kind']}\n")
        f.write(f"title: {d['title']}\n")
        f.write(f"status: {d['status']}\n")
        f.write(f"priority: normal\n")
        f.write(f"date: 2026-10-05\n")
        f.write(f"round: attacks/round26-towers\n")
        f.write(f"uses: [{', '.join(d['uses'])}]\n")
        f.write(f"related: []\n")
        f.write(f"proofs: [attacks/round26-towers/02-tall-towers.md]\n")
        f.write(f"referees: []\n")
        f.write(f"superseded_by:\n")
        f.write(f"tags: []\n")
        f.write(f"---\n\n")
        f.write(f"## Statement\n\n{d['statement']}\n\n")
        f.write(f"## Description\n\n{d['description']}\n\n")
        f.write(f"## Evidence\n\nSee route 02 of round 26.\n\n")
        f.write(f"## History\n\n- 2026-10-05 created in round 26 by agent 02.\n")

