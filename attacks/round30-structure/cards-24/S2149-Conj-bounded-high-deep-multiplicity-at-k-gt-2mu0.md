---
id: S2149
aliases: [S2149]
kind: conjecture
title: Bounded high-deep layer multiplicity at k greater than 2 mu0
status: stated
priority: high
date: 2026-04-14
round: attacks/round30-structure
uses: [S0001, S1640, S1926, S2144, S2145]
assumes: []
concludes: []
related: [S0023, S0622, S0745, S1927, S2146, S2150]
proofs: [attacks/round30-structure/24-layer-cell-pruning.md#conj-51]
referees: []
superseded_by:
tags: [dicke, conjecture, high-deep-web, layer-multiplicity, cell-pruning]
lean:
---

## Statement

There exist integers $\mu_0 \ge 1$ and $k > 2\mu_0$ such that for every $n \ge k$ and every optimal stabilizer decomposition $\sum_{l=1}^M c_l \tau_l = \mathbf{1}_{\Lambda_k}$ of the Dicke state $|D^n_k\rangle$ over $R = \mathbb{Z}[\zeta_8]_{(\varpi)}$, after modifying the decomposition by at most $O(n^2)$ stabilizer states, the high-dimensional deep web
$$W_{> T_0} := \left\{l \in W : \dim A_l > T_0 := 3\mu_0 + k + \lceil k \log_2 n \rceil\right\}$$
has point multiplicity $m_{W_{> T_0}}(x) := |\{l \in W_{> T_0} : x \in A_l\}| \le \mu_0$ on at least $\delta \binom{n}{k}$ points $x \in \Lambda_k$ for some constant $\delta > 0$ independent of $n$.

## Description

A strictly weaker and more accessible formulation of the Bounded Dicke-Layer Deep Multiplicity Conjecture `S1926`, enabled by the master layer cell-pruning theorem (`S2144`) and the elimination of the $(2n+5)^\mu$ Dickson-ladder factor (`S2145`). Compared to `S1926`, `S2149` relaxes the hypothesis in two ways:
(1) It lowers the required Hamming weight from $k > 3\mu_0$ to $k > 2\mu_0$ (so $\mu_0 = 1$ requires only $k = 3$ instead of $k = 4$, and $\mu_0 = 2$ requires only $k = 5$ instead of $k = 7$).
(2) It restricts the multiplicity bound $m_{W_{> T_0}}(x) \le \mu_0$ solely to high-dimensional deep pieces of dimension $> 3\mu_0 + k + \lceil k \log_2 n \rceil$, allowing arbitrary overlap among low-dimensional deep pieces ($\dim A_l \le T_0$).

## Evidence

Formulated and analyzed in `attacks/round30-structure/24-layer-cell-pruning.md` (Section 5.3, Conjecture 5.1).

## History

- 2026-04-14 created in round 30 by Agent 3 (Route 24).
