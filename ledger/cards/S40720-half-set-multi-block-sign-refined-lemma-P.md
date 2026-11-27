---
id: S40720
aliases: [S40720]
kind: lemma
title: half-set multi-block sign-refined Lemma P - if block X-projection of common sign group has dim at least J + 1 (e.g. pi_u^B - MST >= J + 1), a Hermitian Pauli with two X-ones in some block fixes at least ceil(|N|/2) elements of N
status: refereed
priority: archived
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S36330, S36780, S37381]
assumes: []
concludes: []
related: [S35821, S37880, S40602, S40721, S40722, S40723]
proofs: [attacks/round62-dicke-beyond-32-25/09-tdac-dense-clusters-and-tower-window.md]
referees: [attacks/round62-dicke-beyond-32-25/12-referee-09.md]
superseded_by:
tags: [Pauli-projection, multi-block, sign-free, cluster, spanning-tree, directional]
lean:
statement_sha: eb189f9d00bee60f
---

## Statement

Let $B_1, \dots, B_J$ be pairwise disjoint finite coordinate sets ($J \ge 1$), $B = \bigsqcup_{r=1}^J B_r \subseteq [N_q]$, $N$ a finite nonempty set of stabilizer states on $N_q$ qubits, $u \in N$, and $G \le \mathrm{Stab}(u)$ a subgroup such that $Qw = \pm w$ for all $Q \in G$ and $w \in N$. Let $U = \pi_B(X(G)) \le \mathbb F_2^B$.
(a) If $U$ contains a vector $v$ with $|v_{B_r}| \ge 2$ for some $r \in \{1, \dots, J\}$ — in particular, if $\dim U \ge J + 1$ — then there exists a Hermitian Pauli operator $Q' \in \{Q, -Q\}$ (for some $Q \in G$) whose $X$-part has at least two ones in some block $B_r$ and which satisfies $|\{w \in N : Q' w = w\}| \ge \lceil |N|/2 \rceil$.
(b) Consequently:
(1) if $Y \supseteq N$ is finite with $\pi_u^B - \mathrm{cd}^{\pm}(Y) \ge J + 1$ (where $\mathrm{cd}^{\pm}(Y) = N_q - \dim(\bigcap_{y \in Y} L_y) \le \mathrm{MST}_\delta(Y)$), some Hermitian Pauli operator $Q'$ with $|X(Q')_{B_r}| \ge 2$ for some $r \in \{1, \dots, J\}$ fixes at least $\lceil |N|/2 \rceil$ elements of $N$;
(2) if $R = [N_q] \setminus B$, $L_0 \le \mathbb F_2^{2|R|}$ is a Lagrangian, $M_y = L_y \cap (\mathbb F_2^{2|B|} \times L_0)$, $\widetilde{\pi}_u^B = \dim X_B(M_u)$, $d_B^{L_0}(x, y) = \max(\dim M_x, \dim M_y) - \dim(M_x \cap M_y)$, and $Y \supseteq N$ is finite with $\widetilde{\pi}_u^B - \mathrm{codim}_{M_u}(\bigcap_{y \in Y} M_y) \ge J + 1$ (for instance $\widetilde{\pi}_u^B - \mathrm{MST}_{d_B^{L_0}}(Y) \ge J + 1$), then some Hermitian Pauli operator $Q'$ with $|X(Q')_{B_r}| \ge 2$ for some $r \in \{1, \dots, J\}$ fixes at least $\lceil |N|/2 \rceil$ elements of $N$.

## Description

Purely algebraic sharpening of [[S37880]] ($\frac{25}{57}|N \setminus \{u\}|$ at margin $6$) and [[S40602]] ($\frac{1319}{3367}|N \setminus \{u\}|$ at margin $J + 6$). Those lemmas averaged over $G$ only to keep eigenvalue $+1$ at the centre $u$; because R5 moves ([[S35821]]) work identically for $\lambda = +1$ and $\lambda = -1$, picking any single $Q \in G$ with $|X(Q)_{B_r}| \ge 2$ (guaranteed once $\dim U \ge J + 1$ by pigeonhole over an information set of $U$) partitions $N$ into $\{Qw = w\} \sqcup \{(-Q)w = w\}$, so one of $Q, -Q$ fixes at least $\lceil |N|/2 \rceil$ elements of $N$. Clause (b.2) extends the spanning-tree intersection bound verbatim to directional subspaces $M_y = L_y \cap (\mathbb F_2^{2|B|} \times L_0)$. Non-NORM-BASED.

## Evidence

`attacks/round62-dicke-beyond-32-25/09-tdac-dense-clusters-and-tower-window.md`, Section 1.1 (Lemma 1.1).

## History

- 2026-11-25 created in round 62 (wave 2) by line 09.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
