---
id: S4411
aliases: [S4411]
kind: theorem
title: affine fibre maps on flats glue to one affine section under a hull condition, and the lift pulls back to a 0/1 vector with the same coefficients
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round38-prove
uses: [S0100]
assumes: []
concludes: []
related: [S3534, S3538, S4294, S1322]
proofs: [attacks/round38-prove/P10-note.md]
referees: [attacks/round38-prove/referee-Q19.md]
superseded_by:
tags: [lossless-lifts, cnot-trivialization, vertical-fiber, round38]
lean:
statement_sha: 22f7e4dbfdf4fde6
---

## Statement

Let $A_0,\dots,A_K\subseteq\mathbb F_2^n$ be non-empty affine flats with directions $W_p$, let $G$ be a finite $\mathbb F_2$-space, $f_p:A_p\to G$ affine, and let $H_j$ be the affine hull of $A_0\cup\dots\cup A_{j-1}$, with direction $D_j$. Assume (H): for each $j\ge1$, either (a) $H_j\cap A_j=\emptyset$ and $D_j\cap W_j=0$, or (b) there is $i<j$ with $A_i\cap A_j\ne\emptyset$, $f_i=f_j$ on $A_i\cap A_j$ and $D_j\cap W_j\subseteq W_i$. Then:

1. There is an affine $f:\mathbb F_2^n\to G$ with $f|_{A_p}=f_p$ for all $p$.
2. Let $D\le\mathbb F_2^k$, $G=\mathbb F_2^k/D$, and $\tilde t=\sum_{l=1}^M\gamma_l\tilde s_l\in\{0,1\}^{2^{n+k}}$ with stabilizer states $\tilde s_l$ (`S0100`) such that $\mathrm{supp}\,\tilde s_l=\{(x,y):x\in A_{p(l)},\ y\in f_{p(l)}(x)\}$, the value $f_{p(l)}(x)$ read as a coset of $D$. Then there is an affine $y_{\mathrm{glob}}:\mathbb F_2^n\to\mathbb F_2^k$ with $y_{\mathrm{glob}}(x)\in f_{p(l)}(x)$ for all $l$ and all $x\in A_{p(l)}$. The functions $s''_l(x)=\tilde s_l(x,y_{\mathrm{glob}}(x))$ are stabilizer states with support $A_{p(l)}$, and $t^{(0)}(x)=\tilde t(x,y_{\mathrm{glob}}(x))=\sum_l\gamma_ls''_l(x)$ is $0/1$.

## Description

Successor of [[S3534]]. The root assumed "distinct level hyperplanes or tree-compatible direction spaces", defined nowhere, and claimed a section on two-strand chains. That claim is false: shifting one strand of the $L=1$ chain by an ancilla bit keeps all fibre hypotheses and has no affine section (`attacks/round38-prove/P10-note.md`, Example C); [[S4294]] gives fibre equality, not a section. (H) is the exact induction: the new flat meets the hull only along directions where the map is already known, or not at all and with independent direction. It fails on the examples, as it must. The root's claim that the cut-ideal and depth theorems "apply directly" to the pullback is dropped: the $s''_l$ may be dependent and $\chi(t^{(0)})$ may be below $M$. See [[S3538]] and S4413 for what then remains.

Proof idea: extend an affine map from a flat to a larger flat by defining the linear part on a sum of two direction spaces; (a) and (b) make it well defined. Then compose with a linear section of $\mathbb F_2^k\to G$ and pull back along the graph.

## Evidence

`attacks/round38-prove/P10-note.md`, sections S3534 and S4411. Needs a referee.

## History

- 2026-10-31 created in round 38 by agent P10 as the successor of S3534.
- 2026-10-31 round 38 referee (`attacks/round38-prove/referee-Q19.md`): Correct. Hull induction rederived: (b) gives $\bar g_j=\bar f_j$ on $D_j\cap W_j$, (a) gives a direct sum with $v$. Any other overlap with $A_j$ lies in $A_i$, so nothing is missed. Graph pullback is a stabilizer state. |
- 2026-10-31 Created in round 38 as successor of S3534: affine gluing under a hull condition and the graph pullback; see attacks/round38-prove/P10-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
