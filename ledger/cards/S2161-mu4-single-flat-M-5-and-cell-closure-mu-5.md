---
id: S2161
aliases: [S2161]
kind: theorem
title: "Exact resolution of mu_4 single-flat M = 5: a_max <= 4 and cell-closure S1908 at mu = 5"
status: refuted
priority: high
date: 2026-04-14
round: attacks/round30-structure
uses: [S0100, S0420, S0710, S0741, S2100, S2101, S2160]
assumes: []
concludes: []
related: [S0131, S1908, S2107, S2108, S2220, S2221, S0500, S4241]
proofs: [attacks/round30-structure/25-single-flat-thin-cells.md]
referees: [attacks/round30-structure/28-referee25-general-mu-cells.md]
superseded_by: S4241
tags: [single-flat, mu-4, M-5, S0131, S1908, cell-closure, log-depth]
lean:
statement_sha: bdac9d21792c194d
---

## Statement

For every $5$-dimensional single-flat stabilizer family $B = \{g_l = \tau_l \mathbf{1}_A\}_{l=1}^5$ on an affine flat $A \cong \mathbb{F}_2^d$ in any number of qubits $n$, with span $V = \mathrm{span}_K(B)$:
$$a_{\max}(V) \le 4 < 2\log_2 5, \qquad \text{and} \qquad e_B(V) = \epsilon(P) \le 6 = 2\lceil\log_2 5\rceil.$$
Consequently, for every finite family $B = \{\tau_l \mathbf{1}_{A_l}\}_{l=1}^M$ of unit-entry stabilizer states of overlap multiplicity $\mu_B \le 5$ and its cell closure $B^{\mathrm{cell}} = \{\tau_l \mathbf{1}_{A_T} : \emptyset \ne T \subseteq [M],\ l \in T,\ A_T \ne \emptyset\}$,
$$\varpi^{2\lceil\log_2 \mu_B\rceil} L_V \subseteq L_{B^{\mathrm{cell}}} \subseteq L_S(V^{\mathrm{cell}}), \qquad \text{so} \qquad r(V, V^{\mathrm{cell}}) \le e(V, B^{\mathrm{cell}}) \le 6 \quad \text{at } \mu_B = 5.$$

## Description

Settles `S0131` unconditionally for all $5$-dimensional single-flat $\mu_4$ stabilizer spans ($a_{\max}(V) \le 4$) and proves the cell-closure log-depth conjecture `S1908` at multiplicity $\mu = 5$ for general $\mu_4$ phases (even in the strong basis-level form $\varpi^6 L_V \subseteq L_{B^{\mathrm{cell}}}$).

The proof uses dual residue enumeration over $(z_2, z_3, z_4) \in (R/\varpi^e R)^3$ ($z_1 = 1$, $z_5 = -(1+z_2+z_3+z_4)$) combined with `S2160`:
- At $e = 7$: among all $128^3 = 2{,}097{,}152$ triples, there are $0$ pairs $(z, W)$ where $W \le \mathbb{F}_2^4$ is a linear subspace, $(P_z|_W) \bmod 2 = W$, and $\mathrm{rank}(N_{P_z|_W}) = 5$, proving $e_B(V) = \epsilon(P) \le 6$.
- At $e = 6$: all $124$ $S_4$-orbits of maximal $Q = P_z|_W$ have $\epsilon_{\mathrm{univ}}(Q) \in \{0, 2\} \le 2$ (and factor through $\bar{d} \le 3$ qubits via `S2160`).
- At $e = 5$: $357$ of the $387$ $S_4$-orbits of $Q = P_z|_W$ satisfy $\epsilon_{\mathrm{univ}}(Q) \le 4$, and all $30$ remaining orbits have $\dim W = 3$ and fibre sizes $(1,1,1,1,3,3,3,3)$ with no common nonzero difference vector $2\delta$ across their four size-$3$ fibres, forcing every realisable subset $P \subseteq Q$ to have $|P_a| = 1$ for all $a \in W$ and factor through $W \cong \mathbb{F}_2^3$ ($3$ qubits, where $a_{\max}(V) \le 3$ by `S0500`).

## Evidence

- Proved in `attacks/round30-structure/25-single-flat-thin-cells.md` (Lemma 1.3, Theorem 1.4, Theorem 1.7) and `attacks/round30-structure/22-cell-closure.md` (Theorem 1.2, Theorem 1.5, Corollary 1.6).
- Scripts: `scripts/r30_25_mu4_M5.py`, `scripts/r30_25_univ_M5.py`, `scripts/r30_25_inspect_e5_and_M7.py`.

Refuted in round 36: the counterexample is in `attacks/round36-referee/referee-N48.md`, under this card.

## History

- 2026-04-14 created in round 30 by agent 4 (route 25).
- 2026-10-15 refereed Correct by round 30 route 28 (attacks/round30-structure/28-referee25-general-mu-cells.md Section 1): proof and computational verification audited; extended to arbitrary subflat punctures in S2220 and real M=8 / mu <= 8 in S2221. Status set to refereed.
- 2026-10-30 round 36 flag, not chased: referees N38 and N43 report the sealed Consequence at $\mu_B=4$ contradicts S2100's Description and route 22 Corollary 1.5(c), which give $e=5$ on the realisable $\mu_4$ sets of S0425.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N48.md`): Wrong. Consequence fails at $\mu_B=4$: explicit 2-qubit single-flat family has $\varpi^4L_V\not\subseteq L_{B^{\rm cell}}=L_B$. First display and $\mu_B\ne4$ stand, given the scripts. |
- 2026-10-31 Consequence refuted at $\mu_B=4$ by attacks/round36-referee/referee-N48.md on a 2-qubit single-flat family; first display stands in S4241; attacks/round36-referee/Y8-report.md.
