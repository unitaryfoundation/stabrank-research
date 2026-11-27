---
id: S3806
aliases: [S3806]
kind: lemma
title: codimension transfer - a subflat of codimension c meets a slice of codimension r in codimension at least c - r
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: []
assumes: []
concludes: []
related: [S2483, S2486, S2782, S2963, S3805, S3807]
proofs: [attacks/round31-argon/10-punctured-cell-l2-kraft.md]
referees: [attacks/round36-referee/referee-N17.md]
superseded_by:
tags: [cells, punctured-flat, kraft-inequality, round35]
lean:
statement_sha: 270510034e3275a3
---

## Statement

Let $F$ and $B$ be affine subflats of an affine flat $A$ with $\mathrm{codim}_A(F)=r$, $\mathrm{codim}_A(B)=c$ and $B\cap F\ne\emptyset$. Then
$$\mathrm{codim}_F(B\cap F)=c-\big(\dim A-\dim(\mathrm{dir}(B)+\mathrm{dir}(F))\big)\in[\max(0,c-r),\,c],$$
with $\mathrm{codim}_F(B\cap F)=c$ if and only if $\mathrm{dir}(B)+\mathrm{dir}(F)=\mathrm{dir}(A)$.

## Description

The codimension part of [[S2483]](3), with the two side conditions the route has and the sealed card dropped. The root asserted $\max(1,c_l-r_{\mathrm{low}})\le c_l(F)\le c_l$ for every $l\in S_{\mathrm{high}}$ with the convention $c_l(F)=\infty$ when $B_l\cap F=\emptyset$. The upper bound then fails ($\mathbb F_2^2$, $s_1=\mathbf 1$, $s_2=\mathbf 1_{x_1=0}$, $s_3=\delta_{00}$, $T=\{1\}$, $x_*=11$, $\alpha_2=x_1$: $c_3(F)=\infty>2$). The lower bound $1$ fails for the alternative anchor ($s_3=\mathbf 1_{x_1=1}$, $s_2=\delta_{00}$, $x_*=10$, $\alpha_2=x_1$: $F=B_3$, $c_3(F)=0$). Here $B\cap F\ne\emptyset$ is a hypothesis, and $\mathrm{codim}_F(B\cap F)\ge1$ holds exactly when $F\not\subseteq B$, in particular when $F$ has a point off $B$.

Proof. $\dim(B\cap F)=\dim(\mathrm{dir}(B)\cap\mathrm{dir}(F))=\dim B+\dim F-\dim(\mathrm{dir}(B)+\mathrm{dir}(F))$, hence $\mathrm{codim}_F(B\cap F)=\dim(\mathrm{dir}(B)+\mathrm{dir}(F))-\dim B$. This is the displayed formula, and $\dim F\le\dim(\mathrm{dir}(B)+\mathrm{dir}(F))\le\dim A$ gives the range.

If $\mathrm{dir}(B)+\mathrm{dir}(F)=\mathrm{dir}(A)$ the hypothesis $B\cap F\ne\emptyset$ is automatic (see `attacks/round35-repair/W2-B-note.md`, N1).

## Evidence

- `attacks/round31-argon/10-punctured-cell-l2-kraft.md`, Theorem 3.1(3) and its proof.
- Counterexamples: `attacks/round35-repair/referee-R03.md`, S2483, Faults 2 and 3.

## History

- 2026-10-30 created in round 35 by agent W2-B as a successor of S2483, clause 3.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N17.md`): Correct. The formula is the dimension identity for $\mathrm{dir}(B)\cap\mathrm{dir}(F)$, valid because $B\cap F\ne\emptyset$; $\dim F\le\dim(\mathrm{dir}B+\mathrm{dir}F)\le\dim A$ gives the range and the equality case. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
