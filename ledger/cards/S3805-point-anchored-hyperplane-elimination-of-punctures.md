---
id: S3805
aliases: [S3805]
kind: lemma
title: point-anchored hyperplane elimination of punctures of an affine flat
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: []
assumes: []
concludes: []
related: [S2483, S2486, S2782, S2963, S3165, S3806, S3807]
proofs: [attacks/round31-argon/10-punctured-cell-l2-kraft.md]
referees: [attacks/round36-referee/referee-N17.md]
superseded_by:
tags: [cells, punctured-flat, hyperplane-cut, round35]
lean:
statement_sha: 2a850af061299ae9
---

## Statement

Let $A$ be an affine flat over $\mathbb F_2$, let $\{B_l\}_{l\in S}$ be a finite family of proper non-empty affine subflats of $A$ with $c_l=\mathrm{codim}_A(B_l)\ge1$, and let $x_*\in A\setminus\bigcup_{l\in S}B_l$. For each $l\in S$ there are exactly $2^{c_l-1}$ affine functionals $\alpha_l:A\to\mathbb F_2$ with $\alpha_l|_{B_l}\equiv0$ and $\alpha_l(x_*)=1$. For any choice of one such functional per $l\in S$, the set $F:=\{x\in A:\alpha_l(x)=1\ \forall l\in S\}$ is an affine subflat of $A$ containing $x_*$, disjoint from $\bigcup_{l\in S}B_l$, of codimension $r=\dim_{\mathbb F_2}\mathrm{span}\{d\alpha_l:l\in S\}\le|S|$ in $A$.

## Description

Clauses 1 and 2 of [[S2483]] with the false inequality removed, stated for any ambient flat because the dependents apply it inside $A_T$, $F_*(T)$, $E_0$ and $A_{12}$.

The root sealed $r\le|\{B_l:l\in S\}|$, the number of distinct subflats. That is false for free choices of the functionals: on $\mathbb F_2^3$ with $B_2=B_3=\{000\}$, $x_*=110$, $\alpha_2=x_1$, $\alpha_3=x_2$ one gets $r=2$ with one distinct subflat. The route proves only $r\le|S|$; it is the bound every dependent uses. Choosing one functional per distinct subflat restores the sharper count, and nothing needs it.

Proof. In $\mathrm{dir}(A)/\mathrm{dir}(B_l)\cong\mathbb F_2^{c_l}$ the point $x_*$ projects to a non-zero vector $v_l$ (base point in $B_l$), and the functionals are the linear forms $\bar\alpha$ on this quotient with $\bar\alpha(v_l)=1$; there are $2^{c_l-1}$. Next $F$ contains $x_*$, so it is the coset $x_*+\bigcap_l\ker d\alpha_l$, of codimension $r$. Finally $\alpha_l\equiv0$ on $B_l$ and $\equiv1$ on $F$.

When $A=A_T$ and $x_*\in\Omega_T$, with $S$ a set of punctures of $\Omega_T$, this gives $F\cap\Omega_T=F\setminus\bigcup_{l\notin T\cup S}(A_l\cap F)$ at once.

## Evidence

- `attacks/round31-argon/10-punctured-cell-l2-kraft.md`, Theorem 3.1(1)-(2) and their proofs.
- Counterexample to the sealed inequality: `attacks/round35-repair/referee-R03.md`, S2483, Fault 1.

## History

- 2026-10-30 created in round 35 by agent W2-B as the primary successor of S2483.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N17.md`): Correct. Functionals biject with linear forms on $\mathrm{dir}(A)/\mathrm{dir}(B_l)$ taking value 1 at a non-zero vector; $x_*\in F$ gives the coset and the codimension. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
