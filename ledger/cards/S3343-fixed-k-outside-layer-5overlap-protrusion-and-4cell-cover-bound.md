---
id: S3343
title: Fixed-k Outside-Layer 5-Overlap Protrusion and 4-Cell Cover Bound
kind: theorem
status: refuted
referees: []
priority: high
tags: [gaussian-integers, symplectic-geometry, quadric-atoms, 4-overlap, 5-overlap, bent-cover, tree-surgery]
uses: [S2680, S2683, S2860, S2861, S2941, S2943, S3340, S3341, S3342, S3840]
related: [S0023, S0045, S0351, S2107, S3103]
proofs: [attacks/round32-krypton/05-symplectic-lagrangian-ov4-ov5-cascade.md]
date: 2026-10-26
round: attacks/round32-krypton
superseded_by: S3690
statement_sha: db62077b4320f640
---

## Statement

Fix an integer $k \ge 3$ and suppose the top-shell pair $\{l_1, l_2\}$ has quadratic residue character $\beta_{12}$ of symplectic rank $2r_{12} \ge 2$ on $L_{12} = \{\ell_{12} = 0\} \subseteq A_{12}$ (or on $\widetilde{L}_{12} = \{\ell_{12} = 1\}$). Let $T = \{l_1, l_2, l_3, l_4\} \in \binom{H_{\mathrm{deep}}}{4}$ be any Type $(2+1+1)$ or Type $(2+2)$ $4$-tuple with top pair $\{l_1, l_2\}$, and let
$$
d_{34} := \mathrm{codim}_{A_{12}}(A_{1234}) \in \{0, 1, \dots, 2k\}.
$$
Suppose $d_{34} < r_{12}$, and let $U_{\le T_*}$ denote the already-constructed union of $1$-flats from pure $2$-cells, pure $3$-cells, and any previously processed $4$-cells. Then:

1. **Forced Protrusion into $U_{\le T_*} \cup \mathrm{Ov}_5(H_{\mathrm{deep}})$:** On the $4$-way intersection $A_{1234}$, the complement of the pure $4$-cell $\Omega_T^\circ$ inside the valid parity hyperplane $H_T \subseteq A_{1234}$ contains at least one full conditional quadric level set of $\beta_{12}|_{H_T}$ (or $(\beta_{12} \oplus \ell_{13})|_{H_T}$, $(\beta_{12} \oplus \ell_{34})|_{H_T}$). By the affine slicing bound for non-degenerate quadratic forms of rank $2r_{12}$ restricted to codimension $d_{34} + 1 \le r_{12}$, this forbidden quadric level set has cardinality at least
   $$
   \left| A_{1234} \setminus \Omega_T^\circ \right| \ge \frac{1}{2}\left(1 - 2^{-(r_{12} - d_{34})}\right) |A_{1234}| \ge \frac{1}{4} |A_{1234}|.
   $$
   Since every point $x \in A_{1234} \setminus \Omega_T^\circ$ satisfies $T \subseteq T_{\mathrm{deep}}(x)$, either $x \in U_{\le T_*}$ or $|T_{\mathrm{deep}}(x)| \ge 5$, so
   $$
   \left| A_{1234} \cap \left( U_{\le T_*} \cup \mathrm{Ov}_5(H_{\mathrm{deep}}) \right) \right| \ge \frac{1}{2}\left(1 - 2^{-(r_{12} - d_{34})}\right) |A_{1234}|.
   $$

2. **Minimum $1$-Flat Cover Cost on $\Omega_T^\circ$:** If $\Omega_T^\circ \neq \emptyset$ and any collection of $1$-flats $\mathcal{F}_T$ inside $A_{1234}$ covers $\Omega_T^\circ$ without protruding outside the active quadric slice of $\Omega_T^\circ$, then every flat $F \in \mathcal{F}_T$ must be totally isotropic for the restricted quadratic form on $H_T$, forcing
   $$
   \mathrm{codim}_{A_{1234}}(F) \ge r_{12} - d_{34} + 1 \implies |\mathcal{F}_T| \ge 2^{r_{12} - d_{34}}.
   $$

3. **Isotropy Threshold for $\mathrm{Ov}_5$-Avoiding $4$-Cells:** Consequently, if $\mathrm{Ov}_5(H_{\mathrm{deep}}) \cap A_{1234} \subseteq U_{\le T_*}$ and $\Omega_T^\circ$ is covered by $O(1)$ subflats inside $A_{1234} \setminus U_{\le T_*}$, then $d_{34}$ cannot be strictly smaller than $r_{12} - O(1)$; in the exact zero-protrusion regime $(A_{1234} \cap H_T) \setminus U_{\le T_*} \subseteq \Omega_T^\circ$, the subspace $A_{1234} \cap H_T$ must be totally isotropic for $\beta_{12}$, forcing
   $$
   \mathrm{codim}_{A_{12}}(A_{1234}) = d_{34} \ge r_{12}.
   $$

## Proof Summary

By `S3340` and `S3341`, $\Omega_T^\circ$ is confined to a single quadratic level set $Q_T^{\mathrm{act}} = \{x \in H_T : q_T(x) = c_T\}$ inside the parity hyperplane $H_T \subseteq A_{1234}$, where $q_T$ differs from $\beta_{12}$ by at most an $\mathbb{F}_2$-linear functional and therefore has the same symplectic rank $2r_{12}$ on $A_{12}$. Restricting $q_T$ to $H_T$ (codimension $\le d_{34} + 1$ in $A_{12}$) leaves symplectic rank $2r' \ge 2(r_{12} - d_{34}) \ge 2$, so the opposite level set $Q_T^{\mathrm{forb}} = H_T \setminus Q_T^{\mathrm{act}}$ has size $\ge \frac{1}{2}(1 - 2^{-(r_{12}-d_{34})})|H_T| = \frac{1}{4}(1 - 2^{-(r_{12}-d_{34})})|A_{1234}|$. Adding the opposite linear parity hyperplane $A_{1234} \setminus H_T$ (size $\frac{1}{2}|A_{1234}|$) and noting that every point of $A_{1234} \setminus \Omega_T^\circ$ lies in $U_{\le T_*} \cup \mathrm{Ov}_5(H_{\mathrm{deep}})$ yields all three claims.

## Evidence

- 2026-10-29 refuted by the coordinator referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Route 05, Agent 05): part 2 cover count fails when $\Omega_T^\circ$ is a point

Refuted in round 35: the counterexample is in `attacks/round35-repair/succ-05b-report.md`, under this card.

## History

- 2026-10-29 status set to `refuted` after the round-32 referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`): verdict Wrong. A corrected successor card should cite this one under `superseded_by` when written.
- 2026-10-30 attacks/round35-repair/succ-05b-report.md: part 2 count fails for a point and for a full slice, the +1 is false, part 3 vacuous under $U$, part 1 needs $e_1\ge e_{\mathrm{sh}}+3$.
- 2026-10-30 attacks/round35-repair/W2-D-report.md open items: S2942 re-pointed to S3840.
