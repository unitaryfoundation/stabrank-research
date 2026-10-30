---
id: S3221
kind: theorem
title: "Direct reduction of S0622 and S0023 to S2149 at mu0 = 2 via component-collapsed deep-pair elimination"
status: refereed
priority: high
created: 2026-10-22
date: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S0004, S0047, S0052, S0065, S0623, S2342, S2343, S2422, S2880, S3220]
assumes: [S4063]
concludes: [S0622, S0023]
related: [S0023, S0045, S0351, S0622, S2149, S4063]
proofs: [attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
referees: [attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
tags: [reduction, dicke, pair-web-exchange, super-quadratic, s2149, s0622]
statement_sha: 5c1124af9d537a06
---

## Statement

If the strengthened $\mu_0 = 2$ case of Conjecture [[S2149]] holds for some fixed integer $k \ge 3$ (in particular $k = 3$ or $k = 5$)—namely, after modifying an optimal stabilizer decomposition of $|D^n_k\rangle$ by at most $O(n^2)$ stabilizer states, the 3-overlap deep shadow satisfies $h_{\operatorname{Ov}_3(H_{\mathrm{deep}}) \setminus U_{\le T_*}}(k) \le (1 - \delta)\binom{n}{k}$ for some constant $\delta \in (0, 1]$ at $T_* = a_N - 1 + \lceil 5k/2 \rceil$—then unconditionally:
$$\chi(D^n_k) \ge \frac{\delta \binom{n}{k}}{D_k(T_*)} - O(n^2) = \Omega_{k, \delta}\!\left(\frac{n^k}{(\log n)^k}\right) \ge n^{2+\epsilon} \qquad (\forall k \ge 3),$$
which establishes Conjecture [[S0622]] (and [[S0045]] when $k = 5$), and hence Conjecture [[S0023]] via [[S0623]].

## Proof

By `S2346` and `S3220`, we have unconditionally $\binom{n}{k} \le |L| \cdot D_k(T_*) + h_{\operatorname{Ov}_3(H_{\mathrm{deep}}) \setminus U_{\le T_*}}(k)$ where $T_* \le k\lceil\log_2 n\rceil + \lceil 5k/2 \rceil - 1 = O_k(\log n)$ and $D_k(T_*) = \Theta_k((\log n)^k)$. Substituting $h_{\operatorname{Ov}_3(H_{\mathrm{deep}}) \setminus U_{\le T_*}}(k) \le (1 - \delta)\binom{n}{k}$ yields $|L| \ge \delta \binom{n}{k} / D_k(T_*) = \Omega_{k, \delta}((n/\log n)^k)$. Subtracting the at most $O(n^2)$ modification states gives $\chi(D^n_k) = \Omega_{k, \delta}((n/\log n)^k) \ge n^{2+\epsilon}$ for all $k \ge 3$, establishing [[S0622]] and (by [[S0623]]) [[S0023]]. $\blacksquare$

## History

- 2026-10-30 attacks/round35-repair/W3-D-report.md: the hypothesis is spelled out and Hilbert, and S2880(3) proves the step. S2149 as sealed does not give that hypothesis, so `assumes` moves to S4063.
- 2026-10-30 round 35 (attacks/round35-repair/W3-D-report.md): hypothesis moved from S2149 to S4063, because the step from S2149 needs a Hilbert bound on the overlap; title and Statement still name S2149.
