---
id: S35660
aliases: [S35660]
kind: theorem
title: flat dichotomy - on a flat where f is at most a point, the full terms cancel identically or the partial terms cover a 1/B(K) fraction; every high-dimensional term has a companion of almost its dimension
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round53-pg
uses: [S0001, S2303]
assumes: []
concludes: []
related: [S34730, S34552, S35655, S35661, S35662, S35657]
proofs: [attacks/round53-pg/13-giant-web-adversary.md]
referees: [attacks/round53-pg/16-referee-13.md]
superseded_by:
tags: [uncertainty, quadratic-phases, dimension, cancellation, third-layer]
lean:
statement_sha: f00ba1334d45dc5f
---

## Statement

Let $\mathcal B(s)=2^{12\sqrt{s\log_2(2s)}}$, $g(K)=12\sqrt{K\log_2(2K)}+\log_2(2K)$, and $f=\sum_{t\in T}c_tt$ with $T$ a set of $K$ stabilizer states and all $c_t\ne0$. For a flat $W$ call $t$ full on $W$ if $W\subseteq\mathrm{supp}\,t$ and partial if $\emptyset\ne\mathrm{supp}\,t\cap W\ne W$; let $\Phi_W=\sum_{t\text{ full}}c_tt|_W$ and $Z=\mathrm{supp}(f|_W)$.
(i) Either $\Phi_W\equiv0$, or $|Z\cup\bigcup_{t\text{ partial}}(\mathrm{supp}\,t\cap W)|\ge2^{\dim W}/\mathcal B(\#\text{full})$.
(ii) If $f|_W=c\,\delta_{u_0}$ with $c\ne0$, $T_0$ is the set of terms whose support contains $u_0$ and $T_1$ the other terms meeting $W$, then $\dim W\le|T_1|+\sum_{t\in T_0}\mathrm{codim}_W(\mathrm{supp}\,t\cap W)+12\sqrt{|T_0|\log_2(2|T_0|)}$.
(iii) If $s\in T$, $W\subseteq\mathrm{supp}\,s$, $|Z|\le1$ and $\dim W\ge g(K)+1$, then some $t\in T\setminus\{s\}$ has $\dim(\mathrm{supp}\,t\cap W)\ge\dim W-g(K)$. In a decomposition of $\delta_{n,3}$, every term of support dimension $d\ge g(K)+4$ containing a weight-3 point $\mathbf 1_\tau$ has such a companion with $\dim(\mathrm{supp}\,t\cap\mathrm{supp}\,s)\ge d-3-g(K)$ (take $W=\mathrm{supp}\,s\cap\{x_\tau=1\}$).
(iv) In (iii), with $h_0=\lceil\log_2(2K\mathcal B(K))\rceil$: either there are $j\ge2$ terms including $s$ and a flat $W'\subseteq W$ of dimension $\ge\dim W-(j-1)g(K)$ inside all of them on which the full terms cancel identically, or there is a nested chain of at least $(\dim W-h_0)/g(K)$ distinct terms each containing a flat of dimension $\ge h_0$ inside $W$.

## Description

(i): off the partial flats $f=\Phi_W$ on $W$, and [[S2303]](2) applies to the nonzero combination $\Phi_W$ of full-support $\mathbb Z_4$-quadratic phases on $W$ (affine coordinate changes preserve that class). (ii): cut each term of $T_1$ off by a hyperplane through $u_0$, intersect with the terms of $T_0$, and apply (i) on the result. (iii): pigeonhole on the partial flats; a full companion exists when $\Phi_W\equiv0$. (iv): iterate (iii); each step adds a new term (it was partial). (i) has content only for $\dim W>\log_2\mathcal B$; below that it is a tautology of the values of $f$.

Sharp on the staircase [[S35655]], whose pieces have sizes $1,2,4,\dots$ on a face and stop (iv) at $j=2$ with an aligned pair. It bounds no dimension in a decomposition of $D^n_3$ (the cap [[S35662]]); it is the true local content of uncertainty on faces, replacing the face-dimension target [[S35651]]. The cancelling alternative is analysed in [[S35661]]; for two terms on the essential junk compare [[S34552]].

## Evidence

`attacks/round53-pg/13-giant-web-adversary.md`, Section 1.4 (Lemma 1.7, Corollary 1.8, Theorem 1.9).

## History

- 2026-11-22 created in round 53 by line 13.
- 2026-11-23 adopted into the ledger from round 53 (`attacks/round53-pg/`); refereed by attacks/round53-pg/16-referee-13.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
