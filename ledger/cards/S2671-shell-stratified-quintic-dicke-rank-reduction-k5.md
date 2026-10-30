---
id: S2671
aliases: [S2671]
kind: theorem
title: "Shell-stratified quintic Dicke stabilizer rank reduction at k = 5 via top-shell valuation induction"
status: deprecated
priority: high
date: 2026-10-22
created: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S0041, S0047, S0052, S2140, S2343, S2345, S2660, S2661, S2662, S2663, S2664, S2665, S2668, S2669]
assumes: []
concludes: []
related: [S0023, S0045, S0622, S2149, S2346, S2670, S4065]
proofs: [attacks/round31-argon/19-top-shell-valuation-induction.md, attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
referees: [attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
superseded_by: S4065
tags: [dicke-k5, quintic-lower-bound, shell-stratified-slicing, valuation-induction, round31]
statement_sha: 0b520ea97621af4e
---

## Statement

For fixed $k = 5$ and dimension cutoff $T_* = a_2 + 12 = O(\log n)$ ($a_2 = \lceil\log_2\binom{n}{5}\rceil + O(1)$ as in [[S0052]]), every stabilizer decomposition $\mathbf{1}_{\Lambda_5} = \sum_{l=1}^M c_l s_l$ on $\mathbb{F}_2^n$ satisfies the unconditional inequality
$$\binom{n}{5} \le |L| \cdot D_5(a_2 + 12) + h_{\mathcal{E}_2}(5), \qquad D_5(a_2 + 12) = 1 + 10(a_2 + 8) + 5\binom{a_2 + 9}{2} = O(\log^2 n),$$
where $\mathcal{E}_2 := \bigcup_{e=3}^{E_{\max}} \mathcal{N}_e^{\mathrm{eff}} \subseteq \big(\operatorname{Ov}_2(H_{\ge 3}) \cap \operatorname{Ov}_3(H_{\ge 1})\big) \setminus U_{\le T_*}$ is the shell-defect locus of [[S2669]]. Consequently, if for some constant $\delta > 0$ every optimal decomposition of $|D^n_5\rangle$ satisfies $h_{\mathcal{E}_2}(5) \le (1-\delta)\binom{n}{5}$, then
$$\chi(D^n_5) \ge |L| \ge \frac{\delta \binom{n}{5}}{D_5(a_2 + 12)} = \Omega_\delta\!\left(\frac{n^5}{\log^2 n}\right).$$

## Description

Proved in `attacks/round31-argon/19-top-shell-valuation-induction.md` Section 10.2 (Theorem 10.3). Specializes [[S2669]] to the fifth Dicke layer $k = 5$ (where $D_5(T_*) = 1 + 10(T_* - 4) + 5\binom{T_* - 3}{2} = O(\log^2 n)$ by [[S2140]]), reducing the near-quintic bound $\chi(D^n_5) = \Omega(n^5/\log^2 n)$ (which settles [[S0045]], [[S0622]], and [[S0023]]) to bounding the degree-5 closure shadow $h_{\mathcal{E}_2}(5)$ of the shell-stratified defect locus $\mathcal{E}_2$.

## Evidence

- `attacks/round31-argon/19-top-shell-valuation-induction.md` §10.2 (Theorem 10.3).

## History

- 2026-10-22 created in round 31 wave 2 by agent 19.
- 2026-10-30 attacks/round35-repair/W3-D-report.md: sealed $D_5$ of degree 2 in $T$ is no capacity. Real loss: display and rate $n^5/\log^2n$ unproved, truth unknown. S4065 gives $(n/\log n)^5$.
