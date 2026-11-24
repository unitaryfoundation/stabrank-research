---
id: S39561
aliases: [S39561]
kind: theorem
title: pinned restriction - a decomposition whose terms have support codimension at most tau inside an affine domain A needs at least E'(w, tau) terms, w = floor(dim A - log2 |supp f cap A|)
status: refereed
priority: high
date: 2026-11-23
round: attacks/round60-skeleton-uncertainty
uses: [S0001, S0039, S39401]
assumes: []
concludes: []
related: [S4483, S0316, S0030, S4494, S2303]
proofs: [attacks/round60-skeleton-uncertainty/05-and-exponent.md]
referees: [attacks/round60-skeleton-uncertainty/10-referee-05.md]
superseded_by:
tags: [restriction, support, AND, W-tower, transfer, round60]
lean:
statement_sha: b85cae22b21facc3
---

## Statement

For $w\ge1$ and $0\le\tau<w$ let $E'(w,\tau)$ be the least number of $w$-qubit stabilizer states, each with computational support of codimension at most $\tau$, whose span contains $|0^w\rangle$ (so $E'(w,0)=\mathrm{fs}(|0^w\rangle)$). Let $f=\sum_{k=1}^Kc_ks_k$ be a function on $\mathbb F_2^N$ with stabilizer states $s_k$, let $A$ be an affine subspace of dimension $d$ with $S:=\mathrm{supp}\,f\cap A\ne\emptyset$, and let $\tau\ge0$ be such that every $s_k$ that does not vanish identically on $A$ satisfies $\dim(\mathrm{supp}\,s_k\cap A)\ge d-\tau$. Then $K\ge E'(w,\tau)$ for every integer $w$ with $\tau<w\le d-\log_2|S|$.

## Description

Proof: as in [[S39560]] pick $x_0\in S$ and a $w$-dimensional affine $D\ni x_0$ inside $A$ with $D\cap S=\{x_0\}$; then $f|_D=f(x_0)\delta_{x_0}$. A stabilizer amplitude $c\,\mathbf 1_{a+U}i^{\ell}(-1)^q$ restricted to $D$ is zero or of the same form on $D$; its support $\mathrm{supp}\,s_k\cap D$ is the meet of two affine subspaces of $A$, of dimension $\ge(d-\tau)+w-d$. An affine bijection $D\to\mathbb F_2^w$ is a Clifford (CNOT and $X$).

Use: the AND case transfers to any target through supports, with no loss in the count and a loss $\tau$ in dimension. For $W_m^{\otimes J}$ (terms of an optimal decomposition are odd on each block by [[S0316]]), $A=O^J$ (odd vectors in each block), $d=(m-1)J$, $|S|=m^J$, $w=\lfloor(m-1-\log_2m)J\rfloor$; with full-support terms ($\tau=0$) this gives $K\ge\mathrm{fs}(w)$, the brief's absolute form. Known lower bounds: $E'(w,\tau)\ge E_\infty(w-\tau)\ge\lceil(w-\tau)/2\rceil+1$ coefficient-free and $\Omega((w-\tau)^2/\log(w-\tau))$ by norms (round 51, `attacks/round51-restriction/21-fs-zero-state.md` Prop. 7.1–7.3, from [[S4494]]). Compare [[S4483]], which converts terms into full-support phases at cost $Q(\mathrm{codim})$ each; this card avoids that cost.

## Evidence

`attacks/round60-skeleton-uncertainty/05-and-exponent.md`, section 1.6.

## History

- 2026-11-23 created in round 60 by line 05.
- 2026-11-24 adopted into the ledger from round 60 (`attacks/round60-skeleton-uncertainty/`); refereed by attacks/round60-skeleton-uncertainty/10-referee-05.md (fixes listed there).
