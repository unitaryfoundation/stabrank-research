---
id: S39940
aliases: [S39940]
kind: proposition
title: S4484 at k=1 - only the pricing clause g <= chi(W_m) bites, its Q-clauses exclude no gain below 2^(0.032m), so every G(m) up to order m stays open
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round61-gain
uses: [S4484, S4483, S4532, S39601, S0030]
assumes: []
concludes: []
related: [S39600, S39942, S39943, S4481]
proofs: [attacks/round61-gain/02-direct-sum.md]
referees: [attacks/round61-gain/06-referee-02.md]
superseded_by:
tags: [full-support, W-state, direct-sum, barrier, gain, round61]
lean:
statement_sha: ee58658b6d7f487b
---

## Statement

Let $Q(n)=\mathrm{fs}(|0^n\rangle)$ and $G(m)=\mathrm{fs}(W_m)/Q(m-1)$. For all sufficiently large $m$:
(a) for every $0<g\le\frac3{14}2^{0.032m}$, the conclusions of [[S4484]] at $(n,k)=(m,1)$ that bound $Q$ (the second part of clause (1), clause (2), and clause (3) for even $m$) hold unconditionally by [[S4532]], so they exclude no such $g$;
(b) the remaining conclusion, $g\le\chi(W_m)=\lceil m/2\rceil$ in clause (1), is the pricing [[S4483]] of the pair decomposition, and its sharp form is $G(m)\le\lfloor m/2\rfloor+2$ ([[S39601]](a));
(c) hence S4484 at $k=1$ gives no lower bound on $G(m)$ beyond $1$ and no upper bound below $\lceil m/2\rceil Q(m)/Q(m-1)\ge\lceil m/2\rceil$; it is consistent with $G\to\infty$, with $G(m)\ge m^\eta$ for every $\eta<1$, and with $G(m)\ge cm$ for every $c<\frac12$.

## Description

Proof of (a): $Q(m)\le7^{\lceil m/6\rceil}\le7\cdot2^{0.468m}$ (S4532), so $Q(m)\le\frac32 2^{\lceil m/2\rceil}/g$ holds for $g\le\frac3{14}2^{0.032m}$; clause (2) concerns $Q(m-1)\le Q(m)$; clause (3) ($m$ even) asks $Q(m-1)\le2^{m/2}-g$, true for $g\le2^{m/2}-7^{\lceil(m-1)/6\rceil}$, which exceeds $\frac3{14}2^{0.032m}$ for large $m$ (at $m=2$ it fails: $Q(1)=2$, which is why the statement is asymptotic). (b), (c) are then read off.

Meaning. What S4484 blocks at $k=1$ is exactly the *full* direct sum ("$m$ point problems, $m$ prices"), false by a factor about 2 because two units lie on one line, a stabilizer term of codimension $m-1$ priced $Q(m-1)$. It leaves open $G\to\infty$, GAIN$_\eta$ for every $\eta<1$, and $G\ge cm$ for $c<\frac12$. It says nothing about partial direct sums (phase lists right only on the isolating flats); those are bounded in [[S39942]], whose case $t=2$ (the affine hull of two units has no third point) is the pair sharing behind S4484.

## Evidence

`attacks/round61-gain/02-direct-sum.md` §1.1.

## History

- 2026-11-23 created in round 61 by line 02.
- 2026-11-24 adopted into the ledger from round 61 (`attacks/round61-gain/`); refereed by attacks/round61-gain/06-referee-02.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
