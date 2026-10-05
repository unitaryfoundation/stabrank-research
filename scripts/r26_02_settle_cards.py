"""Settle S0171, S0172, S0147 (round 26 route 02). Edits only status/proofs/Evidence/History.
Preserves the file's line endings. Run once."""
import re, pathlib, glob

ROUTE = "attacks/round26-towers/02-tall-towers.md"

def edit(cid, status, ev, hist):
    p = pathlib.Path(glob.glob(f"ledger/cards/{cid}-*.md")[0])
    raw = p.read_bytes().decode("utf-8")
    nl = "\r\n" if "\r\n" in raw else "\n"
    s = raw.replace("\r\n", "\n")
    s = re.sub(r"^status: .*$", f"status: {status}", s, count=1, flags=re.M)
    s = re.sub(r"^proofs: \[\]$", f"proofs: [{ROUTE}]", s, count=1, flags=re.M)
    # append evidence before ## History
    i = s.index("\n## History")
    s = s[:i].rstrip("\n") + "\n\n" + ev + "\n" + s[i:]
    s = s.rstrip("\n") + "\n" + hist + "\n"
    p.write_bytes(s.replace("\n", nl).encode("utf-8"))
    print("edited", p)

edit("S0171", "refuted",
 "Refuted in its literal (presented-depth) form by [[S0383]] (round 26 route 02, §2 Prop 2.1/Cor 2.2): the perturbed deep chain $t=\\mathbf 1_{H_0}+\\sum k_ls_l$ ($k$ integral, from [[S0380]]) has a rank-attaining decomposition of depth $e=2L$ with $|W_{e-1}|=2L$, and $2L>2\\log_2(2L)$ for $L\\ge3$. Its $e^{\\min}$ is $0$ ($\\mathbf 1_{H_0}\\in L_S(V)$), so only the every-presented-decomposition form fails. The corrected (exchange-stable, $e^{\\min}$) form is equivalent to $A(M)\\le2\\log_2M$: [[S0384]].",
 "- 2026-10-05 refuted (literal form) by S0383, round 26 route 02; corrected exchange-stable form is S0384.")

edit("S0172", "proved",
 "Answered \"yes\" in its literal (presented-depth) form by [[S0383]] (round 26 route 02, §2 Cor 2.2): rank-attaining decompositions of depth $e=2L$ with $|W_{e-1}|=2L<2^{e/2}$ exist for every $L\\ge3$ (perturbed deep chain), and by [[S0380]] every carry condition of [[S0165]]/[[S0169]] is automatic. These towers have $e^{\\min}=0$. The meaningful (exchange-stable / $e^{\\min}$) form is equivalent to $A(M)>2\\log_2M$ for some $M$ ([[S0384]], [[S0381]]); that question belongs to [[S0106]].",
 "- 2026-10-05 answered (literal form: yes) by S0383, round 26 route 02; exchange-stable form reduced to S0106 via S0381/S0384.")

edit("S0147", "refuted",
 "Refuted in its literal form by [[S0383]] (round 26 route 02, §2 Cor 2.2(3)): the deep web $\\{P_t,Q_t\\}$ of the perturbed deep chain is a hereditarily rigid deep web (integral sum, all coefficients of negative valuation) with $\\mu_W\\le3$ and depth $2L$, for every $L$. Hereditary rigidity is generic ([[S0380]]); the meaningful form uses exchange-stability or lattice-maximality (route file §4).",
 "- 2026-10-05 refuted (literal form) by S0383, round 26 route 02.")
