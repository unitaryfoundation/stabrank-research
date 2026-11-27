---
id: S40926
aliases: [S40926]
kind: conjecture
title: Conj MVPR(alpha) - mod-r vector-valued point-rank above 4/3 for arbitrarily entangled stabilizer decompositions
status: stated
priority: parked
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001]
assumes: []
concludes: []
related: [S39561, S39784, S40484, S40680, S40689, S40920, S40921, S40925, S40927]
proofs: []
referees: []
superseded_by:
tags: [point-rank, support-dimension, entangled-terms, conjecture, open, round62]
lean:
statement_sha: 0efe0ba3593ab2b8
---

## Statement

For a parameter $\alpha>\frac43$ (with $\alpha\in(\frac43,2]$ the subquadratic regime): there exist constants $c>0$ and $C\ge 0$ such that for all integers $w\ge d\ge 2$ and $r\ge 0$, every disjoint finite qubit set $R$, every vector $\Psi\in\mathbb C^{\mathbb F_2^{|R|}}$ with $\chi(\Psi)\ge 2r+1$, and every exact decomposition
$$\delta_{0^w}\otimes\Psi\ =\ \sum_{j=1}^r a_j\,s_j\ +\ \sum_{t\in S_F}c_t\,t$$
by (arbitrarily entangled) stabilizer states $s_1,\dots,s_r$ and $t\in S_F$ on $F\cup R$ ($|F|=w$) satisfying $\dim\pi_F(\mathrm{supp}\,t)\ge d$ for every $t\in S_F$, one has
$$|S_F|\ \ge\ c\,\frac{d^\alpha}{(\log_2(2d))^C}.$$

## Description

Exact remaining bottleneck separating the R5-free Robust Shell-$E_\infty$ engine ([[S40680]], [[S40681]]) from general arbitrarily entangled decompositions of $W_a\otimes\Phi$, $W_m^{\otimes k}$, and all Dicke states $D^n_k$ ([[S40927]]). Note that $|S_F|\ge\chi(\Psi)-r\ge r+1$ unconditionally ([[S40920]](a)), so $|S_F|<r+|S_F|<2|S_F|$ and bounding $|S_F|$ is equivalent up to factor $2$ to bounding $r+|S_F|$.

Restatement check:
1. Purely about $\delta_{0^w}\otimes\Psi$; makes no reference to $W_m$, $W$-towers, or Dicke states, so it is not a disguised restatement of layer-3/tower conjectures.
2. Tightly anchored by proved theorems: unconditionally proved at $\alpha=\frac43$ (up to $2^{-O(\sqrt{\log d})}$, [[S40920]](b)), and unconditionally proved at $\alpha=2$ whenever $r=O(1)$ ([[S40920]](c.2)), whenever $\max_j\dim\pi_F(\mathrm{supp}\,s_j)\le(1-\epsilon)d$ ([[S40920]](c.1)), or for product decompositions ([[S40680]]/[[S40921]]).
3. Calibrated against all known upper bounds and barriers: no known construction achieves even $\mathrm{poly}(d)$ (the best upper bound on $E_\infty(d)$ is $2^{\lceil d/2\rceil}$); consistent with the continuous-norm barrier ([[S40925]](a)), which only rules out $\ell_2$-approximation-only proofs from exact $\chi(\Psi)\ge 2r+1$.
4. Non-circular / graduated strength: for $\alpha\in(\frac43,2]$ it beats $n^{4/3}$ (and beats $n^{32/25}$ at layer 3 for $\alpha>\frac{32}{21}$, reaching $n^{34/25-o(1)}$ and $n^{2-(4/5)^{k-1}-o(1)}$ at $\alpha=2$) without implying [[S0622]] or [[S0023]]; for $\alpha>2$ it implies [[S39784]] (at $r=0$) and settles [[S0622]] and [[S0023]] ([[S40927]]).

## Evidence

- `attacks/round62-dicke-beyond-32-25/14-entangled-shell-E-infinity.md`, Section 2.

## Attempts

- 2026-11-25 `attacks/round62-dicke-beyond-32-25/21-attacking-MVPR-exact-and-approx.md` **partial**: Split Extent-Error code-merging ([[S41200]]) settles MVPR(2) unconditionally whenever L_Psi = log2(1/F_S(Psi)) >= d for ALL r >= 0 ([[S41201]]) and settles approximate-rank MVPR_delta(2) unconditionally up to r < floor((d - 2 log2(1/delta)) / (8 log2(2K))) with zero dimension gap ([[S41202]]), while [[S41322]] proves exponential M=2 (4s^3 + s > 2^w) and recursive-merging bounds for the low-Schmidt Fourier-sparse reduction; the open regime narrows sharply to d/log d <= r << d^2 with L_Psi << d and >= Omega(B/log K) low-dim middle terms below every B <= d, where X_F-trivial Subcase 2b hits the Z-projection annihilation wall ([[S41321]]).
- 2026-11-25 `attacks/round62-dicke-beyond-32-25/27-code-capture-MVPR-and-FSQP.md` **partial**: [[S41442]] pushes exact quadratic MVPR(2) to r = Theta(d J log(Jm/(d+5J))/log K) for W_m^(x)J and D^n_k via code-capture splitting ([[S41441]]), and [[S41445]](b) proves a 100% non-NORM-BASED linear-up-to-log low-Schmidt bound |S_F| >= w / floor(log2((2|S_F|-1)(R_mid+1))); fixed-J=1 r >> d/log d and alpha > 2 remain open.

## History

- 2026-11-25 created in round 62 by line 14 (wave 3).
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction. Priority was high.
