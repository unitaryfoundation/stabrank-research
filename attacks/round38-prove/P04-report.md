# P04 report: pruned hypergraph slicing

Agent P04, round 38, 2026-10-31. Id block S4350-S4359; used S4350-S4356. Proofs: `attacks/round38-prove/P04-note.md`. Cards: `attacks/round38-prove/cards-P04/`. Plan: `attacks/round38-prove/plan-P04.jsonl`. Nothing was run. `ledger/`, `attacks/dicke-program/` and `writeup/dicke-proxy/` were not touched.

| card | outcome | target | reason, at most 25 words |
|---|---|---|---|
| S3335 | B | S4351, S4350, with S4342, S4343 | Undefined objects, placeholder, hull threshold, on-layer hypothesis, depth fails at Hadamard atoms. Clause 2 is really a lower bound on $M$. |
| S3336 | B | S4352, S4354, S3932 | Type $(3+1)$ cells empty, depth $4$ is a Hadamard depth, no cubic solver exists, the second step has no hypothesis of its own. |
| S3337 | B | S4353, S4354, S4355, S4345, S4346 | Jump 2 applies a $k=5$ card to a $k=7$ web; listed Type $(4)$ cells sit at Hadamard depths; no level 5, 6 web exists. |
| S3345 | B | S4356, S3694, S3685 | Clause 1 holds. "Sign" read in $\mu_4$ fails by example; $\gamma_{12}$ undefined; the Type $(2+2)$ congruence holds automatically. |

No outcome A, C or D. All four sealed texts have a fault that blocks A. S3335-S3337 have no well-defined statement to refute. S3345 has two readings of "sign" that differ in truth value, which the brief sends to B.

New cards, all `status: proved`:

| card | content | rests on P03 |
|---|---|---|
| S4350 | Low pairs and low triples absorb residual atoms of the shifted web: free budgets $t_2, t_3$, remainder $\mathcal{J}(t_2, t_3)$ and $\mathcal{O}$. | S4342 |
| S4351 | If $\mathcal{O} = \emptyset$ then $M^4 D_k(T_\#(e_{\mathrm{sh}}+4)) \ge \binom{n}{k}$. On-layer form. Empty-top case. | S4342, S4343 |
| S4352 | $k = 5$, cutoffs $a_\#+12$, $a_\#+17$: pair budget, conditional $M = \Omega_\delta(n^{5/2})$. | through S4350, S4351 |
| S4353 | $k = 7$, cutoffs $a_\#+17$, $a_\#+24$: triple budget, conditional $M = \Omega_\delta(n^{7/3})$. | through S4350, S4351 |
| S4354 | A web exact off $E$ plus singletons is a decomposition. Inequality for a second cutoff step. | S4342, clause 2 only |
| S4355 | Chain cells at every $p$: one ambient rank-one piece, depth at most $e_{\mathrm{sh}}$. | S4345 |
| S4356 | Gap-one sign lock: parity locked, sign fixed by the parity of $\tau_{l_4}\overline{\tau_{l_3}}$ at $e_4 \ge e_{\mathrm{sh}}+2$; floor sharp. | none |

If a referee rejects S4342, then S4350-S4353 and S4354(2) fall with it, and S3335-S3337 should stay `stated`. S4356 and S3345 are independent of P03.

## What each result says

**S3335.** Identify the sealed $e_{\mathrm{sh}}$ with $e_{\mathrm{cut}}$ of S3920. Clause 1 is then S4342 with an exception at Type $(4)$ Hadamard atoms of depth $e_{\mathrm{sh}}+3$, $e_{\mathrm{sh}}+4$. "A polynomial-in-$L$ decomposition" has no content as an upper bound. Its true form is the lower bound of S4351(1). One observation changes how the cards read: if shells really stop at $k-1$, as sealed, the cutoff $e_{\mathrm{sh}} = k-3$ gives $|L| \ge \binom{n}{k}/D_k(T^\flat(k, k-3))$ unconditionally (S4351(3), also S3931 at $d = 0$), and none of the hypergraph machinery is needed.

**S3336, S3337.** At $k = 5$ the useful budget is pairs, at $k = 7$ triples, as in S3644, S3641. S4353 at $e_{\mathrm{sh}} = 2$ has triple cutoff $t = 33$ for $n \ge 10$, against $41$ in S3625, and keeps only $\mathcal{O}$ of $\mathrm{Ov}_5$. Both are conditional. Neither proves S0045 or S0622.

**Cascades.** The cards of the S3920 family quantify over exact decompositions. S4354 makes a web exact by adding singletons, charged through $h_{E_1}(k)$. A second step then exists, at the same $k$, with a residual built from the first web's pieces. "$k_{\mathrm{eff}}$" has no meaning: S3621 keeps $k$ in its threshold.

**S3345.** The displayed congruence fixes only the parity of $\zeta_3$. Example with one cell, one coefficient tuple, $\zeta_2 = i$, both signs of $\zeta_3$: depths $(e_4+2, e_4+2, e_4+1, e_4)$, $\tau = (1, i, i(-1)^{x_1}, -(-i)^{x_1})$, deep sum $0$. The true lock is one level up, from $\zeta_4$ modulo $\varpi^2$, at $e_4 \ge e_{\mathrm{sh}}+2$, and that floor is sharp.

## Still open (outcome D)

None of the four is D. What the successors leave open:

- A bound on $\mathcal{O}$, $\mathcal{J}$. No card gives one, so S4350-S4353 prove nothing on S0045, S0622, S0023. At $k = 7$ a count of cells cannot do it (S3569).
- Type $(4)$ Hadamard atoms with quadratic signs of high rank. Phase-coefficient corrections have depth $e \ge e_{\mathrm{sh}}+3$ there. With linear signs one piece of depth at most $e_{\mathrm{sh}}$ on a codimension-2 flat suffices. In general this is open.
- Whether the on-layer hypothesis can replace the off-layer one. S4351(2) shows the gap. I have no proof and no counterexample.
- Whether a second step (S4354) ever beats one step at the lower cutoff.

## Flags not chased

1. S3339 (`stated`) uses S3335, S3336, S3337. Deprecating them taints it unless the edges are dropped or re-pointed to S4351, S4352, S4353.
2. S3336, S3337 use S3331, S3332, which P03 deprecates. Deprecating S3336, S3337 here makes that moot.
3. S3347's sealed Proof Summary still says "By S3345"; that step is S3694. Its `uses` is S2240 only, so nothing changes.
4. S3642, S3645 (Hilbert subcompleteness) could be restated on the remainder $\mathcal{J} \cup \mathcal{O}$ of S4352, S4353. Not examined.
5. S4356(2) gives a parity flat for gap-one cells at $e_4 = e_{\mathrm{sh}}+2$ that S3321 does not cover. S4340 uses this inside its proof. The note's section S4356 is a citable form.
6. S4341's depth exception, S4342(2), is in the coefficient form only. A statement of what is impossible at Hadamard atoms would need a lower bound on pieces, which no card has.
7. S3338 (refuted) uses S3335. Nothing needed.
