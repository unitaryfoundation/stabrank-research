---
id: S34730
aliases: [S34730]
kind: lemma
title: group lemma - a combination of stabilizer states vanishing on the weights 7, 11, 15, ... with at most K large terms is nonzero on O_K(1) weight-3 points, at most (2^K - 1) beta(R_K + 3)
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S34131, S34550]
assumes: []
concludes: []
related: [S34552, S34672, S34731, S34732, S34736, S34739, S34372]
proofs: [attacks/round52-first-rungs/68-bounded-E-multiplicity.md]
referees: [attacks/round52-first-rungs/71-referee-68.md]
superseded_by:
tags: [Dicke, third-layer, junk, cancellation, restricted-class, mod-4]
lean:
statement_sha: 40e90d63ef0fedc6
---

## Statement

Let $E_n=\{x\in\mathbb F_2^n:|x|\equiv3\pmod4,\ |x|\ge7\}$, $\Lambda_3=\{x:|x|=3\}$ and $\beta(D)=\sum_{j\le3}\binom Dj$. For $K\ge1$ put $a_K=3K+2+\lceil\log_2K\rceil$, $\theta_0=0$, $\theta_{i+1}=K\theta_i+a_K$ and $R_K=3K-1+(K-1)\theta_{K-1}$. Let $G$ be a finite set of stabilizer states on $n$ qubits with nonzero coefficients $c_s$ such that $f=\sum_{s\in G}c_ss$ vanishes on $E_n$. Fix $D_1\ge0$. Suppose at most $K$ states $s\in G$ have $\dim(\operatorname{supp}s\cap\{x:|x|\text{ odd}\})\ge D_1$, and $m'$ others have nonempty odd part. Then
$$\#\{y\in\Lambda_3:f(y)\ne0\}\le m'\beta(D_1-1)+(2^K-1)\,\beta\big(R_K+3+\lceil\log_2(1+m'2^{D_1-1})\rceil\big).$$
In particular, if $|G|\le K$ then $f$ is nonzero on at most $(2^K-1)\beta(R_K+3)$ points of $\Lambda_3$: at most $26$ for $K=1$, at most $2502$ for $K=2$, and at most $72\cdot2^KK^{3K}$ for $K\ge2$.

## Description

The bounded-size form of the cancellation-propagation lemma [[S34550]]. That lemma needs every relevant term to contain the flat, and a single small term defeats its degree argument. Here arbitrary supports are allowed, provided there are boundedly many large ones.

Proof idea. Replace each term by its odd projection. Take a nonzero triple $y=\mathbf 1_\tau$ in no small support. Let $S$ be the set of terms through $y$ and $U=\bigcap_SA_s\cap F_\tau$ its face flat, whose only weight-3 point is $y$. On $U$ the traces of the other large terms have at most $K-1$ codimensions, so one of the $K$ windows $(\theta_i,\theta_{i+1}]$ is empty. Call traces of codimension $\le\theta_i$ large. Then
$$h=[\textstyle\sum_Sc_ss\ne0]\cdot e_2\cdot\prod_{\rm large}(1+\mathbf 1_{P_j})$$
has degree $\le R_K$ and is supported on $\{y\}\cup$(small traces). That set has fewer than $2^{\dim U-R_K}$ points once $\dim U>\Delta$. By the Reed-Muller distance $h\equiv0$, but $h(y)=1$. So $\dim U\le\Delta$, the atom's flat has dimension $\le\Delta+3$ (face dimension, [[S34131]]), and there are at most $2^K-1$ atoms.

$K=1$, $m'=0$ recovers the sharp form of [[S34131]] (an E-free covering term has dimension $\le5$), so [[S34672]] holds with $26$ in place of $130$. The $K$-dependence is $K^{O(K)}$. At $K=|T|$ it gives nothing useful; see [[S34739]].

## Evidence

`attacks/round52-first-rungs/68-bounded-E-multiplicity.md`, Section 1.2 (Lemma 1.3).

## History

- 2026-11-22 created in round 52 by line 68.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/71-referee-68.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
