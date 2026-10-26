---
id: S2150
aliases: [S2150]
kind: theorem
title: S2149 implies S0622 and super-quadratic Dicke stabilizer rank S0023
status: proved
priority: high
date: 2026-04-14
round: attacks/round30-structure
uses: [S0001, S0047, S0425, S1640, S1920, S2144, S2145]
assumes: [S2149]
concludes: [S0622, S0023]
related: [S1926, S1927, S2146]
proofs: [attacks/round30-structure/24-layer-cell-pruning.md#thm-52]
referees: []
superseded_by:
tags: [dicke, reduction, layer-multiplicity, super-quadratic, cell-pruning]
lean:
---

## Statement

Assume `S2149` holds for some integers $\mu_0 \ge 1$ and $k > 2\mu_0$. Then for every $0 < \epsilon < \frac{k}{2\mu_0} - 1$,
$$\chi(D^n_k) \ge \Omega_{k, \mu_0, \delta}\!\left(\left(\frac{n}{\log n}\right)^{k/\mu_0}\right) - O(n^2) = \omega(n^{2 + \epsilon}).$$
In particular, `S0622` and `S0023` hold.

## Description

Proves that the weakened high-deep layer multiplicity conjecture `S2149` at $k > 2\mu_0$ suffices to resolve the super-quadratic Dicke stabilizer rank goal (`S0622` and `S0023`). Applying the master layer cell-pruning theorem (`S2144`) to the modified decomposition from `S2149` with $T_0 = 3\mu_0 + k + \lceil k \log_2 n \rceil$ gives
$$\delta \binom{n}{k} - |E_{\mathrm{sh}}| \le \left(M_{\mathrm{lo}} + |\mathcal{F}_{\mathrm{lo}}^{\max}(W_{> T_0}, \mu_0, T_0)|\right) D_k(T_0) \le \left(M_{\mathrm{lo}} + \binom{|W_{> T_0}| + \mu_0}{\mu_0}\right) D_k(T_0).$$
Since $M_{\mathrm{lo}} + |W_{> T_0}| = |W| \le M + O(n^2)$, $|E_{\mathrm{sh}}| = O(n^{-k})$, and $D_k(T_0) = O_k((\log n)^k)$, we obtain $(M + O(n^2) + 1)^{\mu_0} \ge \Omega_{k, \mu_0, \delta}((n / \log n)^k)$, hence $M \ge \Omega((n / \log n)^{k/\mu_0}) - O(n^2) = \omega(n^{2 + \epsilon})$ whenever $k > 2\mu_0$.

## Evidence

Proved in `attacks/round30-structure/24-layer-cell-pruning.md` (Section 5.3, Theorem 5.2).

## History

- 2026-04-14 created in round 30 by Agent 3 (Route 24).
