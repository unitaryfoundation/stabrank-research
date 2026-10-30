---
id: S2804
slug: odd-parity-hyperplane-covering-4overlap-forcing
title: Odd-parity hyperplane covering on leader-pair flats and 4-overlap density forcing
kind: theorem
status: refuted
referees: [attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
priority: high
tags: [k-general, carry, 2-adic, pair-web, ov3, ov4, odd-parity-hyperplane]
uses: [S0052, S2241, S2343, S2401, S2403, S2802, S2803]
related: [S2108]
proofs: [attacks/round31-argon/26-point-anchored-hyperplane-ov3.md, attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
created: 2026-10-22
date: 2026-10-22
superseded_by: S3874
statement_sha: 1fab7a9a51df435c
---

## Statement

Let $\{l_1, l_2\} \in \binom{H_{\mathrm{deep}}}{2}$ be an equal-depth pair with $e_1 = e_2 \ge a_2 > T_* - a_2 + 4$ and $d_{12} = \dim A_{12} > T_* + 2$ such that $\lambda_{l_1} - \lambda_{l_2} \not\equiv \mathrm{const} \pmod 2$ on $A_{12}$. Let $b_{12}^{\mathrm{even}} \in \{0,1\}$ be the unique parity on which $c_{l_1}\phi_{l_1} + c_{l_2}\phi_{l_2}$ can vanish at $\mathrm{Ov}_2$, and define the **odd-parity affine hyperplane**
$$H_{12}^{\mathrm{odd}} := \{x \in A_{12} : \lambda_{l_1}(x) - \lambda_{l_2}(x) \equiv 1 - b_{12}^{\mathrm{even}} \pmod 2\}, \qquad \dim H_{12}^{\mathrm{odd}} = d_{12} - 1.$$

1. (**Exact valuation and single-shelf 3-cell restriction on $H_{12}^{\mathrm{odd}}$**) At every point $x \in H_{12}^{\mathrm{odd}}$, the two-term sum $c_{l_1}\phi_{l_1}(x) + c_{l_2}\phi_{l_2}(x) = 2^{-e_1} i^{\lambda_{l_1}(x)} (\alpha_{l_1} \pm i \alpha_{l_2})$ has exact 2-adic valuation $-e_1 + \frac{1}{2}$ (a Gaussian prime $1 \pm i$ times a unit, which never vanishes). Consequently:
   - $H_{12}^{\mathrm{odd}} \cap C_{\{l_1,l_2\}}^{\mathrm{deep}} \cap (\Lambda_k \setminus \{0^n\}) = \emptyset$ (no 2-cell points exist on $H_{12}^{\mathrm{odd}}$);
   - By `S2403` (Depth-Gap Rigidification), no 3-cell $T = \{l_1, l_2, l_3\}$ with depth gap $\delta = e_1 - e_3 \ge 2$ or with $e_3 > e_1$ (unless two states tie at the top) can cancel $c_{l_1}\phi_{l_1} + c_{l_2}\phi_{l_2}$ on $H_{12}^{\mathrm{odd}}$. Specifically, every 3-cell point $x \in H_{12}^{\mathrm{odd}} \cap C_{\{l_1,l_2,l_3\}}^{\mathrm{deep}} \cap (\Lambda_k \setminus \{0^n\})$ must have $e_{l_3} \in \{e_1 - 1, e_1\}$.

2. (**Odd-parity hyperplane covering dichotomy and 4-overlap forcing**) On $H_{12}^{\mathrm{odd}}$, the two-term sum plus shallow truncation $W_{12} := (c_{l_1}\phi_{l_1} + c_{l_2}\phi_{l_2} + G_{\mathrm{sh}}^{\mathrm{trunc}})|_{H_{12}^{\mathrm{odd}}}$ has non-zero valuation bounded by $e_{\mathrm{sh}} + 1$, and vanishes on at most an affine subflat $Z_{12}^{\mathrm{odd}} \subseteq H_{12}^{\mathrm{odd}}$ of codimension $\ge 1$ (size $\le \frac{1}{2}|H_{12}^{\mathrm{odd}}|$). Since $d_{12} - 1 \ge T_* + 2$, `S0052` forces every point of $H_{12}^{\mathrm{odd}} \setminus Z_{12}^{\mathrm{odd}}$ to be punctured by at least one deep state $l_3 \in H_{\mathrm{deep}} \setminus \{l_1, l_2\}$:
   $$H_{12}^{\mathrm{odd}} \setminus Z_{12}^{\mathrm{odd}} \;\subseteq\; \left(\bigcup_{l_3 \in H_{= e_1 - 1} \cup H_{= e_1} \setminus \{l_1,l_2\}} (H_{12}^{\mathrm{odd}} \cap B_{l_3})\right) \;\cup\; (H_{12}^{\mathrm{odd}} \cap \mathrm{Ov}_4(H_{\mathrm{deep}})).$$
   Consequently, letting $M_{\mathrm{adj}}(e_1) := |H_{= e_1 - 1} \cup H_{= e_1} \setminus \{l_1, l_2\}|$, one of the following two alternatives must hold:
   - (**High-dimension triple flat forced and pruned by `S2802`**) There exists $l_3 \in H_{= e_1 - 1} \cup H_{= e_1} \setminus \{l_1, l_2\}$ such that $\dim(A_{12} \cap B_{l_3}) \ge d_{12} - \lceil \log_2 M_{\mathrm{adj}}(e_1) \rceil - 3$, whose 3-cell layer intersection $\Omega_{\{l_1,l_2,l_3\}}^\circ$ has affine hull dimension $\le T_* + 1$ by `S2802(2)` and therefore covers at most $2^{T_* + 1}$ points of $H_{12}^{\mathrm{odd}} \cap B_{l_3}$; or
   - (**Heavy 4-overlap forcing**) At least $\frac{3}{8}|H_{12}^{\mathrm{odd}}| = \frac{3}{16} 2^{d_{12}}$ points of $H_{12}^{\mathrm{odd}}$ lie in $\mathrm{Ov}_4(H_{\mathrm{deep}})$ (or in $B_{l_4}$ for states $l_4$ outside $H_{= e_1 - 1} \cup H_{= e_1}$ whose unpunctured 3-cells cannot support any points of $\Lambda_k \setminus \{0^n\}$ by `S2403`).

## Proof Sketch

On $H_{12}^{\mathrm{odd}}$, $\lambda_{l_1}(x) - \lambda_{l_2}(x) \equiv \pm 1 \pmod 4$, so $i^{\lambda_{l_1}(x)}\alpha_{l_1} + i^{\lambda_{l_2}(x)}\alpha_{l_2} = i^{\lambda_{l_1}(x)}(\alpha_{l_1} \pm i\alpha_{l_2})$ has 2-adic valuation $\frac{1}{2}$ everywhere on $H_{12}^{\mathrm{odd}}$. By `S2403(1)`, in a 3-cell $T = \{l_1, l_2, l_3\}$ with $e_1 = e_2 > e_3$, this half-integral valuation (corresponding to $2^{2e_1}|g_{12}(x)|^2 \equiv 2 \pmod 4$) can only be compensated by a third state $l_3$ if $\delta = e_1 - e_3 = 1$, i.e., $e_{l_3} = e_1 - 1$ (or $e_{l_3} = e_1$). Outside $Z_{12}^{\mathrm{odd}}$ (which has measure $\le \frac{1}{2}|H_{12}^{\mathrm{odd}}|$), `S0052` prohibits unpunctured points of $H_{12}^{\mathrm{odd}}$, so every point of $H_{12}^{\mathrm{odd}} \setminus Z_{12}^{\mathrm{odd}}$ is covered by $\bigcup_{l_3 \in H_{=e_1-1}\cup H_{=e_1}} (H_{12}^{\mathrm{odd}} \cap B_{l_3})$ or by states from other shelves (which must be further punctured into $\mathrm{Ov}_4(H_{\mathrm{deep}})$ to survive on $\Lambda_k$). Full details in `attacks/round31-argon/26-point-anchored-hyperplane-ov3.md`, Section 5.

## Evidence

Refuted in round 35: the counterexample is in `attacks/round35-repair/referee-X1.md`, under this card.

## History

- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-X1.md`): Wrong. Clause 2 dropped $U_{\le T_*}$ and the bound on $\lvert L\rvert$: E4 has no third piece and no $\mathrm{Ov}_4$. W2-E's gadget breaks the hull tail. Clause 1's bullets need $\setminus U_{\le T_*}$. |
- 2026-10-30 attacks/round35-repair/W2-E-report.md: strong form S2804(2) falls to the twisted example $c-c\,i^{x_1}-c(1-i)\mathbf 1_{\{x_1=1\}}\equiv0$; S2804(1) is true but unused alone; successor S3874.
