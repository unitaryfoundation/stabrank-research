---
id: S35822
aliases: [S35822]
kind: theorem
title: no lonely high-dimensional terms (NORM-BASED) - a term sharing no signed Pauli of X-weight at least 3 with any other term has faces of dimension O(sqrt(K log K)) where the target vanishes; so D^n_2 and W_a (x) W_b decompositions have R5 partners for every term of dimension above 3 + 96 sqrt(K log2(128K))
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round54-second-layer
uses: [S0001, S0004, S2303, S34250, S35820, S35821]
assumes: []
concludes: []
related: [S35660, S35661, S35611, S34253, S34552, S35823, S35824]
proofs: [attacks/round54-second-layer/02-exact-cancellation.md]
referees: [attacks/round54-second-layer/06-referee-02.md, attacks/round54-second-layer/07-referee-02b.md]
superseded_by:
tags: [uncertainty, NORM-BASED, Fourier, cancellation, second-layer, structure]
lean:
statement_sha: 8daea4771df9f7e7
---

## Statement

Let $\mathcal B(s)=2^{12\sqrt{s\log_2(2s)}}$. Let $\phi=\sum_{u\in T}c_uu$ with $T$ a set of $K$ pairwise non-proportional stabilizer states and all $c_u\ne0$, let $t\in T$ and let $W\subseteq A_t$ be a nonempty subflat of codimension $c$ in $A_t$ with $\phi|_W\equiv0$. If no $u\in T\setminus\{t\}$ satisfies $Qt=t$, $Qu=u$ for a Hermitian Pauli $Q$ whose $X$-part has weight $\ge3$, then $\dim W\le12\sqrt{s\log_2(2s)}$ with $s=2^{c+3}(K-1)$. Consequently every term $t$ with $d_t=\dim A_t\ge3$ and no such partner satisfies $d_t\le3+12\sqrt{64K\log_2(128K)}$ in a decomposition of $\delta_{n,2}$, and $d_t\le2+12\sqrt{32K\log_2(64K)}$ in a decomposition of $W_a\otimes W_b$.

## Description

NORM-BASED (through [[S2303]](2)). Divide the vanishing identity on $W$ by $t$: $c_t+\sum_{u\ne t}c_u(u/t)\mathbf 1_{A_u\cap W}=0$. Without R5 partners, $\dim\mathrm{Inv}(u/t)\le2$ on $A_t\cap A_u$ ([[S34250]](a) and the weight lemma of [[S35821]]), so on $A_u\cap W$ (codimension $\le c$ there) the invariances have dimension $\le2+c$ and the radical $\le3+c$ ([[S35820]](a),(b)). Walsh-transform on $W$: the constant becomes $c_t2^{\dim W}\delta_0$, each piece a stabilizer function of support codimension $\le3+c$ ([[S35820]](c)), i.e. at most $2^{3+c}$ full-support $\mathbb Z_4$-phases; [[S2303]](2) applied to $\delta_0$ bounds $\dim W$. Faces: three coordinates of an information set fixed to $1$ ($c=3$, weight $\ge3$, $\delta_{n,2}=0$), resp. two coordinates in one block ($c=2$).

This is the missing R5-free case of round 21's reduction of slope $\frac23$, and the "values on traces" step that round 53 line 12 asked for: in the computational frame the partial terms of a face are sparse traces (one dimension each, [[S35660]](ii)); after dividing by $t$ and transforming, the non-aligned ones are dense and only aligned partners (which share Paulis) survive as obstacles. Kerdock families of CZ-linked Bell pairs are pairwise R5-free, so they need $\Omega(n^2/\log n)$ terms.

## Evidence

`attacks/round54-second-layer/02-exact-cancellation.md`, Section 1.4 (Theorem 4, Corollary 4.1), tests in Section 1.7.

## History

- 2026-11-22 created in round 54 by line 02.
- 2026-11-23 adopted into the ledger from round 54 (`attacks/round54-second-layer/`); refereed by attacks/round54-second-layer/06-referee-02.md, attacks/round54-second-layer/07-referee-02b.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
