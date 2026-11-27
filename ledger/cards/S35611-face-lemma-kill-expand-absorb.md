---
id: S35611
aliases: [S35611]
kind: lemma
title: face lemma - on a face of a covered triple, kill sparse traces with one hyperplane each, expand dense traces into 2^codim phases, absorb tiny ones; S2303 bounds what is left
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round53-pg
uses: [S0001, S2303, S34131, S34550]
assumes: []
concludes: []
related: [S34730, S34253, S35612, S35613, S35616, S35617, S35503]
proofs: [attacks/round53-pg/12-uncertainty-giant-webs.md]
referees: [attacks/round53-pg/15-referee-12.md]
superseded_by:
tags: [Dicke, third-layer, uncertainty-principle, quadratic-phases, faces, NORM-BASED]
lean:
statement_sha: e2d43d54f653f697
---

## Statement

Let $g$ be a nonzero vector supported on $\Lambda_3=\{x\in\mathbb F_2^n:|x|=3\}$, $g=\sum_{t\in T}c_tt$ with $c_t\ne0$ and every $t$ a stabilizer state supported in the odd-weight strings, with support flat $A_t$. Let $y=\mathbf 1_\tau$ ($|\tau|=3$) with $g(y)\ne0$ and let $W$ be an affine flat with $y\in W\subseteq\{x:x_i=1\ \forall i\in\tau\}$. Let $\mathrm{Full}=\{t:A_t\supseteq W\}$, and for every other $t$ with $A_t\cap W\ne\emptyset$ let $c_t=\dim W-\dim(A_t\cap W)$. Split these other terms into sets $X,Q,Y$ so that every $t$ with $y\in A_t$ lies in $X$. With $\mathcal B(s)=2^{12\sqrt{s\log_2(2s)}}$:
(a) $2^{\dim W-|Q|}\le\mathcal B(s)\big(1+\sum_{t\in Y}2^{\dim W-c_t}\big)$, where $s=|\mathrm{Full}|+\sum_{t\in X}2^{c_t}$.
(b) If $W=\bigcap_{t:\,y\in A_t}A_t\cap\{x_\tau=1\}$ and $N$ is the number of terms $t$ with $y\notin A_t$ and $A_t\cap W\ne\emptyset$, then $\dim W\le N+3(k-1)$ and $\dim W\le N+12\sqrt{k\log_2(2k)}$, where $k=\#\{t:y\in A_t\}$.
(c) If instead $f=\sum_tc_tt$ (odd terms) only vanishes on $E=\{|x|\equiv3\ (4),\ |x|\ge7\}$ and $f(y)\ne0$, then (a) holds with $\mathcal B(2s)$ and (b) with $3(k-1)+2$ and $12\sqrt{2k\log_2(4k)}$.

## Description

The S2303 lever of the round-53 wave-3 brief, made exact. Proof of (a): for $t\in Q$ intersect $W$ with a hyperplane through $y$ that misses $A_t\cap W$ (one dimension per killed term, whatever its codimension); on the resulting flat $W'$ the terms of Full and $X$ sum to $g(y)\delta_y$ minus the $Y$-terms, nonzero at $y$; a term meeting $W'$ in codimension $c$ is a combination of $2^c$ $\mathbb Z_4$-quadratic phases on $W'$ (indicator of a flat as an average of characters times the extended phase); S2303(2) bounds the support from below, the $Y$-traces from above. (b) is (a) with $Q$ = all traces, plus the degree version (RM distance applied to $[F\ne0]$, degree $3(k-1)$, as in [[S34550]]). (c) applies (a) to the sieve $f\mathbf 1_M=\sum c_t\frac12(t+iS^{\otimes n}t)$.

Consequences: at a face all of whose traces have codimension $\le c_0$, $\dim W=O(\sqrt{2^{c_0}|T|\log|T|})$ (the brief's target holds at dense faces); in general $\dim W\le\sigma+O(\sqrt{(k+2^{c_0}N_{\le c_0})\log})$ with $\sigma$ the number of traces of codimension $>c_0$. The killing step replaces the nested-scale gap argument of [[S34730]] ([[S35612]]). Sharpness and the cap of the method: [[S35613]]. Lemma 1.1 of the route file checks that restrictions of stabilizer states to flats, pulled back by affine bijections, are exactly the phases $i^{m\cdot z+2q(z)}$ that S2303(2) requires. NORM-BASED in (a), (c) and the second bound of (b).

## Evidence

`attacks/round53-pg/12-uncertainty-giant-webs.md`, Section 1 (Lemma 1.1) and Section 2.2 (Lemma 2.2, Corollaries 1-5).

## History

- 2026-11-22 created in round 53 by line 12.
- 2026-11-23 adopted into the ledger from round 53 (`attacks/round53-pg/`); refereed by attacks/round53-pg/15-referee-12.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
