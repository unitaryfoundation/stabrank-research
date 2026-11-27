---
id: S4508
aliases: [S4508]
kind: theorem
title: min over B of fs(F_{B,2}) equals chi(D^n_2) for n <= 6, with values 1, 2, 2, 2, 3 and witness the 5-cycle at n = 5
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round39-fullsupport
uses: [S0001, S0004, S0315, S3507, S4201, S4260]
assumes: []
concludes: []
related: [S1160, S0328, S4507, S3503]
proofs: [attacks/round39-fullsupport/L06-note.md]
referees: [attacks/round39-fullsupport/referee-T12.md]
superseded_by:
tags: [Dicke, walsh-hadamard, full-support, exact-values, second-layer, round39]
lean:
statement_sha: 2ab0b903f1548f7c
---

## Statement

For $2\le n\le6$, $\min_{B\in\mathrm{Sym}_n(\mathbb F_2)}\chi_{\mathrm{fs}}(F_{B,2})=\chi(D^n_2)$, with values $1,2,2,2,3$ for $n=2,3,4,5,6$. The minimum is attained at $B=\mathrm{diag}(0,0,1)$ for $n=3$, at
$$B_4=\begin{pmatrix}1&0&0&0\\0&1&1&0\\0&1&0&0\\0&0&0&0\end{pmatrix}$$
for $n=4$, at the adjacency matrix $A(C_5)$ of the $5$-cycle for $n=5$, and at $A(C_5)\oplus(1)$ for $n=6$.

## Description

So the factor $2$ of S4260 is not lost at $k=2$ for $n\le6$. Sieve identity: with $E_n$ the even-weight subspace, $\mathbf 1_{\Lambda_2}=\frac12\mathbf 1_{E_n}(1-(-1)^{e_2})$ for $n\le5$, minus $\delta_{\mathbf 1}$ at $n=6$. The form of $(-1)^{e_2}$ on $E_n$ is the dot product. By S3507(1) both terms map to single phases iff $B|_{E_n}$ and $(B+I)|_{E_n}$ are nondegenerate. For $C_5$: on $E_5\cong\mathbb F_{16}$, $A(C_5)$ is multiplication by $\alpha+\alpha^{-1}\notin\{0,1\}$, $\alpha$ of order $5$. At $n=3$ the sieve pair has no such $B$ and the decomposition is pair plus point: $F=(1+i)u_2\psi(y_1,y_3)+iu_1u_3$.

The sieve phases have overlap $-\frac12,-\frac12,-\frac14,0$ at $n=3,4,5,6$. Their Walsh support is all weights $\equiv2\pmod4$. From $n=7$ the junk is the layer $\Lambda_6$ (S1160), and the rank jumps to at least $5$ (S0328).

## Evidence

`attacks/round39-fullsupport/L06-note.md`, Section 8 (Theorem 8.1).

## History

- 2026-10-31 created in round 39 by agent L06.
- 2026-10-31 round 39 referee (`attacks/round39-fullsupport/referee-T12.md`): Correct. All four witnesses rechecked; sieve identity by weights; radical arguments rederived; lower bounds S0315, S4201 match; $\tau_1,\tau_2$ also computed directly at sample points for $n=4,5,6$, moduli $2^{3/2},4,2^{5/2}$. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
