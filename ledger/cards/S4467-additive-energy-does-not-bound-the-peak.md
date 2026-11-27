---
id: S4467
aliases: [S4467]
kind: proposition
title: The peak K is not O(E(S)/s), although K = E/s on groups, on three real phases and on sunflowers
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round39-fullsupport
uses: [S0001, S4460, S4464]
assumes: []
concludes: []
related: [S4461, S4468]
proofs: [attacks/round39-fullsupport/L02-note.md]
referees: [attacks/round39-fullsupport/referee-T04.md]
superseded_by:
tags: [additive-energy, peak, counterexample, round39]
lean:
statement_sha: 52283f3f2889f75b
---

## Statement

Let $E(S)=\#\{(a,b,c,d)\in S^4:ab=cd\}$ for a set $S$ of real phases normalised at $x_0$. In the setting of S4464(2) with all $\kappa(p_i)=3$, let $\Delta$ be the full cube on $a$ blocks together with $m$ singletons on further blocks, $c=2^a$. Then $s=c+m$, $K(x_0)=c^2+3m$, $E=s^2+(c-1)c^2+4mc+2m(m-1)$. So $K=19>E/s=17.8$ at $a=2$, $m=1$, and $K/(E/s)\to\infty$ along $m=\lceil c^{3/2}\rceil$.

## Description

$E/s$ equals the sharp $K$ on three families: groups ($s^2$), $s=3$ ($7$), sunflowers ($3s-2$). The tempting inequality $K\le E/s$ would give $\mathrm{fs}(|0^n\rangle)\ge2^{n/2}$; it is false because $K$ is monotone in $S$ and $E/s$ is not. On this family the monotone version $\max_{A\subseteq S}E(A)/|A|$ is within a factor $2$ of $K$. That version is open.

## Evidence

`attacks/round39-fullsupport/L02-note.md`, Section 8.

## History

- 2026-10-31 created in round 39 by agent L02.
- 2026-10-31 round 39 referee (`attacks/round39-fullsupport/referee-T04.md`): Correct. Counts $r(0)=s$, $r=c$, $r=2$, $r=2$ sum to $s^2$; the $E$ formula is exact; $K=19$, $E=89$, $E/s=17.8$; ratio at least $c^{1/2}/26$ along $m=\lceil c^{3/2}\rceil$. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
