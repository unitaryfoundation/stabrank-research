---
id: S34644
aliases: [S34644]
kind: theorem
title: tau_3(6) >= 11 (first open instance of Q5) and tau_3(l) >= floor(3l/2) + 2 for l >= 3; first open cells now tau_3(5) in {9,10} and Q5 at l = 7
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S34073, S34432, S34433, S34642]
related: [S34437, S34439, S34647, S33622, S0317, S33624]
proofs: [attacks/round52-first-rungs/65-tau3-four.md]
referees: [attacks/round52-first-rungs/72-referee-65.md]
superseded_by:
tags: [pencil, W-state, growth]
lean:
statement_sha: ae55fc070863e203
---

## Statement

$\tau_3(6)\ge11$, and $\tau_3(\ell)\ge\lfloor3\ell/2\rfloor+2$ for every $\ell\ge3$. The increments satisfy $\tau_3(k)-\tau_3(k-1)=2$ for $k\le4$.

## Description

From the two-step inequality $\tau_3(\ell)\ge\tau_3(\ell-2)+3$ ([[S34432]]) with the bases $\tau_3(3)=6$ ([[S34073]]) and $\tau_3(4)=8$ ([[S34642]]): $\tau_3(2k+1)\ge3k+3$, $\tau_3(2k)\ge3k+2$ for $k\ge2$. New values: $\tau_3(6)\ge11$, $\tau_3(8)\ge14$ (one more than [[S34433]] at even $\ell\ge4$); odd values unchanged ($\tau_3(5)\ge9$, $\tau_3(7)\ge12$). The instance $\ell=6$ of [[S34437]] (Q5) is settled. Since Q5 at $\ell$ is the absence of the increment pattern $(1,2,1)$ ending at $\ell$, and the first four increments are $2$, its first open instance is now $\ell=7$: $(\tau_3(4),\dots,\tau_3(7))\ne(8,9,11,12)$, i.e. $\tau_3(7)\ge13$. The slope is unchanged ($\frac32$); [[S33624]] stays open. Via [[S33622]] the class bound for $\mathrm{Sym}(3)^\ell$-invariant decompositions of $\psi_{3,3\ell}$ exceeds [[S0317]] by one at even $\ell$, a constant.

## Evidence

`attacks/round52-first-rungs/65-tau3-four.md`, Corollary 65.6.

## History

- 2026-11-22 created in round 52 by line 65.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/72-referee-65.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
