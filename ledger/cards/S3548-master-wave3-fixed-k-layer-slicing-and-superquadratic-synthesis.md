---
id: S3548
kind: theorem
title: "Master Wave 3 fixed-k layer-slicing and six-route super-quadratic synthesis"
status: deprecated
priority: high
created: 2026-10-26
date: 2026-10-26
round: attacks/round32-krypton
uses: [S0623, S2346, S3220, S3221, S3222, S3225, S3540, S3541, S3542, S3543, S3544, S3545, S3546, S3547]
assumes: []
concludes: []
related: [S0023, S0045, S0351, S0622, S2149, S3103, S0001, S0004, S2880, S2886, S3106, S3743, S3744, S3746]
proofs: [attacks/round32-krypton/15-referee-wave3-and-round32-audit.md]
referees: []
tags: [Dicke, super-quadratic, referee-synthesis, six-routes, wave3-closure]
superseded_by: S3225
statement_sha: 19d8c8bfff31075a
---

## Statement

Fix an integer $k \ge 3$ (in particular $k = 5$) and set $T_* = a_N - 1 + \lceil 5k/2 \rceil \le k\lceil \log_2 n \rceil + \lceil 5k/2 \rceil - 1 = O_k(\log n)$. Unconditionally, any stabilizer decomposition of $|D^n_k\rangle$ of rank $M = \chi(D^n_k)$ can be modified by at most $O(M^2) = O(n^2)$ shallow stabilizer states ($e \le 4$) via [[S3540]], [[S3541]], and [[S3546]] so that:
$$\binom{n}{k} \le M_{\mathrm{mod}} \cdot D_k(T_*) + \left|\Lambda_k \cap \big(\operatorname{Ov}_3(H_{\mathrm{deep}}^{\mathrm{pruned}}) \setminus U_{\le T_*}\big)\right|,$$
where $H_{\mathrm{deep}}^{\mathrm{pruned}} \subseteq H_{\ge 5}$ is phantom-cluster-free and unit-modulus-exchanged, every surviving 3-cell in $\Delta_3(H_{\mathrm{deep}}^{\mathrm{pruned}})$ has $e_1 = e_2 > e_3 \ge 5$, $\delta = e_1 - e_3 \in \{1, 2\}$, $A_{l_1} \cap A_{l_2} \cap \Lambda_k \ne \emptyset$, degree-$\le 4$ odd phase atom $H_{123}^{\mathrm{odd}}$, no ambient subflat of dimension $> T_*$, and codimension-$\ge 2$ layer-hull punctures ([[S3540]], [[S3542]]), and every surviving 4-cell in $\Delta_4(H_{\mathrm{deep}}^{\mathrm{pruned}})$ has degree-$\le 6$ defining polynomial and carry cutoff $T_*$ ([[S3541]]).

Consequently, any one of the following six conditions for a fixed $k \ge 3$ (or $k \ge 5$ in (5)–(6)) implies $\chi(D^n_k) = \Omega_k(n^3 / (\log n)^k) \ge n^{2+\epsilon}$, establishing [[S0622]] (and [[S0045]] at $k = 5$) and hence [[S0023]] via [[S0623]]:

1. **(Pruned Shifted-Cutoff Deep-Shadow Sub-Completeness, `S3540`, `S3541`, `S3546`):**
   $|\Lambda_k \cap (\operatorname{Ov}_3(H_{\mathrm{deep}}^{\mathrm{pruned}}) \setminus U_{\le T_*})| \le (1 - \delta)\binom{n}{k}$ for some constant $\delta \in (0, 1]$.
2. **(Bounded Layer-Hull Multiplicity / Parallel-Coset Count, `S3543`):**
   The active layer hulls $W \in \mathcal{W}_{\mathrm{hull}}^{(k)}(\operatorname{Ov}_3(H_{\mathrm{deep}}^{\mathrm{pruned}}) \setminus U_{\le T_*})$ of dimension $d \le d_{\max} = O_k(\log n)$ satisfy $\sum_{d > T_*} |\mathcal{W}_d| \cdot D_k(d) \le (1 - \delta)\binom{n}{k}$.
3. **(Leader-Pair Hub-Star / Relative-Fibre Slicing plus $\operatorname{Ov}_4$ Bound, `S3541`, `S3544`):**
   The leader-pair hub stars have $d^{(k)}(A_{12}) \le d_{12}^{\max} = O_k(\log n)$ on $E_{\mathrm{lead}}$ and $|\Lambda_k \cap (\operatorname{Ov}_4(H_{\mathrm{deep}}^{\mathrm{pruned}}) \setminus U_{\le T_*})| \le (1 - \delta)\binom{n}{k}$ (for $k \ge 5$, $|E_{\mathrm{lead}}| D_k(d_{12}^{\max}) \le M^2 (\log n)^k = o(n^k)$ whenever $M \le n^2$).
4. **($k$-Independent Point-Indicator / Codimension-2 Puncture Ceiling, `S3542`, `S3545`):**
   Every active 4-way layer-hull puncture inside $A_T^{(k)}$ has dimension $d_4^{\mathrm{hull}} \le O_k(\log n)$, forcing $d^{(k)}(A_T) \le d_4^{\mathrm{hull}} + 5 + \lceil \frac{1}{2}\log_2 M \rceil = O_k(\log n)$ on every surviving 3-cell.
5. **(Three-Regime Non-Free Rest Sub-Completeness, `S3547`):**
   At $f_0 = T_* + 1$, the free-coordinate-free rest flats $A_l^{\mathrm{rest}}$ ($\dim A_l > T_*$, $f(A_l) \le T_*$) cover at most $(1 - \delta)\binom{n}{k}$ points of $\Lambda_k$.
6. **(Terminal Subcube Cascade Sub-Completeness at $k \ge 5$, `S3547`):**
   On the terminal subcube $\{0,1\}^{n_r}$ ($n_r = \Omega_k(n / M^{1/(k-2)})$) produced by the depth-$r$ coordinate-pinning cascade (`S3246`), the active high-dimension shadow covers at most $(1 - \delta)\binom{n_r}{k-r}$ points of $\Lambda_{k-r}(n_r)$.

## Proof

Combine `S2346` and `S3220` with `S3540`, `S3541`, and `S3546` for the pruned shifted-cutoff decomposition and (1); `S3543` for (2); `S3541` and `S3544` for (3); `S3542` and `S3545` for (4); and `S3547` for (5) and (6). Finally apply `S0623` to deduce `S0023` from `S0622`. $\blacksquare$

## Evidence

- 2026-10-29 refuted by the coordinator referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Route 15, Agent 15): "$O(M^2)=O(n^2)$" needs $M=O(n)$; condition (1) gives $M\ge n^{k/2}$, not $n^3$; six uncarded hypotheses (a reduction without `assumes`)

Refuted in round 35: the counterexample is in `attacks/round35-repair/succ-13-15-report.md`, under this card.

## History

- 2026-10-29 status set to `refuted` after the round-32 referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`): verdict Wrong. A corrected successor card should cite this one under `superseded_by` when written.
- 2026-10-30 attacks/round35-repair/succ-13-15-report.md: no clause shown false, unjustified and self-defeating: $O(M^2)=O(n^2)$ gives $M=O(n)$ against $M\ge n^{2+\epsilon}$; six conditions map to S3221, S3225, S3743, S3744.
