# Round 35, succ-04: successors for the refuted roots of round 32 route 04

Id block S3660-S3679. Cards in `attacks/round35-repair/cards-succ-04/`.

## Report table

Cards S3660-S3674, all `status: proved`, none refereed. Proofs in `attacks/round35-repair/succ-04-note.md`.

| root | successor id(s) | root verdict | dependent | action | reason, at most 30 words |
|---|---|---|---|---|---|
| S3320 | S3660, S3661 | refuted | S3321 | (a) re-point | `uses` becomes S2342, S2680, S2940, S3660, S3661. Proof: note section 2. Read "branches from S3320" as realized branches of S3660. |
| S3320 | S3660, S3661 | refuted | S3322 | (b) stays stated | $c_0(x)$ undefined, S2953 has no such periodicity. Re-point `uses` to S3660. True core is S3673. |
| S3320 | S3660, S3661 | refuted | S3323 | (b) stays stated | Clause 1 defines $\eta$ by a wrong mod-2 congruence; 1a overclaims. Re-point `uses` to S3660, S3661. Clause 3 is S3663. |
| S3320 | S3660, S3661 | refuted | S3325 | (b) stays stated | No $\tau_{l_4}$ lock at $e_4 \le e_{\mathrm{sh}}+2$, so the sealed formula is meaningless there. Deep regime is S3672. Re-point `uses`. |
| S3320 | S3660, S3661 | refuted | S3326 | (d) deprecate, superseded_by S3674 | Hypothesis $\eta_{b'} = i\eta_b$ contradicts S3661 ($-\eta_b$), so the card is vacuous. Nothing uses it. S3674 is the sign-corrected Lemma 1.3. |
| S3320 | S3660, S3661 | refuted | S3331 | (b) stays stated | Undefined $c_0(x)$, residual loci omitted, telescoping not supplied. Re-point S3329 to S3669, S3672; S3330 to S3670, S3671. |
| S3320 | S3660, S3661 | refuted | S3332 | (b) stays stated | Cascade Types A/B are not route Thm 4.3; no induction exists. Re-point `uses` to S3660, S3662, S3664, S3668. |
| S3320 | S3660, S3661 | refuted | S3333 | (b) stays stated | Item 1 for 4-cells is S3673; 2-cell clause, $3(e-2)$ barrier and item 2 unproved. Re-point S3327 to S3665. |
| S3320 | S3660, S3661 | refuted | S3339 | (b) stays stated | Tautological check, no log. Map `uses` by the table below and drop S3338. |
| S3324 | S3662 | refuted | none | | "$d_{l_4} = \tilde{c}_{1234}$" off by $c_{l_4}$; range $+1$ needs $+3$. |
| S3327 | S3664, S3665, S3666 | refuted | none | | Branch index covers 4 of 16 atoms; $\eta$ mod 2 ill-posed, with a spurious $i$. |
| S3328 | S3667, S3668 | refuted | none | | Clause 2b fails at $\zeta = +1$: $l_1 \equiv_{\mathrm{sh}} l_2$ is compatible with a coupled branch. |
| S3329 | S3669, S3672 | refuted | none | | Codim-2 flat cannot separate atoms; Type (4) has no ambient subflat. Boundary keeps only the depth bound. |
| S3330 | S3670, S3671 | refuted | S3335 | (b) stays stated | Placeholder "the prior result", wrong $e_{\mathrm{sh}}$; needs S3331. Re-point S3330 to S3670, S3671; S3334 to S3672. |
| S3330 | S3670, S3671 | refuted | S3336 | (b) stays stated | Type (3+1) cells empty; rests on S3335. Re-point `uses`. |
| S3330 | S3670, S3671 | refuted | S3337 | (b) stays stated | Two-jump cascade is not route Thm 5.3; rests on S3335, S3336. Re-point `uses`. |
| S3334 | S3672 | refuted | none | | $\dim A_{T,a(b)} = n-3$ contradicts $A_{T,a(b)} \subseteq A_T$; non-ledger objects. |
| S3338 | none | refuted | none | | $T_* = 0$ false; depends on S3335, no proof and no use except S3339. |

Mapping for `uses`: S3320 to S3660, S3661; S3324 to S3662; S3327 to S3664, S3665, S3666; S3328 to S3667, S3668; S3329 to S3669, S3672; S3330 to S3670, S3671; S3334 to S3672; S3338 dropped. For `superseded_by`: S3320 to S3660, S3324 to S3662, S3327 to S3664, S3328 to S3668, S3329 to S3672, S3330 to S3670, S3334 to S3672.

## Roots: what was wrong and what changed

**S3320.** Route Theorem 1.1 is the intended version, as the review says, but it is not free of error: (1.4) and (1.10) each carry a wrong conjugate. The correct relations are $\varpi^{e_3}c_{12} \equiv -\eta^*$ and $\varpi^{e_4}\tilde{c}_{123} \equiv -\zeta_{34}$. With the conjugate, the route's bullet "forces $\eta_b = \eta_{b_1}$" is false unless $\eta_{b_1} = \pm 1$. The coefficient formula $\tilde{c}_{1234}$ is unaffected, so these are repairs, but the successors' pointers lead with the note. The sealed S3320 has one error the review does not list: its congruences carry a spurious $i$ ($\zeta_{34}u_{l_4} \equiv iw_b$ should be $\equiv -w_b$), which picks the wrong parity class. One clause of S3320 is true and survives in S3661: the count of branches. I dropped the two-stage indexing in favour of $(\zeta, \eta) \in \mu_4^2$, so the partition is automatic.

**S3324.** The identity holds given the locks. S3662 fixes the range to $e_4 \ge e_{\mathrm{sh}}+3$ and replaces the false pivot claim by $L(d) = \tilde{c}_{1234} - L(c-d)$. The meaningful variable is $c - d$: a depth-lowering shift has $c_l - d_l \in M$, so $d_l \notin M$ for deep $l$.

**S3327, S3328, S3329.** Route Theorems 3.1-3.3 are correct apart from a sign slip ($\eta_{2,4} = +i\eta_{2,3}$, parity unaffected) and one real gap: Theorem 3.1(3) asserts $\Omega_T^\circ \cap A_{T,a(b)} = \Omega_{T,b}^\circ$ from injectivity among deep branches only. It needs separation from shallow and boundary branches $b'$ too, on which $a(b')$ is not defined. S3666 proves this by case analysis. The clause survives; the route's proof did not cover it.

**S3330.** Refuted stays, but note the literal text is vacuous rather than false: $d = 0$ satisfies clause 1. The intended reading ($c - d \in M$ with $d \in M$) is false since $v_\varpi(c_l) < -e_{\mathrm{sh}}$. S3670 states the intended theorem with branch-labelled edges and an explicit triangular condition. The route's proof is the one line "combine ... by induction"; the note writes the induction out. Dropped: the cyclomatic bound (a tautology with no use), route clause (2a) on the S3080 locus (unproved), and the Type 2+1+1 boundary parenthesis of (2c), which is vacuous by the first step of the S3660 proof.

**S3334.** S3672 keeps the codimension drop and the local rank-1 piece. It does not claim global elimination: that needs S3331, which remains `stated`.

**S3338.** No successor. Route Proposition 5.4 is a specialization of S3335, which has no proof; the "vacuous at $k=3$" framing assumes $e_{\max} = 2$, which is not a fact about arbitrary decompositions.

## Dependents

**S3321 (re-point).** The only dependent that goes through. Injectivity holds at every gap, including $\delta_{34} = 1$, by (G1) and (G2) of the note, which replace the route's appeal to S3081(1) in a different normalization. Its sealed text says "branches from S3320", which cannot be edited, so the coordinator should record in History that it is read with the branches of S3660. Add `attacks/round35-repair/succ-04-note.md#sec-2` to `proofs`. Its `uses` is now [S3000, S3002, S3081, S3320] and becomes [S2342, S2680, S2940, S3660, S3661]: the note's proof invokes none of S3000, S3002, S3081. The review's candidate status for `refereed` applies only after a referee reads the note.

**S3326 (deprecate).** This is my one departure from the brief's list of actions, since (d) is worded for a card that restates the root. S3326 does not restate S3320, but its hypothesis is unsatisfiable: on one cell the realized lower branches differ by $-1$ (S3661), never by $i$. Its statement is vacuous, nothing uses it, and S3674 holds the true content. If you prefer (b), re-pointing `uses` to S3660, S3661, S3662 keeps it honest as `stated`.

**S3325: one disagreement with the review.** The review says zero crosstalk at $\delta_{34} = 1$ is unproved. In the deep regime $e_4 \ge e_{\mathrm{sh}}+3$ it is proved: (G2) gives opposite parities of $\zeta_{34}$, so S3321 and S3672 cover it. The failure is only the boundary regime, where no $\tau_{l_4}$ lock exists. S3325 still stays `stated`, because its sealed range includes the boundary.

**S3322, S3323, S3333.** Each has a true core now carded (S3673, S3663, S3673 with S3083), but the sealed texts cannot be re-pointed: S3322 and S3323 contain undefined or wrong objects. They stay `stated` with `uses` mapped. If you want them out of the frontier, S3322 could be deprecated with `superseded_by: S3673`.

**S3331, S3332, S3335, S3336, S3337.** No change of substance. The successors remove the taint, so they will show as `stated`, not `tainted`. Their missing steps are their own: the telescoping of S3331, the cascade of S3332, and the master theorem S3335 behind S3336, S3337.

**S3339.** The script is unchanged and tautological on $c_4$. After `uses` is mapped it reads as a stated computation; S3338 must be dropped from `uses` or the card stays tainted.

## Notes for the coordinator

- Ids used: S3660-S3674. S3675-S3679 are free.
- Twelve cards are root successors. Three are extras with a stated reason: S3663 (needed by S3671), S3673 (true core of S3322 and of route Theorem 3.2(3)), S3674 (true content of S3326).
- Order matters: S3672 uses S3321, so S3321 must be re-pointed or S3672 shows as tainted.
- `uses` of the successors cite only S2240, S2342, S2680 (refereed), S2940, S2952 (proved), S3321, and each other. None uses S3081, S3083, S3085 or S3089, so they do not depend on the normalization differences of those cards.
- Nothing here is refereed. All proofs are mine, so `proved` is the right status. I checked the lock, the $\zeta_{34}$ relation, the $+$ sign of S3674 and the $\eta$ doubling by hand at depths $(5,5,4,3)$ and $(5,5,4,4)$, $e_{\mathrm{sh}} = 0$. No script was run, per the brief.
- The route file is left as it is. Its errors are listed in the note, section 7, so a reader of the route should be sent there.
- Programme consequence: the local algebra of route 04 stands on Type 2+1+1, 2+2 and 4 cells. Nothing global does. S3335-S3337 have no proof, and no card here bounds the residual locus, so route 04 establishes nothing on S0622 or S0023.
- `attacks/dicke-program/` and `writeup/dicke-proxy/` were not opened.
