---
id: S33129
aliases: [S33129]
kind: lemma
title: two-row peel - a term with two layer columns not equal up to sign gives chi(phi tensor W_b) >= ceil(b/2) + 2 at even b; excess drops at each good step from an even stage
status: refereed
priority: archived
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0001, S0004, S0031, S0373, S33120]
related: [S0030, S32892, S33126]
proofs: [attacks/round52-first-rungs/13-magic-qubit-W.md]
referees: [attacks/round52-first-rungs/20-referee-13.md]
superseded_by:
tags: [W-state, lower-bound, magic-qubit, structure]
lean:
statement_sha: 3c06555763bdc6b7
---

## Statement

Let $\phi$ be a qubit state that is not a stabilizer state, $b\ge2$ even, and $T$ a decomposition of $\phi\otimes W_b$ into stabilizer states on $\{0\}\cup[b]$. Suppose some $s\in T$ either has $R$-support (the set of $y\in\mathbb F_2^b$ with $s(\cdot,y)\ne0$) whose direction space contains a weight-one vector, or has two layer columns $s(\cdot,f_k)\ne0$, $s(\cdot,f_n)\ne0$ ($k\ne n$) with $s(\cdot,f_k)\ne\pm s(\cdot,f_n)$. Then $|T|\ge\lceil b/2\rceil+2$.

## Description

Line 13 of round 52, Proposition 8. The projection-separation step of [[S0031]] on the two-row target $\sum_j\phi_j\otimes|f_j\rangle$ (plus an origin column): killing $s$ by $\Pi_{\epsilon\sigma_q}$, $q\in L_s$ with $X$-part $(a_0,f_k+f_n)$, and restricting $y_n=0$ merges column $n$ into column $k$ as $\frac12(\phi+\epsilon\theta Q_0\phi)$ with $\theta=\pm i^{b_k+b_n}$. When $b_k+b_n$ is odd the merged column is a Clifford image of $\phi$, so only one coordinate is lost (a good step) and [[S33120]] on $b-1$ coordinates gives the extra unit. From $s(\cdot,f_k)=\pm i^{b_k+b_n}Q_0s(\cdot,f_n)$ an odd choice exists iff the two columns are not equal up to sign. Bookkeeping: along any peel, $|T|\ge\lceil n/2\rceil+1+g$ with $g$ the number of good steps taken at even stages. So decompositions with $\lceil b/2\rceil+1$ terms at even $b$ are layer-uniform: every term acts on the layer as $\tau_s\otimes\ell_s$, $\tau_s$ a stabilizer state, $\ell_s=\pm$const. The block decomposition of [[S32892]] is layer-uniform. A slope bound by this route needs good steps at a positive fraction of even stages, which is not proved.

## Evidence

`attacks/round52-first-rungs/13-magic-qubit-W.md`, Section 1.7.

## History

- 2026-11-21 created in round 52 by line 13.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/20-referee-13.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
