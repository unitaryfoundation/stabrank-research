---
id: S2146
aliases: [S2146]
kind: theorem
title: S1926 implies S0622 at k greater than 2 mu0 and super-cubic rank under S1926
status: deprecated
priority: high
date: 2026-04-14
round: attacks/round30-structure
uses: [S0004, S0623]
assumes: [S1926]
concludes: [S0622, S0023]
related: [S1922, S2149, S2150, S2106, S2144, S2145, S2244, S2263]
proofs: [attacks/round30-structure/24-layer-cell-pruning.md#thm-33]
referees: [attacks/round30-structure/29-referee-24-layer-protrusion.md]
superseded_by: S2106
lean:
statement_sha: eb950740f8484b8b
---

## Statement

Assume `S1926`: there exist integers $\mu_0 \ge 1$ and $k > 3\mu_0$ (or, more weakly, $k > 2\mu_0$) such that every optimal stabilizer decomposition of $|D^n_k\rangle$ can be modified by at most $O(n^2)$ states so that its deep web $W$ has layer multiplicity $m_W(x) \le \mu_0$ on at least $\frac{1}{2}\binom{n}{k}$ points of $\Lambda_k$. Then:
1. Under the weaker threshold $k > 2\mu_0$, choosing $0 < \epsilon < \frac{k}{2\mu_0} - 1$ gives
   $$\chi(D^n_k) \ge \Omega_{k, \mu_0}\!\left(\left(\frac{n}{\log n}\right)^{k/\mu_0}\right) - O(n^2) = \omega(n^{2 + \epsilon}),$$
   which implies `S0622` and `S0023`.
2. Under the original threshold $k \ge 3\mu_0 + 1$ of `S1926`,
   $$\chi(D^n_k) \ge \Omega_{k, \mu_0}\!\left(\left(\frac{n}{\log n}\right)^{3 + 1/\mu_0}\right) = \omega\!\left(n^{3 + 1/(2\mu_0)}\right).$$

## Description

Strengthens the reduction `S1927` (`S1926` $\implies$ `S0622`, `S0023`) by replacing the Dickson-ladder layer bound `S1922` with the ladder-free cell-pruning bound `S2145`. Because `S2145` eliminates the $(2n+5)^{\mu_0} = \Theta(n^{\mu_0})$ Dickson factor from the layer coverage inequality, the lower bound on $M_{\mathrm{deep}} + 1$ increases by a full factor of $n$, from $\Omega((n/\log n)^{k/\mu_0 - 1})$ to $\Omega((n/\log n)^{k/\mu_0})$. Consequently, the layer threshold required to beat $O(n^2)$ drops from $k/\mu_0 - 1 > 2$ ($k > 3\mu_0$) to $k/\mu_0 > 2$ ($k > 2\mu_0$), and at $k = 3\mu_0 + 1$ the implied rank bound jumps from $\omega(n^{2 + 1/(3\mu_0)})$ to $\omega(n^{3 + 1/(2\mu_0)})$.

## Evidence

Proved in `attacks/round30-structure/24-layer-cell-pruning.md` (Section 3.2, Theorem 3.3). Improves `S1927`.

## History

- 2026-04-14 created in round 30 by Agent 3 (Route 24).
- 2026-10-14 audited by round 30 route 29 (attacks/round30-structure/29-referee-24-layer-protrusion.md Section 1.2): inherits the outside-layer induction gap of S2144(3) for mu_0 >= 9; superseded by S2106, S2244, and S2263.
