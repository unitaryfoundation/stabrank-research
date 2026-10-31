# P10 report: loopy hypergraphs and lifted depth

Round 38, group P10. Ids used: S4410-S4413 (block S4410-S4419). Proofs: `attacks/round38-prove/P10-note.md`. Plan: `attacks/round38-prove/plan-P10.jsonl`, 8 lines. Cards: `attacks/round38-prove/cards-P10/`.

| card | outcome | target | reason, at most 25 words |
|---|---|---|---|
| S3527 | C | S4410 | Rank-attaining $W_6$ ($M=3$, $d_p=1$) and $W_7$ ($M=4$, $d_p=2$) break the bound; constancy on $N_p$ is the missing hypothesis. |
| S3534 | B | S4411 | Hypotheses undefined; a strand-shifted two-strand lift has no affine section; cited S2202, S3528 refuted. Gluing under a hull condition and the pullback hold. |
| S3538 | D | S4413 (partial) | At $k=0$ it is a log bound on every rank-attaining collapsible decomposition, a basis form of S0925; pullback may lose rank. |
| S2510 | B | S4412 | Clause 2 undefined as sealed. Proved: forest, block doubling, $e(B,t)\le2\log_2M$ without mixed footprints, so always when all $r_p=2$. |

New cards, all `proved`, all needing a referee:

- S4410 (proposition): a cluster constant on the cells of its flat costs $1+d$ states, and $1$ when bridge corrections merge. Exact local phantoms are allowed.
- S4411 (theorem): affine fibre maps glue under condition (H); the lift pulls back to a $0/1$ vector with the same coefficients.
- S4412 (theorem, priority high): see below.
- S4413 (proposition): depth bound for lifts whose pullback is a rank-attaining hypergraph.

## S4412, the main result

Three new points against the proof of S2510.

1. On a block of depth at least $3$, the ratio $\lambda$ of the active native piece to the bridge piece is constant on each child footprint. So depth drops by exactly $v_\varpi(1-\lambda_b)\in\{0,1,2\}$ along an edge, or the child bridge coefficient is integral.
2. Top depth reaches a root by S2500. Independence of $B$ forces a shallow block in the tree of non-reset edges.
3. The level cut regroups only blocks below level $k$ and the first pieces of level $k$. It gives $\beta_k\ge\sum_{i<k}\beta_i$ with no condition at level $k$.

This closes gaps 1 to 5 of `attacks/round36-referee/referee-N69.md` in the class (NM). The main branch $2\log_2M$ holds, with no $+2$ branch.

## Open items (D)

**S3538.** Missing lemma (L): if $t=\sum_{l\le M}c_ls_l$ is $0/1$, $\chi(t)=M$, and the decomposition is phantom-collapsible above shell $2$ (S4274), then $\max_l(-v_\varpi(c_l))\le2\log_2M+2$. S3538 at $k=0$ is exactly (L). For $k\ge1$ a second lemma is needed, passing collapsibility from the pullback to $(\tilde B,\tilde t)$ or to $(B,c)$, or $\chi(t^{(0)})=M$; the example in the note has $\chi(\tilde t)=2$ and $\chi(t^{(0)})=1$.

Tried: the regrouping of S4412, which needs the tree $\mathcal G$ and the bridge shape of pieces; (L) has neither. A counterexample needs an exact lower bound on $\chi$ beyond the $W$-type bound, which I do not have.

## Open remainder of S2510

Footprints meeting two native pieces with different cell values. There $\lambda_b=-1$ and $t=1-n_{p,j}$. Flats $\mathbf 1_{A_{p,j}}$ make $\epsilon_b$ two-valued on $F_b$, and the phases $s_{p,j}$ lose the merge at other children. I have neither a proof nor a counterexample. Crude counting with the phases alone gives only a caterpillar bound, not a log law.

## Flags not chased

- S2203: its last bound follows from S4412 whenever every $N_p\ne\emptyset$, without its hypothesis on $Z_p$. The coordinator may want a History line. Its clause 1 with $\beta^{\mathrm{nf}}$ is not recovered; Y11's $M=4$ candidate stays undecided. Blocks with $N_p=\emptyset$ are outside S2508.
- S2201(3): "every terminal node has depth at most 2" looks false for a degenerate leaf ($\tau_u$ constant on $B_u$) beside a deep sibling: sibling congruence makes its bridge coefficient deep. Not checked against the sealed text in full. Its depth bound is not affected.
- S3527: with all of $C_p$ active and $d_p=2$ I have no counterexample. See the `doubt` in the plan.
- S3538, sealed hypothesis (2): the parenthesis that a section exists automatically on chains is false (Example C). Its sealed text also has $d_0$ undefined and cites refuted S3525, S3528, S3530.
- S2508: I read every cell inside $N_p$ as having at most two pieces. If 3-way cells in $N_p$ were meant, S4412 does not cover them.
- S4294 and any later use of an affine section on two-strand lifts: Example C shows fibre equality on overlaps does not give one.
