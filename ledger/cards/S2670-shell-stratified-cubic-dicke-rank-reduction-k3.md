---
id: S2670
aliases: [S2670]
kind: theorem
title: "Shell-stratified cubic Dicke stabilizer rank reduction at k = 3 via top-shell valuation induction"
status: deprecated
priority: high
date: 2026-10-22
created: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S0041, S0047, S0052, S2140, S2343, S2345, S2660, S2661, S2662, S2663, S2664, S2665, S2668, S2669]
assumes: []
concludes: []
related: [S0023, S0351, S0622, S2149, S2346, S2671, S4065]
proofs: [attacks/round31-argon/19-top-shell-valuation-induction.md, attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
referees: [attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
superseded_by: S4065
tags: [dicke-k3, cubic-lower-bound, shell-stratified-slicing, valuation-induction, round31]
statement_sha: 3b113d2df4463043
---

## Statement

For fixed $k = 3$ and dimension cutoff $T_* = a_2 + 7 = O(\log n)$ ($a_2 = \lceil\log_2\binom{n}{3}\rceil + O(1)$ as in [[S0052]]), every stabilizer decomposition $\mathbf{1}_{\Lambda_3} = \sum_{l=1}^M c_l s_l$ on $\mathbb{F}_2^n$ satisfies the unconditional inequality
$$\binom{n}{3} \le |L| \cdot D_3(a_2 + 7) + h_{\mathcal{E}_2}(3), \qquad D_3(a_2 + 7) = 1 + 3(a_2 + 5) = O(\log n),$$
where $\mathcal{E}_2 := \bigcup_{e=3}^{E_{\max}} \mathcal{N}_e^{\mathrm{eff}} \subseteq \big(\operatorname{Ov}_2(H_{\ge 3}) \cap \operatorname{Ov}_3(H_{\ge 1})\big) \setminus U_{\le T_*}$ is the shell-defect locus of [[S2669]]. Consequently, if for some constant $\delta > 0$ every optimal decomposition of $|D^n_3\rangle$ satisfies $h_{\mathcal{E}_2}(3) \le (1-\delta)\binom{n}{3}$, then
$$\chi(D^n_3) \ge |L| \ge \frac{\delta \binom{n}{3}}{1 + 3(a_2 + 5)} = \Omega_\delta\!\left(\frac{n^3}{\log n}\right).$$

## Description

Proved in `attacks/round31-argon/19-top-shell-valuation-induction.md` Section 10.2 (Theorem 10.2). Specializes [[S2669]] to the third Dicke layer $k = 3$ (where $D_3(T_*) = 1 + 3(T_* - 2) = O(\log n)$ by [[S2140]]), reducing the near-cubic bound $\chi(D^n_3) = \Omega(n^3/\log n)$ (which implies [[S0622]] and [[S0023]]) to bounding the degree-3 closure shadow $h_{\mathcal{E}_2}(3)$ of the shell-stratified defect locus $\mathcal{E}_2$.

## Evidence

- `attacks/round31-argon/19-top-shell-valuation-induction.md` §10.2 (Theorem 10.2).

## History

- 2026-10-22 created in round 31 wave 2 by agent 19.
- 2026-10-30 attacks/round35-repair/W3-D-report.md: $D_3(T)=1+3(T-2)$ is no capacity, as in S2956. Real loss: display and rate $n^3/\log n$ unproved, truth unknown. S4065 gives $(n/\log n)^3$.
