---
id: S4112
aliases: [S4112]
kind: theorem
title: Code merging of a phase-compatible flat pair and the quarter Kraft bound on a layer-free pure 2-cell
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round36-referee
uses: [S0001, S0041]
assumes: []
concludes: []
related: [S2566, S2241, S2242, S2565, S2567]
proofs: [attacks/round31-argon/14-extremal-flats-krawtchouk-fanout.md, attacks/round36-referee/referee-N04.md]
referees: [attacks/round37-referee/referee-R32.md]
superseded_by:
tags: [Dicke, code-merging, 2-cell-kraft, phase-collision, successor]
lean:
statement_sha: 6de2e38f4fb2df59
---

## Statement

Let $\Phi=\sum_{l=1}^r\tilde\phi_l$ be a multiple of $\mathbf 1_{\Lambda_k}$ on $\mathbb F_2^n$, $\tilde\phi_l=c_l\tau_l\mathbf 1_{A_l}$, with $c_l\ne0$, $A_l$ affine flats and $\tau_l:A_l\to\mu_4$ Clifford phases. Let $l_1\ne l_2$ with $A_{12}:=A_{l_1}\cap A_{l_2}\ne\emptyset$, put $c(l_i,l_j):=\dim A_{l_i}-\dim A_{12}$, $t:=c(l_1,l_2)+c(l_2,l_1)$ and $W_{12}:=A_{12}\setminus\bigcup_{l\notin\{l_1,l_2\}}A_l$.

1. **(Code merging.)** If $\bar\tau_{l_1}\tau_{l_2}$ is constant on $A_{12}$, there is a stabilizer code $E_{12}\subseteq(\mathbb C^2)^{\otimes n}$ with $\tilde\phi_{l_1},\tilde\phi_{l_2}\in E_{12}$, $\dim E_{12}=2^t$, $\chi(E_{12})\le2^t$, and every vector of $E_{12}$ is supported in $\mathrm{aff}(A_{l_1}\cup A_{l_2})$.

2. **(Layer-free 2-cell.)** If $W_{12}\cap\Lambda_k=\emptyset$, then $\bar\tau_{l_1}\tau_{l_2}$ is constant on $A_{12}$, or
   $$\sum_{l\notin\{l_1,l_2\},\ A_{12}\cap A_l\ne\emptyset}2^{-\mathrm{codim}_{A_{12}}(A_{12}\cap A_l)}\ge\frac14,$$
   and in the second case some $l_3\notin\{l_1,l_2\}$ has $\mathrm{codim}_{A_{12}}(A_{12}\cap A_{l_3})\le\lceil\log_2r\rceil+2$.

3. **(Multiplicity.)** If every point of $A_{12}\cap\Lambda_k$ lies in at least $M\ge3$ of the flats $A_1,\dots,A_r$, then $W_{12}\cap\Lambda_k=\emptyset$ and every such point lies in at least $M-2$ of the flats $\{A_l\}_{l\notin\{l_1,l_2\}}$.

## Description

Successor of S2566.

What was wrong. S2566(2) asked only for one layer point of degree $\ge3$ on $A_{12}$, and its proof then asserts $W_{12}\subseteq A_{12}\setminus\Lambda_k$, a non sequitur. Counterexample at $n=9$, $k=4$ (`attacks/round36-referee/referee-N04.md`): $G=\{x_{2i-1}+x_{2i}=1,\ i\le4\}$, pieces $\frac12\mathbf 1_G$, $\frac12(-1)^{x_9}\mathbf 1_G$, $\pm\delta_{x_0}$ with $x_0\in G\cap\{x_9=0\}$, and points. All three alternatives fail: the phase is not constant, the pair sums to $1$ on layer points of $W_{12}$, and the Kraft sum is $\frac1{16}$. The route's Theorem 5.2 has deep hypotheses that exclude this, and the card dropped them.

What changed. The hypothesis $W_{12}\cap\Lambda_k=\emptyset$ is added, which is what the proof uses, and clause 3 shows it follows when all of $A_{12}\cap\Lambda_k$ has degree $\ge3$. The middle alternative is gone: it is absorbed by the sharper bound $\frac14$ in place of $\frac18$. The hypothesis that $A_{12}\cap\Lambda_k$ generates $A_{12}$ was not needed. Clause 1 gains an actual proof of the support claim, and the citations of S0065, S0425, S2260, S2263 are gone: none of them says what was claimed.

Proof of 1, from the referee's notes; it replaces the pointer to Sinha-Lovitz. Let $s_i$ be the normalized states and $x_0\in A_{12}$. Constancy gives $|\langle s_{l_1},s_{l_2}\rangle|^2=2^{2\dim A_{12}-\dim A_{l_1}-\dim A_{l_2}}=2^{-t}$. For stabilizer states with non-zero overlap this forces the signed common stabilizer $S_\cap$ to have rank $n-t$, so its code has dimension $2^t$, contains both states, and has a stabilizer basis. For $h\perp\mathrm{dir}(A_{l_1})+\mathrm{dir}(A_{l_2})$, the operator $(-1)^{h\cdot x_0}Z^h$ fixes both states, so it lies in $S_\cap$. Hence every vector of the code is supported on $x_0+\mathrm{dir}(A_{l_1})+\mathrm{dir}(A_{l_2})=\mathrm{aff}(A_{l_1}\cup A_{l_2})$.

Proof of 2. Off the layer $\Phi=0$, so $c_{l_1}\tau_{l_1}+c_{l_2}\tau_{l_2}=0$ on $W_{12}$, and $\bar\tau_{l_1}\tau_{l_2}=-c_{l_1}/c_{l_2}$ there. So $W_{12}$ lies in one level set of $\bar\tau_{l_1}\tau_{l_2}=\kappa i^\lambda(-1)^q$ on $A_{12}$, with $\lambda$ affine, $q$ quadratic. If the phase is not constant, the level set has density $\le\frac34$: it is $\le\frac12$ when $\lambda$ is non-constant, and when $\lambda$ is constant $q$ is non-constant of degree $\le2$, so both $q$ and $q+1$ have density $\ge\frac14$. The complement of the level set has density $\ge\frac14$ and lies in $\bigcup_{l\notin\{l_1,l_2\}}(A_{12}\cap A_l)$; apply the union bound. There are at most $r-2$ terms, so the largest is $\ge\frac1{4r}$. Clause 3 is immediate.

The route's deep version is not sealed here: it has a point of $C_{\{l_1,l_2\}}^{\mathrm{deep}}\setminus U_{\le T_*}$ and the term $|L|2^{T_*-\dim A_{12}}$, and it could be carded if a user needs it.

## Evidence

- `attacks/round31-argon/14-extremal-flats-krawtchouk-fanout.md`, Theorem 5.2.
- `attacks/round36-referee/referee-N04.md`, sections 2 and 4, S2566.

## History

- 2026-10-30 created in round 36 by agent Z4 as successor of S2566.
- 2026-10-30 attacks/round36-referee/Z4-report.md: successor of S2566.
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R32.md`): Correct. Overlap count gives a code of dimension $2^t$, $Z^h$ gives the support, a level set of density $\le\frac34$ gives Kraft $\frac14$ and the codimension, clause 3 is counting. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
