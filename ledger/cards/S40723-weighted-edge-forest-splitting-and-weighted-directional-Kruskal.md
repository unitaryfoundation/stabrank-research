---
id: S40723
aliases: [S40723]
kind: theorem
title: weighted-edge forest splitting and Weighted Directional Kruskal cluster theorem - certifies a single block-B Pauli fixing at least (P0 / (8 H (1 + h_q))) (|T0| / D_B) terms of T0 (NORM-BASED)
status: refereed
priority: archived
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S36660, S40720, S40721, S40722]
assumes: []
concludes: []
related: [S40403, S40604, S40727]
proofs: [attacks/round62-dicke-beyond-32-25/09-tdac-dense-clusters-and-tower-window.md]
referees: [attacks/round62-dicke-beyond-32-25/12-referee-09.md]
superseded_by:
tags: [graph-theory, Kruskal, directional, cluster, Pauli-projection, multi-block, NORM-BASED]
lean:
statement_sha: 2261bd3284e1845b
---

## Statement

(a) *(Weighted-edge tree covering, pure graph theory)* Let $\mathcal T = (V, E)$ be a finite tree with edge weights $w : E \to [0, M]$ ($M > 0$) and total edge weight $W(\mathcal T) = \sum_{e \in E} w(e)$. Then $V$ can be covered by $r \le 1 + \lfloor W(\mathcal T)/M \rfloor$ nonempty subsets $V_1, \dots, V_r \subseteq V$ such that each $V_i$ induces a connected subtree of $\mathcal T$ of total edge weight at most $2 M$.
(b) *(Weighted Directional Kruskal Cluster Theorem, NORM-BASED)* In the setting of [[S40722]] ($B = \bigsqcup_{r=1}^J B_r$, $t_K$-good $L_0$, $d_B = d_B^{L_0}$, $H = H_K^{\mathrm{sym}}$, $D_B = |\bar T_B|$), let $T_0 \subseteq T$ be any nonempty subset, and let $P_0 \ge 4 H$ be an integer such that every $w \in T_0$ satisfies
$$\widetilde{\pi}_w^B \ \ge \ P_0 + J + \lfloor \log_2 K \rfloor + t_K + 1.$$
Put $q = \lfloor P_0 / (4 H) \rfloor \ge 1$. Then there exists a nonempty subset $\bar S \subseteq \{M_w : w \in T_0\}$ with $\mathrm{MST}_{d_B}(\bar S) \le P_0$ and
$$\big|\{w \in T_0 : M_w \in \bar S\}\big| \ > \ \frac{P_0}{4 H (1 + h_q)} \cdot \frac{|T_0|}{D_B}.$$
Consequently, some Hermitian Pauli operator whose $X$-part has at least two ones in some block $B_r$ fixes at least $\frac{P_0}{8 H (1 + h_q)} \cdot \frac{|T_0|}{D_B}$ elements of $T_0$.

## Description

Converts global directional multiplicity $|T_0|/D_B$ into a single certified cheap cluster without losing the cluster-size factor $P_0 / (H \ln P_0)$ to adversarial surrounding singleton classes.

Proof of (a): induct on $|V|$ by picking a deepest vertex $v$ with $W(\mathcal T_v) > 2 M$ and detaching either a child subtree of weight $\in [M, 2 M]$, $\{v\}$ plus a branch of weight $\in [M, 2 M)$, or $\{v\}$ plus a minimal prefix of light branches summing into $[M, 2 M)$; each step reduces total weight by $\ge M$ while covering all deleted vertices. Proof of (b): on $X_0 = \{M_w : w \in T_0\}$, representatives of distinct $\mathcal G_s(X_0)$-components ($0 \le s \le 2 q H$) have disjoint balls of radius $\lfloor s/2 \rfloor$ in $\bar T_B$, each of size $\ge \lfloor s/(2 H) \rfloor + 1$ by [[S40722]](a.2), giving $\kappa(s) \le D_B / (\lfloor s/(2H) \rfloor + 1)$. Kruskal's identity bounds the minimum spanning forest $\mathcal F$ of $\mathcal G_{2qH}(X_0)$ by $W(\mathcal F) \le 2 D_B H h_q$ with max edge weight $\le P_0/2$; applying (a) with $M = P_0/2$ covers $X_0$ by $< 4 D_B H (1 + h_q)/P_0$ subtrees of weight $\le P_0$, and pigeonhole + [[S40720]](b.2) certify the Pauli. Part (a) is non-NORM-BASED; part (b) is NORM-BASED via [[S40722]].

## Evidence

`attacks/round62-dicke-beyond-32-25/09-tdac-dense-clusters-and-tower-window.md`, Section 1.4 (Theorem 1.4).

## History

- 2026-11-25 created in round 62 (wave 2) by line 09.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
