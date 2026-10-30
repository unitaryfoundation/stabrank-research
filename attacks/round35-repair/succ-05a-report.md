# succ-05a report (roots S3341, S3342, S3344)

Cards: `attacks/round35-repair/cards-succ-05a/` (S3680-S3689, all ten ids used). Proofs: `attacks/round35-repair/succ-05a-note.md`. Nothing was run.

## Report table

| root | successor id(s) | root verdict | dependent | action | reason, at most 30 words |
|---|---|---|---|---|---|
| S3341 | S3682, S3685 | refuted | - | - | $\delta=1$ lock false at $e_3=e_{\mathrm{sh}}+1$ (S3689); $\gamma_{12}$ clauses ill-defined, replaced by the constant bit $\rho_{12}$ at $e_3\ge e_{\mathrm{sh}}+3$. |
| S3342 | S3680, S3681, S3683, S3684 | refuted | - | - | Lock false at $e_1=e_{\mathrm{sh}}+2$; holds at $+3$ for every $m_1$, linear part at $+2$; "density 1/4" dropped, replaced by forcing inside $A_T$. |
| S3344 | S3686, S3687 | refuted | - | - | Branch A has a spurious $\ell_{13}$; Branch B constant is wrong too (should be $0$); depth must be $+3$. |
| S3340 (sibling) | S3681 | deprecated (recommended) | - | - | Parts 1, 2 (first sentence), 3 are S3681 at $m=4$, true as sealed; only the ill-defined $\gamma_{12}$ clause fails. |
| S3341, S3344 | S3682, S3685 | - | S3345 | (b) stays stated | Clause 1 is S2240(1). Clause 2: $\gamma_{12}$ undefined; a mod $\varpi^3$ congruence cannot see $\ell_{13}$, needs S3685 at $e_1\ge e_{\mathrm{sh}}+4$. |
| S3341 (via S3345) | none needed | - | S3346 | (a) re-point | Invokes no clause of S3341 and not S3345; proof is S2240(1) plus S2400(1) at every depth. `uses`: [S2240, S2400]. |
| S3341 (via S3345) | none needed | - | S3347 | (a) re-point | Its one citation is S3345(1), which is S2240(1); no depth floor used. `uses`: [S2240]. |
| S3341, S3342 | S3680, S3681 | - | S3349 | (c) refute | Sealed $e_1\ge e_{\mathrm{sh}}+2$: note E1 at $r=0$ (S3688) violates Type (2+2) clause 1. At $+3$ it is S3680, S3681 on isotropic flats. |
| S3341 | S3683 | - | S3350 | (c) refute | Clause 1 false at $+2$: S3689 $m=4$, $d_{34}=0<r_{12}$, pure cell fills $A_{1234}$. Clause 3 waits on the S3348(3) successor. |
| S3341, S3342 | S3683 | - | S3352 | (c) refute | Part 2 false at $+2$: E3 with $r\ge3$, codimension 2, nothing forced. Part 1 is S2860(2); at $+3$ part 2 is S3683. |
| S3341 | S3683 | - | S3353 | (c) refute | Regime I false at $e_3=e_{\mathrm{sh}}+1$ (S3689 $m=4$); "exactly one regime" false, lock is per atom; regimes II, III rest on S3350, S3351. |
| S3341, S3342 | S3681 | - | S3354 | (b) stays stated | Clause 1 is S3681 restricted to a leaf, only at $+3$; clause 2 rests on S3351 and is vague. Not refuted: clause 1 is formal, about the equation. |
| S3342 | S3681 | - | S3355 | (c) refute | Preamble and forbidden-slice bullet false at $e_1=e_{\mathrm{sh}}+2$: S3689 $m=3$ has codimension 1, $\Omega^\circ$ fills $A_{123}$, leaves $Q^{\mathrm{act}}$ on $\{q=1\}$. |

Re-point map for `uses`: S3341 to S3682 (S3685 where the $\gamma$ clause is read); S3342 to S3680, S3681, S3683, S3684 as needed; S3344 to S3686, S3687; S3340 to S3681. S3345 clause 1 to S2240. None of the successors uses S3340, S3341, S3342, S3344 or S3345.

## Root S3341

Clause 1 (gap 1) false at $e_3=e_4=e_{\mathrm{sh}}+1$: the review's point $\omega=1,1,1$ is now a true decomposition by S3688. Clause 2 first sentence ($\delta\ge2$) was true as sealed, since $\delta\ge2$ forces $e_1\ge e_{\mathrm{sh}}+3$. The $\gamma_{12}$ clauses: S3340's defining equation has no solution at $\ell_{12}=0$ (valuation $\ge2$ against $1$), and S3341 uses $\gamma_{12}$ only there. The true datum is the constant bit $\rho_{12}$ of the top-pair remainders; read $\gamma_{12}=1\oplus\rho_{12}$. S3685 needs $e_3\ge e_{\mathrm{sh}}+3$, so the sealed $+2$ is off by one. Dropped for lack of a user: route Thm 1.2(3) dual isotropy, and the $\delta=2$ bit ($\ell_{34}=\rho_{12}$, one line in the note).

## Root S3342

The $(1,i,i)$ point is realized by S3688. Successors extend to every $m_1\ge0$: the route's restriction to even $m_1$ or $m_1=1$ is unnecessary (note section 1). "Density 1/4 of $A_{12}$" has no proof and no meaning when $A_T$ is small; S3683 is the true statement, inside $A_T$, with the restricted rank $\rho\ge r_{12}-c$.

## Root S3344

Beyond the review's fault in Branch A, Branch B is also false: at $\tau=(1,i,1,i)$ the sealed $\beta_{13}\oplus\beta_{24}=1$ fails, the correct constant is $0$. The sealed depth $+2$ is too weak for either quadratic clause ($\tau=(1,1,1,-1)$). The pairing law $\ell_{12}=\ell_{34}$ is the only clause that survives at $+2$; no card needs it there, so S3686 states all at $+3$. Dropped for lack of a user: route Thm 2.2(2), second bullet.

## Sibling S3340

Not a root and not given an id of its own. Type (2+1+1) with $e_4\ge e_{\mathrm{sh}}+1$ forces $e_1\ge e_{\mathrm{sh}}+3$, so parts 1, 2 first sentence and 3 hold as sealed; they are rows 1-3 of the table in note section 1. Part 2 second sentence uses the ill-defined $\gamma_{12}$; its correct form is $\ell_{13}=\rho_{12}$ (note section 2, one line, no user). Recommendation: `deprecated`, `superseded_by: S3681`; every dependent re-points to S3681, which is `proved` where S3340 is `stated`.

## Dependents

**S3346, S3347: the question asked.** Neither invokes any clause of S3341, S3342 or S3344, so "covered by a successor at $e_{\mathrm{sh}}+3$" does not arise and a floor would be a needless restriction. Neither lists S3341; the taint is S3346 to S3345 to S3341, and S3347 to S3345 to S3341, S3344. In S3346 the proof is the atom definition, S2240(1) and S2400(1); S3345 appears only in a route parenthetical on when the hypothesis holds, and the card takes the congruence as a hypothesis. In S3347 the single step "By `S3345`" is clause 1 of S3345, which is S2240(1) divided by a unit. Both proofs were checked line by line against the balance (note section 6). S2240 and S2400 are effectively `refereed` in INDEX, so with the trimmed `uses` S3346 is effectively `proved` and S3347 stays `refereed`.

**Refutations (c): why not just "stated".** The review has S3349, S3350, S3352, S3353, S3355 as Overclaimed. S3688 turns the depth gap into true counterexamples, recorded as S3689 (E1, E2) and note section 5 (E3). The construction is legal because these cards quantify over all decompositions: deep pieces, shallow high blocks cancelling them, singletons on $\Lambda_k$. If the coordinator prefers to keep them `stated` as the review did, the re-point map above still removes the taint. E1, E2, E3 name the missing hypothesis: $e_1\ge e_{\mathrm{sh}}+3$.

- S3349: E1 with $r=0$ is $\tau=(1,1,1,-1)$. Also "codimension 1 or 2" is wrong at any depth: codimension 0 occurs when both forms are constant.
- S3350: E1 with $r\ge1$. Clause 2 is S2240(1) on an atom. Clause 3 waits on the S3348(3) successor (succ-05b). Without $e_3<e_1$ the card also admits Type (4), where the lock is S3686, not $\beta_{12}$.
- S3352: read $U_{\le2}$ as $U_{\le T_*}$. Bullet 1 of part 2 at $\Delta d_3=2$ is refuted by E3 with $r\ge3$.
- S3353: E1 refutes Regime I. Its regimes II, III are also ill-posed, since $\sum_j\zeta_jc_{l_j}$ varies by atom.
- S3355: E2. Both $\{q=0\}$ and $\{q=1\}$ of $A_{123}$ lie in $\Omega_{T_3}^\circ$, while $Q^{\mathrm{act}}$ is $\{q=0\}$.

**S3345.** After re-pointing, no live card depends on it: S3346, S3347 drop it, S3350, S3355 are refuted, and only S3348 (succ-05b) remains. Its clause 1 is S2240(1). It can stay `stated` as a record.

## For succ-05b and the coordinator

- S3343(1) successor: S3683 and S3684 supply the forcing and the isotropy at $e_1\ge e_{\mathrm{sh}}+3$. S3684 fixes a route slip: the hypothesis must be on $\Omega_T^\circ$, not on $C_T^{\mathrm{deep}}$.
- S3348(1) successor: S3682, S3685 give the mod $\varpi^4$ locks. The route's exact identity $\tau_{l_1}+\tau_{l_2}+\varpi(\tau_{l_3}+\tau_{l_4})=0$ is false in general: $\omega_{12}=1$, $\omega_{34}=i$, $\omega_{13}=-i$ satisfies S3685 and gives $4$.
- Route alternative "or restrict to $A\setminus\Lambda_k$ at $e_{\mathrm{sh}}=0$": false for depth claims, since shallow high pieces may be active there (S3688). No successor carries it. In S2861 it is harmless: its hypothesis $E\ge e_{\mathrm{sh}}+3$ already gives the lock, and the case it excludes needs no exclusion.
- S3688 applies to any round-32 card stated without a depth floor; other succ agents may want it.
