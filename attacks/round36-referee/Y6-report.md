# Y6 report: successors and re-pointing for S0183, S0203, S0208, S0400, S0441, S0210

Round 36, second step. Referee files `referee-N58.md`, `referee-N59.md`, `referee-N90.md`, `referee-N96.md`. Id block S4220-S4229: used S4220-S4225; S4226-S4229 are free. Plan: `attacks/round36-referee/plan-Y6.jsonl`, 35 lines. Cards: `attacks/round36-referee/cards-Y6/`. No note file: each repair is in a referee file or in the Description of its card.

**Result.** No user needed a false clause. 26 edges from 24 user cards: 25 re-pointed, 1 dropped (S0405 to S0203). No `status` change on a user, apart from S0210's own deprecation. The `uses` corrections of step 4 are left to the separate agent, except as written into my own new cards.

| new card | replaces | what changed |
|---|---|---|
| S4220 | S0183, Wrong | Exchange kind (iii) names the quarter and overlap $2^{-1/2}$; "always" reads "whenever it exceeds 2"; a last clause states codimension $\le2$ for one common support |
| S4221 | S0203, Wrong | Induced decompositions are rank-attaining iff independent; new basis form with the Cramer repair carries the depth bound; $\le e_W$ for $Z$-type stated; $e_W$ and conventions stated |
| S4222 | S0208, Wrong | Uniqueness of $Z^{c_0}$ dropped; the exclusion carries the coefficients; $L\ge1$; `uses` loses S0203, S0204, gains S0001, S0141 |
| S4223 | S0400, Wrong | Last clause stated for proper $W$ and for $W=[M]$; `uses` loses S0203, gains S0100, S0141 |
| S4224 | S0441, Wrong | Single-third-piece sentence split by the sign of $v(t)-m-\delta$; `uses` loses S0144, gains S0100 |
| S4225 | S0210, Overclaimed | General Pauli clause written out; depth equality for $Z$-type only; `deprecated` |

## Table

| root | clause used | user | action | target | reason, at most 25 words |
|---|---|---|---|---|---|
| S0183 | root | S0183 | refute | S4220 | N59 counterexample, 4 qubits: exchange needs a quarter. Bounds stand. |
| S0183 | bound, finer case list | S0185 | re-point | S4220 | (v) needs the (b'), (T1), (T2) list, kept in the Description. Pass 4 Minor. |
| S0183 | $a_{\max}\le2$ | S0421 | re-point | S4220 | "Least $M$ is 4" and $A(3)\le2$ only. Pass 4 Minor. |
| S0183 | $a_{\max}\le2$ | S0584 | re-point | S4220 | Upper bound of Theorem 2.4. |
| S0183 | $a_{\max}\le2$ | S1144 | re-point | S4220 | Lower bounds on the dimension of deep spans. |
| S0183 | $a_{\max}\le2$ | S1181 | re-point | S4220 | $a_{\max}(V')\ge3$ forces $\lvert Y\rvert\ge4$. |
| S0183 | depth 2, codim $\le2$ | S3024 | re-point | S4220 | Route 37 Thm 3.2(2): block rank 3, rays of dimension $\ge\dim F_m-2$. |
| S0183 | depth 2, codim $\le2$ | S3025 | re-point | S4220 | Only through hub regimes (S3024, S3881). Stays `stated`. |
| S0183 | depth 2, codim $\le2$ | S3881 | re-point | S4220 | Note Lemma 1.1, $\rho=3$: "by its list of exchanges". Now a sealed clause. |
| S0183 | depth 2, codim $\le2$ | S3886 | re-point | S4220 | Same, per block on $F_v$. Pass 4 Correct. |
| S0183 | $a_{\max}\le2$ | S4116 | re-point | S4220 | (c): depth $2+a_{\max}\le4$ on the span of three states. |
| S0203 | root | S0203 | refute | S4221 | N58: $t=(3,7,1,1)$, $P=Z_1$, three induced terms, $\chi=2$. |
| S0203 | exchange | S0133 | re-point | S4221 | Images in a rigid span are $s$ or 0, so independent. |
| S0203 | rank equality | S0142 | re-point | S4221 | Item (d). Pass 4 Correct. |
| S0203 | rank equality | S0158 | re-point | S4221 | Prop 4.2 cites route 06 Remark 4.4 only. Round 26 Gap unaffected. |
| S0203 | equalities | S0210 | re-point | S4221 | On the deprecated card, so it stays clean. |
| S0203 | equalities, exchange | S0404 | re-point | S4221 | The parenthetical equivalence. |
| S0203 | none | S0405 | drop | | Eigenvector clause on the children gives invariance (N90). Theorem 4.1(2) re-read. `related` keeps S4221. Pass 4 Correct. |
| S0203 | equalities, $Z$-type bound | S0440 | re-point | S4221 | (5), third clause. Pass 4 Correct. |
| S0203 | equalities | S0742 | re-point | S4221 | Induction on spans; each cell is a stabilizer-spanned span of dimension $\chi$. |
| S0208 | root | S0208 | refute | S4222 | N58: $Z^{c_0}Z^{c_L}$ also kills the $2L$. No live users. |
| S0400 | root | S0400 | refute | S4223 | N90: $W=\{1\}$ in a depth-2 pair, the bound reads $0\le2$. |
| S0400 | eigenvector | S0401 | re-point | S4223 | Prop 1.1 applied to $Z^b$. Pass 4 Correct. |
| S0400 | eigenvector | S0405 | re-point | S4223 | Prop 1.1 on nodes and children. Pass 4 Correct. |
| S0400 | eigenvector | S1961 | re-point | S4223 | Through S0401. Pass 4 Minor. |
| S0400 | eigenvector | S1962 | re-point | S4223 | At $P=X_{z_1}$. Pass 4 Correct. |
| S0441 | root | S0441 | refute | S4224 | N96: on $\mathbb F_2$, third piece at valuation 1, not 2. |
| S0441 | constant ratio | S0159 | re-point | S4224 | Parked question; cites the constant-ratio clause only. |
| S0441 | standing clauses | S0440 | re-point | S4224 | (6) has the range, not "exactly". Pass 4 Correct. |
| S0441 | exact subcase | S0442 | re-point | S4224 | (3): $v(t)\ge0>m+\delta$. Pass 4 Correct. |
| S0210 | root | S0210 | deprecate | S4225 | N58: non-$Z$ depth equality unproved. One-line change makes it true. |
| S0210 | $Z_i$ part | S0211 | re-point | S4225 | Sealed "Equivalently" concerns $Z_i$ only. |

## Real losses

None for any user. Withdrawn claims, none of them used:

- **S0210.** The depth equality for $P$ with nonzero $X$-part is no longer claimed. It is unproved, not refuted.
- **S0208.** Uniqueness of $Z^{c_0}$. True form, up to the factor $Z^{c_L}$, is in the Description only.
- **S0441.** "Exactly $m+\delta$" for a single third piece when $v(t)<m+\delta$. It is false there.

Closest calls:

- **S3881, S3886, S3024.** Their note reads "by its list of exchanges its rays have codimension $\le2$". The sealed list was wrong, but for one common support only (T1), (T2) occur, so the conclusion holds, in fact with codimension $\le1$. S4220 seals codimension $\le2$, the form they cite.
- **S0440(5).** It needs $e^{\min}(\Pi_\pm w)\le e$ for $Z$-type $P$, which the sealed proof reached through the literal induced vector. The Cramer repair (N58) gives it, and N96 re-proved it by Nakayama.
- **S0742.** "Rank-attaining span" means dimension $\chi$, so only the equalities are used, never the induced decomposition.

## Flags not chased

- S0143 and S0165 are Y5's roots and list S0203 (S0143 also S0208). Their successors must cite S4221, S4222 or nothing, not the roots. No plan line here.
- Dead users left alone: S0153, S0187, S0209, S2625, S3023, S3521, and the roots S0208, S0400, which still list S0203.
- S0145 has `superseded_by: S0441`, a chain S0145, S0441, S4224. Coordinator may shorten it.
- Sealed text of S0133, S0142, S0211, S0404, S0440 names a root. It cannot change; `superseded_by` is the pointer.
- S4220 to S4225 are `proved`, so re-pointing caps refereed users (for example S0185, S0421, S3881, S0133, S0142, S0742) at effective `proved` until someone referees them. Coordinator decides.
- S4223 no longer depends on the projection theorem, so S0401, S1961, S1962 are not capped by S4221.
- Route texts repeat the false forms: 05 Thm 2.1, 6.1; 06 Cor 3.2, Cor 3.5, Prop 5.1(4), hand-back 4, 9; round 26 route 03 Cor 1.2, Prop 3.2; `05-referee-r25-03.md` section 8. The new cards' Evidence warns for each except Prop 3.2, whose slip belongs to S0403 (N90).
- Route 05 cites "05 Lemma 2.1", which does not exist (N59).
- S0158's "However" part remains a heuristic (round 26 Gap). Not chased.
- S0159's Description still cites deprecated S0145, S0148.
- `related`-only cards naming the roots were not checked, apart from S0204 and S0316, which quote true clauses. No edit.
