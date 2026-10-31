---
id: S2341
slug: deep-2cell-quantum-overlap-and-code-merging-dichotomy
title: Deep 2-cell quantum overlap bound and code-merging dichotomy on H_deep
kind: theorem
status: refuted
referees: [attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
priority: high
tags: [deep-cells, code-merging, overlap-dichotomy, quadratic-phase, H-deep]
uses: [S0001, S2142, S2240, S2241, S2242, S2340]
assumes: []
concludes: []
updated: 2026-04-13
proofs: [attacks/round31-argon/03-dicke-code-merging-multiplicity.md, attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
round: attacks/round31-argon
date: 2026-10-22
superseded_by: S4262
related: [S4262]
statement_sha: 40d9beed4da496e1
---

## Statement

In the setup of S2142 and S2241-S2242, let $H_{\mathrm{deep}} = \{l \in H : e_l \ge e_{\mathrm{sh}} + 1\}$ with $m := |H_{\mathrm{deep}}|$, let $|s_l\rangle = 2^{-d_l/2}\sum_{x \in A_l} \tau_l(x)|x\rangle$ be the normalized stabilizer states with rank-$1$ projectors $P_l = |s_l\rangle\langle s_l|$, and for $l \ne l' \in H_{\mathrm{deep}}$ write $c(l,l') := \mathrm{codim}_{A_l}(A_l \cap A_{l'})$ and $r_{ll'} := \operatorname{rank}_{\mathbb{F}_2}((\widetilde{B}_{\tau_l} - \widetilde{B}_{\tau_{l'}})|_{W_{ll'} \times W_{ll'}})$.

1. **(Exact atom density from symplectic defect rank)** On any non-empty pairwise intersection $A_l \cap A_{l'}$, the phase-ratio level sets $Q_{ll'}(\zeta) := \{x \in A_l \cap A_{l'} : \bar{\tau}_l(x)\tau_{l'}(x) = \zeta\}$ ($\zeta \in \mu_4$) satisfy
   $$
   \frac{|Q_{ll'}(\zeta)|}{|A_l \cap A_{l'}|} \le \frac{1}{2} + \frac{1}{2} 2^{-r_{ll'}/2} \qquad \text{for every } \zeta \in \mu_4 \text{ whenever } \bar{\tau}_l\tau_{l'} \text{ is non-constant on } A_l \cap A_{l'}.
   $$
   In particular, whenever $\bar{\tau}_l\tau_{l'}$ is non-constant on $A_l \cap A_{l'}$, every single phase atom has density at most $3/4$:
   $$
   |Q_{ll'}(\zeta)| \le \frac{3}{4} |A_l \cap A_{l'}|.
   $$

2. **(Lower bound on quantum overlap from deep 2-cell mass)** For every distinct pair $l, l' \in H_{\mathrm{deep}}$ with $\max(e_l, e_{l'}) \ge e_{\mathrm{sh}} + 3$, the deep 2-cell $C_{\{l,l'\}}^{\mathrm{deep}} \setminus U_{\le T_*}$ is contained in a single phase atom $Q_{ll'}(\zeta_*)$, and consequently
   $$
   \|P_l P_{l'}\|_{\mathrm{op}} = |\langle s_l | s_{l'} \rangle| \ge 2^{-\bigl(c(l,l') + c(l',l)\bigr)/2} \left(\frac{2\bigl|C_{\{l,l'\}}^{\mathrm{deep}} \setminus U_{\le T_*}\bigr|}{|A_l \cap A_{l'}|} - 1\right).
   $$
   Moreover:
   - If $|C_{\{l,l'\}}^{\mathrm{deep}} \setminus U_{\le T_*}| > \frac{1}{2}|A_l \cap A_{l'}|$, then $\langle s_l | s_{l'} \rangle \ne 0$, the merged code satisfies $\dim \mathcal{C}(s_l, s_{l'}) = 2^{c(l,l') + c(l',l) + r_{ll'}}$, and $r_{ll'} < 2 \log_2\!\bigl(1 / (2\alpha_{ll'} - 1)\bigr)$ where $\alpha_{ll'} := |C_{\{l,l'\}}^{\mathrm{deep}} \setminus U_{\le T_*}| / |A_l \cap A_{l'}|$.
   - If $|C_{\{l,l'\}}^{\mathrm{deep}} \setminus U_{\le T_*}| > \frac{3}{4}|A_l \cap A_{l'}|$, then $r_{ll'} = 0$ and $\bar{\tau}_l \tau_{l'} \equiv \zeta_*$ is constant on all of $A_l \cap A_{l'}$, so $\dim \mathcal{C}(s_l, s_{l'}) = 2^{c(l,l') + c(l',l)}$.

3. **(Multiplicity-2 vs. Multiplicity-3 Code-Merging Dichotomy)** Assume $m = |H_{\mathrm{deep}}| \ge 2$ and let $l \in H_{\mathrm{deep}}$ have depth $e_l \ge e_{\mathrm{sh}} + 3$ and $\dim A_l > T_* + 2$. Let $\kappa := \lceil \log_2(m-1) \rceil$. Then at least one of the following holds:
   - **(a) Coherent code-merging partner:** There exists $l' \in H_{\mathrm{deep}} \setminus \{l\}$ such that $c(l,l') \le \kappa + 1$, $r_{ll'} = 0$, $\bar{\tau}_l \tau_{l'}$ is constant on $A_l \cap A_{l'}$, and $|\langle s_l | s_{l'} \rangle| = 2^{-(c(l,l') + c(l',l))/2} > 0$.
   - **(b) Dense triple-intersection cascade:** There exist $l' \ne l''$ in $H_{\mathrm{deep}} \setminus \{l\}$ such that $c(l,l') \le \kappa + 1$ and the triple intersection $A_l \cap A_{l'} \cap A_{l''}$ is non-empty of codimension
     $$
     \mathrm{codim}_{A_l}(A_l \cap A_{l'} \cap A_{l''}) \le 2\kappa + 4 = 2\lceil \log_2(m-1)\rceil + 4.
     $$

## Proof / Evidence

**Part 1.** On $A_l \cap A_{l'} = x_0 + W_{ll'}$, the phase ratio $\psi(w) := \bar{\tau}_l(x_0+w)\tau_{l'}(x_0+w)$ is an affine $\mu_4$-quadratic phase with associated bilinear form $\Delta B = (\widetilde{B}_{\tau_l} - \widetilde{B}_{\tau_{l'}})|_{W_{ll'} \times W_{ll'}}$ of rank $r = r_{ll'}$. For $\zeta \in \mu_4$, the indicator of $Q_{ll'}(\zeta)$ on $A_l \cap A_{l'}$ is
$$
\mathbf{1}_{Q_{ll'}(\zeta)}(x) = \frac{1}{4}\sum_{t=0}^3 \bigl(\bar{\zeta}\bar{\tau}_l(x)\tau_{l'}(x)\bigr)^t = \frac{1}{4} + \frac{1}{4}(-1)^{q_{\mathrm{sq}}(x)} + \frac{1}{2}\operatorname{Re}\bigl(\bar{\zeta}\bar{\tau}_l(x)\tau_{l'}(x)\bigr),
$$
where $(-1)^{q_{\mathrm{sq}}(x)} := (\bar{\zeta}\bar{\tau}_l(x)\tau_{l'}(x))^2 = \pm (-1)^{\lambda_l(x)+\lambda_{l'}(x)}$ is an affine linear sign character on $A_l \cap A_{l'}$. Summing over $x \in A_l \cap A_{l'}$:
- By S2240, $\bigl|\frac{1}{|A_l \cap A_{l'}|}\sum_{x \in A_l \cap A_{l'}} \bar{\tau}_l(x)\tau_{l'}(x)\bigr|$ equals $2^{-r/2}$ if it is non-zero, and $0$ otherwise.
- If $r > 0$, then either $\lambda_l + \lambda_{l'}$ is non-constant on $W_{ll'}$ (so $\sum_x (-1)^{q_{\mathrm{sq}}(x)} = 0$, giving $|Q_{ll'}(\zeta)|/|A_l \cap A_{l'}| \le \frac{1}{4} + \frac{1}{2}2^{-r/2} \le \frac{1}{2} + \frac{1}{2}2^{-r/2}$), or $\lambda_l + \lambda_{l'}$ is constant on $W_{ll'}$ (so $\psi$ takes values in a coset of $\{\pm 1\}$, $r$ is the even rank of an alternating form, and the two level sets have densities $\frac{1}{2} \pm \frac{1}{2}2^{-r/2}$).
- If $r = 0$ and $\bar{\tau}_l\tau_{l'}$ is non-constant on $A_l \cap A_{l'}$, then $\sum_x \bar{\tau}_l(x)\tau_{l'}(x) = 0$ while $\sum_x (-1)^{q_{\mathrm{sq}}(x)} \in \{0, \pm |A_l \cap A_{l'}|\}$, so $|Q_{ll'}(\zeta)|/|A_l \cap A_{l'}| \le \frac{1}{4} + \frac{1}{4} = \frac{1}{2} < \frac{3}{4}$.
Since $r \ge 1$ implies $2^{-r/2} \le 2^{-1/2}$ (and when the $\{\pm 1\}$-coset case occurs, $r \ge 2$ is even so $2^{-r/2} \le 1/2$), in all non-constant cases $|Q_{ll'}(\zeta)|/|A_l \cap A_{l'}| \le 3/4$.

**Part 2.** By S2242, since $\max(e_l, e_{l'}) \ge e_{\mathrm{sh}}+3$, the set $C_* := C_{\{l,l'\}}^{\mathrm{deep}} \setminus U_{\le T_*}$ is contained in $Q_{ll'}(\zeta_*)$ for a single $\zeta_* \in \mu_4$. By the triangle inequality on $A_l \cap A_{l'}$,
$$
\left|\sum_{x \in A_l \cap A_{l'}} \bar{\tau}_l(x)\tau_{l'}(x)\right| \ge |C_*| - \bigl(|A_l \cap A_{l'}| - |C_*|\bigr) = 2|C_*| - |A_l \cap A_{l'}|.
$$
Dividing by $2^{(d_l+d_{l'})/2} = |A_l \cap A_{l'}| 2^{(c(l,l') + c(l',l))/2}$ yields the lower bound on $|\langle s_l|s_{l'}\rangle| = \|P_l P_{l'}\|_{\mathrm{op}}$, and the thresholds $\alpha_{ll'} > 1/2$ and $\alpha_{ll'} > 3/4$ follow from Part 1 and S2340.

**Part 3.** By S2241, $A_l \setminus U_{\le T_*} \subseteq \bigcup_{l' \in H_{\mathrm{deep}} \setminus \{l\}} (A_l \cap A_{l'})$. Since $|A_l \cap U_{\le T_*}| \le 2^{T_*} \le \frac{1}{8}|A_l|$ (as $\dim A_l \ge T_* + 3$), at least $\frac{7}{8}|A_l|$ points of $A_l \setminus U_{\le T_*}$ are covered by the $m-1$ subflats $A_l \cap A_{l'}$. By pigeonhole, some $l' \in H_{\mathrm{deep}} \setminus \{l\}$ satisfies $|(A_l \cap A_{l'}) \setminus U_{\le T_*}| \ge \frac{7}{8(m-1)}|A_l| > 2^{-(\kappa+1)}|A_l|$, hence $c(l,l') \le \kappa + 1$.
Now on $A_l \cap A_{l'}$ ($\dim(A_l \cap A_{l'}) = \dim A_l - c(l,l')$), either $|C_{\{l,l'\}}^{\mathrm{deep}} \setminus U_{\le T_*}| > \frac{3}{4}|A_l \cap A_{l'}|$ — which by Part 2 gives case (a) — or else at least $\frac{1}{4}|A_l \cap A_{l'}|$ points of $A_l \cap A_{l'}$ lie outside $C_{\{l,l'\}}^{\mathrm{deep}} \setminus U_{\le T_*}$. Since $|(A_l \cap A_{l'}) \cap U_{\le T_*}| \le 2^{T_*}$, whenever $\dim(A_l \cap A_{l'}) \ge T_* + 3$ this leaves $> \frac{1}{8}|A_l \cap A_{l'}|$ points covered by $\bigcup_{l'' \notin \{l,l'\}} (A_l \cap A_{l'} \cap A_{l''})$ (and if $\dim(A_l \cap A_{l'}) \le T_* + 2$, then $c(l,l') \ge \dim A_l - T_* - 2 \ge 1$ and any non-empty triple intersection has codimension at most $2\kappa+4$). By pigeonhole over the $m-2$ remaining indices $l''$, there exists $l''$ with $\mathrm{codim}_{A_l \cap A_{l'}}(A_l \cap A_{l'} \cap A_{l''}) \le \lceil \log_2(m-2)\rceil + 3 \le \kappa + 3$, giving total codimension $\le (\kappa+1) + (\kappa+3) = 2\kappa + 4$.

## Obstructions / Notes

- This theorem upgrades the classical intersection covering of S2241 and the 2-cell confinement of S2242 into a quantitative quantum overlap dichotomy on $H_{\mathrm{deep}}$.
- In particular, dense 2-cells force $r_{ll'} = 0$ (zero symplectic defect rank and constant phase ratio across the entire intersection flat $A_l \cap A_{l'}$), whereas small quantum overlap across all pairs forces dense triple intersections $A_l \cap A_{l'} \cap A_{l''}$ of logarithmic codimension.

## Evidence

Refuted in round 36: the counterexample is in `attacks/round36-referee/referee-N52.md`, under this card.

## History

- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N52.md`): Wrong. Part 3 drops the route's $\lvert L\rvert$ hypothesis: disjoint deep hyperplanes over point pieces meet every hypothesis and (a), (b) both fail. Strict $r<2\log_2(\cdot)$ fails at $\alpha=1$. Parts 1, 2 otherwise stand. |
- 2026-10-31 Part 3 drops the route's $|L|$ hypothesis, and the strict bound fails at $\alpha_{ll'}=1$ (referee N52); S4262 repairs both; see attacks/round36-referee/Y10-report.md.
