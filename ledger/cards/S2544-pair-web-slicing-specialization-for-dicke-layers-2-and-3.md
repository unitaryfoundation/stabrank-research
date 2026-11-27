---
id: S2544
kind: theorem
title: "Pair-Web Slicing Specialization for Dicke Layers k = 2 and k = 3"
status: deprecated
priority: normal
date: 2026-10-22
round: attacks/round31-argon
uses: [S2243, S4102]
assumes: []
concludes: []
related: [S0338, S0351, S1125, S3832, S4421]
proofs: [attacks/round31-argon/13-dicke-k2-k3-outside-protrusion.md, attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
referees: [attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
tags: [Dicke, second-layer, third-layer, pair-web-slicing, superlinear-lower-bound]
superseded_by: S4421
statement_sha: bbd743c662831498
---

## Statement
Let $D^n_k = \sum_{l=1}^M \tau_l \mathbf{1}_{A_l}$ be an exact stabilizer decomposition for $k \in \{2,3\}$, let $a_N = \lfloor \log_2 n + \frac{1}{2}\log_2\log_2 n + C \rfloor$, and set $T_* = a_N + 11$ for $k=3$ ($T_* = a_N + 8$ for $k=2$). Define the deep layer-dense high pieces $H_{\mathrm{deep}} := \{l \in [M] : d_l^{(k)} > T_*,\; \delta_l(T_*-k) \ge 3\}$ and the uncancelled deep 3-overlap locus $E_{\mathrm{ov}}^{(k)} := \operatorname{Ov}_3(H_{\mathrm{deep}}) \setminus U_{\le T_*}$.
1. **(Third Dicke Layer $k=3$, Target `S0351`: $\tilde{\Omega}(n^{3/2})$ Pair-Web Threshold)**:
   $$\binom{n}{3} \le \left(M + \binom{|H_{\mathrm{deep}}|}{2}\right) D_3(T_*) + h_{E_{\mathrm{ov}}^{(3)}}(3) + D_2(n),$$
   where $D_3(T_*) = \binom{T_*+3}{3} = \Theta(\log^3 n)$ and $D_2(n) = \Theta(n^2) = o(\binom{n}{3})$. Consequently, if $h_{E_{\mathrm{ov}}^{(3)}}(3) \le (1-\eta)\binom{n}{3}$ for a constant $\eta > 0$, then unconditionally
   $$M \ge \Omega\left(\frac{\sqrt{\eta}\, n^{3/2}}{\log^{3/2} n}\right),$$
   and if in addition $|H_{\mathrm{deep}}| \le c\, n^{3/2-\epsilon}$, then $M = \Omega(\eta\, n^3 / \log^3 n)$.
2. **(Second Dicke Layer $k=2$, Target `S0338` / `S1125`)**:
   $$\binom{n}{2} \le \left(M + \binom{|H_{\mathrm{deep}}|}{2}\right) D_2(T_*) + h_{E_{\mathrm{ov}}^{(2)}}(2) + n + 1,$$
   where $D_2(T_*) = \Theta(\log^2 n)$. If $h_{E_{\mathrm{ov}}^{(2)}}(2) \le (1-\eta)\binom{n}{2}$ and $|H_{\mathrm{deep}}| \le \frac{\sqrt{\eta}\, n}{T_*+2}$, then $M = \Omega(\eta\, n^2 / \log^2 n)$.

## Description
By `S2543`, any piece with $d_l^{(k)} \le T_*$ is covered on $\Lambda_k$ by $A_l^{(k)}$ of capacity $\le D_k(T_*)$, and any shallow high piece with $d_l^{(k)} > T_*$ and $\delta_l(T_*-k) \le 2$ has capacity $\le D_k(T_*-2+2) = D_k(T_*)$. For the remaining deep pieces $l \in H_{\mathrm{deep}}$, `S2243` and `S2244` show that every point of $(A_l \cap \Lambda_k) \setminus (U_{\le T_*} \cup E_{\mathrm{ov}}^{(k)})$ lies in a 2-cell slice $(A_l \cap A_{l'}) \cap \Lambda_k$ for some $l' \in H_{\mathrm{deep}}\setminus\{l\}$ with $\dim(A_l \cap A_{l'}) \le T_*$ (or in the zero-containing defect bounded by $D_{k-1}(n)$). Summing capacities gives the two displayed inequalities. At $k=3$, $\binom{|H_{\mathrm{deep}}|}{2} \le M^2/2$ and $\binom{n}{3} - D_2(n) = (\frac{1}{6}-o(1))n^3$, so $(M + M^2/2)D_3(T_*) \ge (\eta-o(1))\binom{n}{3}$ forces $M = \Omega(\sqrt{\eta} n^{3/2}/\log^{3/2} n)$. At $k=2$, $|H_{\mathrm{deep}}| \le \sqrt{\eta}n/(T_*+2)$ implies $\binom{|H_{\mathrm{deep}}|}{2}D_2(T_*) \le (\frac{\eta}{4}+o(1))\binom{n}{2}$, leaving $M \cdot D_2(T_*) \ge (\frac{3\eta}{4}-o(1))\binom{n}{2}$. $\square$

## History

- 2026-10-30 attacks/round35-repair/W3-D-report.md: missing step: $a_N\approx\log_2n$ is below the S0052 threshold $\log_2\binom nk$, and deep is by $\delta_l$, not valuation. S3832 is the proved form at layer-size threshold.
- 2026-10-30 Stays stated. Second missing step: capacity $D_k(T_*)$ of shallow high pieces needs refuted S2543(1). See attacks/round36-referee/Z3-report.md.
- 2026-10-31 $\delta_l(\cdot)$ undefined and hull capacity unproved; S4421 holds the bounds for valuation-deep pieces at thresholds $a+\lceil7k/2\rceil$, $a\ge\min(k,a_N)$; see attacks/round38-prove/P11-report.md.
- 2026-10-31 Referee `attacks/round38-prove/referee-Q20.md` confirmed the rejection of the sealed text.
