---
id: S2149
aliases: [S2149]
kind: conjecture
title: "Bounded high-deep layer multiplicity at k greater than 2 mu0"
status: stated
priority: parked
date: 2026-04-14
round: attacks/round30-structure
uses: [S0001, S0004, S0041, S2240, S2243]
assumes: []
concludes: []
related: [S0023, S0622, S0745, S1927, S2146, S2150, S2240, S2241, S2242, S2243, S2244, S2342, S2343, S2346, S2400, S2401, S2403, S2405, S2422, S2424, S2562, S2580, S4063]
proofs: [attacks/round30-structure/24-layer-cell-pruning.md#conj-51]
referees: [attacks/round30-structure/29-referee-24-layer-protrusion.md]
superseded_by: 
tags: [Dicke, conjecture, high-deep-web, layer-multiplicity, cell-pruning]
lean:
statement_sha: 0020937053c1b8f9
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

**Referee Note (`29-referee-24-layer-protrusion.md`):** In the formulation of `S2243`–`S2244`, $E_{\mathrm{low}}$ is taken explicitly as the low-dimension flat union $U_{\le T_*} = \bigcup_{\dim A_l \le T_*} A_l$ with $T_* = a_N + \lceil 7k/2 \rceil$, avoiding any dependence on $H_{\mathrm{sh}}$.

## History

- 2026-04-14 created in round 30 by Agent 3 (Route 24).
- 2026-10-14 checked by round 30 route 29 (attacks/round30-structure/29-referee-24-layer-protrusion.md Section 1.3): clarified E_low = U_{<= T_*} and established deep 1-cell emptiness and 2-cell single-atom confinement in S2240-S2242.
- 2026-10-30 attacks/round35-repair/W3-D-report.md: the implication to S0622 is unproved. Layer multiplicity does not bound the Hilbert function of the overlap. S2150 is stated, S2346 withdrawn, S3221 re-pointed to S4063.
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction. Priority was high.
