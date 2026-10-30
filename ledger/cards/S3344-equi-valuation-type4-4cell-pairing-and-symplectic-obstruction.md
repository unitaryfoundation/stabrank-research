---
id: S3344
title: Equi-Valuation Type 4 4-Cell Pairing and Symplectic Obstruction
kind: theorem
status: refuted
referees: []
priority: normal
tags: [gaussian-integers, symplectic-geometry, quadric-atoms, 4-overlap, valuation-stratification]
uses: [S2680, S2683, S2860, S2861, S2941, S3060, S3340, S3341, S3840]
related: [S0023, S0351, S2107, S3103]
proofs: [attacks/round32-krypton/05-symplectic-lagrangian-ov4-ov5-cascade.md]
date: 2026-10-26
round: attacks/round32-krypton
superseded_by: S3686
statement_sha: 206cb0f93f57b088
---

## Statement

Let $T = \{l_1, l_2, l_3, l_4\} \in \binom{H_{\mathrm{deep}}}{4}$ be an equi-valuation Type $(4)$ $4$-tuple with $e_1 = e_2 = e_3 = e_4 = e_* \ge e_{\mathrm{sh}} + 2$. Then on $\Omega_T^\circ$:

1. **Mod-$\varpi^2$ Complete Pairing Partition:** Every $x \in \Omega_T^\circ$ satisfies $\ell_{12}(x) \oplus \ell_{34}(x) = 0$ and $\ell_{13}(x) \oplus \ell_{24}(x) = 0$. Consequently, $\Omega_T^\circ$ partitions into two disjoint pairing branches:
   - **Branch A ($\ell_{12}(x) = \ell_{34}(x) = 0$):** Here $u_{l_1} + u_{l_2} \equiv 0 \pmod{\varpi^2}$ and $u_{l_3} + u_{l_4} \equiv 0 \pmod{\varpi^2}$, and the mod-$\varpi^3$ balance enforces the coupled quadratic lock
     $$
     \beta_{12}(x) \oplus \beta_{34}(x) \oplus \ell_{13}(x) = 0.
     $$
   - **Branch B ($\ell_{12}(x) = \ell_{34}(x) = 1$):** Here $\ell_{13}(x) = \ell_{24}(x) = 0$ ( else $\ell_{14} = \ell_{12} \oplus \ell_{13} = 0$, swapping the roles of $l_3$ and $l_4$), and the mod-$\varpi^3$ balance enforces
     $$
     \beta_{13}(x) \oplus \beta_{24}(x) = 1 \quad (\text{when } \ell_{13} = 0) \qquad \text{or} \qquad \beta_{14}(x) \oplus \beta_{23}(x) = 1 \quad (\text{when } \ell_{14} = 0).
     $$

2. **Symplectic Rank Obstruction on Equi-Valuation $4$-Cells:** On Branch A, the active set is cut out inside $\{\ell_{12} = \ell_{34} = 0\} \subseteq A_{1234}$ by the quadratic equation $\beta_{12}(x) \oplus \beta_{34}(x) \oplus \ell_{13}(x) = 0$. The bilinear polarization of $\beta_{12} \oplus \beta_{34}$ on $V_{1234}$ is $\omega_{12} + \omega_{34}$. Whenever $\mathrm{rank}(\omega_{12} + \omega_{34})|_{V_{1234}} = 2r_{1234} \ge 2$, at least $\frac{1}{2}(1 - 2^{-r_{1234}})$ of the branch is forbidden on $\Omega_T^\circ$ and forced into $\mathrm{Ov}_5(H_{\mathrm{deep}})$.

## Proof Summary

Dividing the 4-term equi-valuation congruence $\sum_{j=1}^4 u_{l_j}(x) \equiv 0 \pmod{\varpi^3}$ by $u_{l_1}(x)$ and grouping $(1 + u_{l_2}/u_{l_1}) + (u_{l_3}/u_{l_1})(1 + u_{l_4}/u_{l_3}) \equiv 0 \pmod{\varpi^3}$ shows at order $\varpi^1$ that $(1 + \ell_{12}) \oplus (1 + \ell_{34}) = 0$, so $\ell_{12} = \ell_{34}$. Expanding to order $\varpi^2$ on Branch A ($\ell_{12} = \ell_{34} = 0$) gives $\varpi^2 \beta_{12} + (1 + \varpi \ell_{13})\varpi^2 \beta_{34}$ plus the cross-unit shift, reducing over $\mathbb{F}_2$ to $\beta_{12} \oplus \beta_{34} \oplus \ell_{13} = 0$; Branch B follows by permuting the four equi-valuation indices so that the paired units are $(l_1, l_3)$ and $(l_2, l_4)$ (or $(l_1, l_4)$ and $(l_2, l_3)$).

## Evidence

- 2026-10-29 refuted by the coordinator referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Route 05, Agent 05): lock $\beta_{12}\oplus\beta_{34}\oplus\ell_{13}=0$ false ($\tau=(1,-1,i,-i)$); route Thm 2.2 has $\beta_{12}\oplus\beta_{34}=0$

Refuted in round 35: the counterexample is in `attacks/round35-repair/succ-05a-report.md`, under this card.

## History

- 2026-10-29 status set to `refuted` after the round-32 referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`): verdict Wrong. A corrected successor card should cite this one under `superseded_by` when written.
- 2026-10-30 attacks/round35-repair/succ-05a-report.md: Branch A has a spurious $\ell_{13}$, Branch B constant should be $0$, and depth must be $+3$.
- 2026-10-30 attacks/round35-repair/W2-D-report.md open items: S2942 re-pointed to S3840.
