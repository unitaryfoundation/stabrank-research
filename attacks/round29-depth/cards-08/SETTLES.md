# Route 08: settlements and notes for the coordinator

Statements are not touched; only History/Evidence lines are proposed.

## S0370 (ledger): value 11 at (10,2) superseded

Status unchanged (`proved`; the stated bound $\chi(D^{10}_2)\le11$ stays true). Proposed History line:

- 2026-10-10 round 29 route 08: the bound $\chi(D^{10}_2)\le11$ (and by reflection at $(10,8)$) is superseded by [[S0760]] ($\le9$, record `D10-2-upper-9.json` in the same witness folder, exactly re-verified by `scripts/r29_06_layer.py`, `scripts/r29_08_web.py` and the stand-alone `scripts/r29_08_verify.py`). The other cells of the statement are unchanged.

Suggested: add S0760 to S0370's `related`.

## S0725 (route 06 proposal): independent of uniqueness

S0725's first sentence ($e^{\min}(\mathbf 1_{\Lambda_4})=2$ on $\mathbb F_2^8$) now has the flat-rank proof: [[S0762]] ($\rho_2(\delta_{8,4})=5>4$) with [[S0346]](1) gives $\ge2$ for every span of dimension $\le4$, and the 3-term witness span gives $\le2$. The second sentence ("the unique rank-attaining span ...") still uses the uniqueness of [[S0371]]. Proposed: add S0342, S0346, S0762 to S0725's `uses` only if the coordinator splits the card; otherwise append to Evidence:

- 2026-10-10 route 08: the value $e^{\min}=2$ also follows without uniqueness from S0762 and S0346(1), as at the cells of S0721 to S0724 (`attacks/round29-depth/08-layer-followups.md` Theorem B.3).

and replace the Description's sentence "there is no flat-rank lower bound ($\rho_2(\delta_{8,4})$ is not in the ledger)" by a History note pointing at S0762 (the Description is appendable, the Statement is unchanged).

## S0342 (ledger): the open value at (7,2)

Status unchanged (the statement "$\rho_2(\delta_{7,2})\in\{6,7\}$" stays true). Proposed History line:

- 2026-10-10 round 29 route 08: $\rho_2(\delta_{7,2})=7$ ([[S0766]], complete pivot search on the equivalent target $g_6$, `scripts/r29_08_mitm.py`); $\rho_2(\delta_{7,3})=5$ re-proved with an independent SAT encoding (`scripts/r29_08_f2rank.py`); new value $\rho_2(\delta_{8,4})=5$ ([[S0761]], [[S0762]]). Consequently $\rho_2>\chi$ also at $(7,2)$ and $(8,4)$.

Suggested: add S0761, S0762, S0766 to S0342's `related`. Also [[S0346]]'s last clause ("at $(7,2)$ every decomposition with at most five terms has depth $\ge2$") is extended to six terms by [[S0767]]; History line for S0346: "2026-10-10 round 29 route 08: extended to at most six terms at $(7,2)$ (S0767, via S0766)."

## S0726, S0727 (route 06 proposals)

- S0726: append to Evidence: at $(10,2)$ the second exponent-2 divisor is carried by a six-piece exact 2-cover web, not by a same-flat pair ([[S0765]]).
- S0727 (Question: $e^{\min}\le2$ always? ever $1$?): append: [[S0763]](c) shows that in real spans with $L_S=L_B$ the value $1$ is impossible; every known layer span is real. A value $1$ needs a non-real span.
