---
id: S39441
aliases: [S39441]
kind: theorem
title: tower slice - every decomposition of W_m^(x)J satisfies sum of survival-weighted prices >= Q(n - 2J); exact for pair products and complete terms; support uncertainty on O^J is dominated by AND
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round60-skeleton-uncertainty
uses: [S0001, S0004, S4483, S38850, S39440]
assumes: []
concludes: []
related: [S2303, S38253, S38333, S39443]
proofs: [attacks/round60-skeleton-uncertainty/02-full-support-reduction.md]
referees: [attacks/round60-skeleton-uncertainty/08-referee-02.md]
superseded_by:
tags: [full-support, W-tower, slice, AND, uncertainty, round60]
lean:
statement_sha: b2419a0ea4c4b267
---

## Statement

Let $n=mJ$, $O\subseteq\mathbb F_2^m$ the odd strings, $E$ the units, and $W_m^{\otimes J}=\sum_{t\in T}c_tt$ with every $t$ supported in $O^J$. For $u\in C_1\times\dots\times C_J$ let $\Lambda_u=\{x\in O^J:x_{b,u_b}=1\ \forall b\}$ ($\dim\Lambda_u=n-2J$, $\Lambda_u\cap E^J$ a single point), $c^{\Lambda_u}_t$ the codimension of $\mathrm{supp}\,t\cap\Lambda_u$ in $\Lambda_u$, and $\pi_t=\mathbb E_u[\mathbf 1[t|_{\Lambda_u}\ne0]\,Q(c^{\Lambda_u}_t)]$ for $u$ uniform. Then:
(a) $\sum_{t\in T}\pi_t\ge Q(n-2J)$, and $c_t-J\le c^{\Lambda_u}_t\le c_t$ with $c_t$ as in S39440;
(b) if every $t$ is a pair product $\bigotimes_b(|e_{i_b}\rangle+|e_{j_b}\rangle)$ (phases allowed), (a) reads $|T|\ge(m/2)^J$; if every $t$ has $c_t=0$, it reads $|T|\ge Q(n-2J)$;
(c) if a nondecreasing $f$ satisfies $\mathrm{fs}(g)\ge f(N-\log_2|\mathrm{supp}\,g|)$ for every $g$ on every $\mathbb F_2^N$, then $Q(n-2J)\ge f(n-2J)\ge f((m-1-\log_2m)J)$, so on $W_m^{\otimes J}$ the slice certifies at least what $f$ certifies on $O^J$.

## Description

Restricting to a flat meeting the target in one point turns any W-tower decomposition into a decomposition of a point indicator by stabilizer functions of codimension $\le c_t$; S4483 on that flat gives (a) for each $u$, then average. The survival weight is what makes the bound exact for pair products (covering bound) as well as for complete terms (Sinha–Lovitz order). (c) says that in the computational frame a support-uncertainty law for W skeletons, the brief's absolute form on $O^J$, adds nothing beyond the AND problem $Q$ at size $n-2J$. Complete terms with $X$-twists keep survival 1 and pay at least $Q(\kappa_t-J)$, so this frame charges twists; S39443 is the twist-free single-block version, and it is the better target (only a polylog loss, since $n=O(m\log m)$ in the TG$'$ window).

## Evidence

`attacks/round60-skeleton-uncertainty/02-full-support-reduction.md`, Claim 2 and Claim 6.

## History

- 2026-11-23 created in round 60 by line 02.
- 2026-11-24 adopted into the ledger from round 60 (`attacks/round60-skeleton-uncertainty/`); refereed by attacks/round60-skeleton-uncertainty/08-referee-02.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
