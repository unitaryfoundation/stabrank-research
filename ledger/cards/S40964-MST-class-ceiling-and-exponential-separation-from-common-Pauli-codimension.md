---
id: S40964
aliases: [S40964]
kind: proposition
title: exact MST-class ceiling at n0^2/4 even at Lambda(K) = 1 and exponential separation from common-Pauli codimension (closes S40524 Scope Note (i), non-NORM-BASED)
status: refereed
priority: archived
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S36780, S40720, S40721]
assumes: []
concludes: []
related: [S37880, S38018, S38297, S38980, S40524, S40723, S40727, S40840, S40962]
proofs: [attacks/round62-dicke-beyond-32-25/15-attacking-BJ4-SC-and-directional-diversity.md]
referees: [attacks/round62-dicke-beyond-32-25/17-referee-15.md]
superseded_by:
tags: [barrier, ceiling, spanning-tree, Lagrangian-distance, Pauli-projection, graph-state, W-tower, non-NORM-BASED, round62]
lean:
statement_sha: 71b8c5cfeb7bd157
---

## Statement

Both parts are completely **non-NORM-BASED** (pure algebra and combinatorics).
- (a) *(Exact MST-class ceiling, independent of $\Lambda(K)$.)* Let $T$ be a finite set of stabilizer states on disjoint qubit sets $B, R$ ($|B| = n_0 \ge 1$), $L_0 \le \mathbb F_2^{2|R|}$ a Lagrangian, and $m_{\max}^{L_0}(T) := \max_M |\{w \in T : M_w^{L_0} = M\}|$ the maximum $M$-equivalence-class multiplicity (taking $L_0 = \{0\}$ and $M_w^{L_0} = L_w$ when $|R| = 0$). For every integer $P \ge 0$ and every nonempty subset $S \subseteq T$ with $\mathrm{MST}_{d_B^{L_0}}(S) \le P$, $S$ meets at most $P + 1$ distinct $M_w^{L_0}$-classes, and hence $|S| \le (P + 1)\, m_{\max}^{L_0}(T)$. Consequently, for any R5 descent on active block sizes $n_0 > n_1 > \dots > n_s \ge 0$ with $n_{i+1} \le n_i - 2$ in which each step $i$ ($0 \le i < s$) removes a cluster $S_i \subseteq T_i$ certified by $\mathrm{MST}_{d_{B_i}^{L_{0, i}}}(S_i) \le n_i - 1$ (including all Prim, Kruskal, and arbitrary non-Prim MST cluster finders, even if $\Lambda(K) = 1$),
  $$\sum_{i=0}^{s-1} |S_i| \ \le \ \left\lfloor \frac{(n_0 + 1)^2}{4} \right\rfloor \cdot \max_{0 \le i < s} m_{\max}^{L_{0, i}}(T_i).$$
  In particular, whenever $m_{\max}^{L_{0, i}}(T_i) = O(1)$, no MST-certified R5 descent can exceed $O(n_0^2)$ — falling strictly below the Height Lemma ([[S38018]]) threshold $m^{2 + \epsilon}$ at $n_0 = \ell m = m^{1 + \theta}$ ($\theta < \epsilon / 2$).
- (b) *(Exponential separation between $\mathrm{MST}_\delta$ and common-Pauli codimension.)* For every integer $N \ge 10$ and every integer $2 \le K \le 2^{\lfloor (N - 2)^2 / 4 \rfloor}$, there exists a set $T$ of $K$ full-support stabilizer states on $N$ qubits (each with $\dim V_w = N$) such that:
  1. $\delta(w, w') > \frac{N - 2}{8}$ for all distinct $w \ne w' \in T$, so all $K$ Lagrangians are pairwise distinct ($D(T) = K$, $m_{\max}(T) = 1$) and every subset $S \subseteq T$ with $\mathrm{MST}_\delta(S) \le N$ satisfies $|S| \le 10$;
  2. yet the single Hermitian Pauli $Q = X_1 X_2$ (of $X$-weight $2$) fixes all $K$ elements of $T$, and $\mathrm{codim}_{L_u}(\bigcap_{w \in T} L_w) \le N - 2$ for every $u \in T$.

## Description

Resolves Scope Note (i) of [[S40524]] and pinpoints the exact structural boundary between metric/MST clustering and common-Pauli certification against the $n^2$ wall. Part (a) observes that because $d_B^{L_0}$ is a positive integer on distinct $M_w^{L_0}$-classes ([[S40721]](a.2)), any spanning tree on $r$ distinct classes has $r - 1$ edges of weight $\ge 1$, capping $r \le P + 1$ and summing $\sum_{i \ge 0} \max(n_0 - 2i, 0) = \lfloor (n_0 + 1)^2 / 4 \rfloor$. Thus even in a distance-$1$ complete graph (or with $\Lambda(K) = 1$ and arbitrary non-Prim MST finders), breaking the $n_0^2$ wall via MST-certified R5 moves is impossible without polynomial $M$-class multiplicity ($m_{\max} \gg m^{\epsilon - 2\theta}$). Part (b) proves by contrast that common-Pauli codimension (the true hypothesis $\mathrm{codim}_{M_u}(\bigcap_{w \in N} M_w) \le \widetilde{\pi}_u^B - J - 1$ of [[S40720]](b.2)) has no such $O(n_0)$ cap: a greedy Gilbert–Varshamov rank-distance packing in $\mathrm{Sym}_{N - 2}(\mathbb F_2)$ (volume $|B_r| \le 2^{2(N-2)r}$ at $r = \lfloor (N-2)/8 \rfloor$) produces $K \ge 2^{\lfloor (N-2)^2/4 \rfloor}$ graph states $|\psi_{A_j}\rangle$ with pairwise distance $\delta = \mathrm{rank}(A_i - A_j) \ge r + 1 > (N-2)/8$, and tensoring with $|+\rangle^{\otimes 2}$ makes $Q = X_1 X_2$ fix all $K$ states while capping every $\mathrm{MST}_\delta \le N$ subset at $|S| \le 10$.

## Evidence

- `attacks/round62-dicke-beyond-32-25/15-attacking-BJ4-SC-and-directional-diversity.md`, Section 1.5 (Proposition 1.5).

## History

- 2026-11-25 created in round 62 (wave 3) by line 15.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
