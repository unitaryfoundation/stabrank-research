---
id: S33535
aliases: [S33535]
kind: theorem
title: light flats - in a minimal decomposition of W_m a support flat of dimension d >= D_theta met by the other supports in at most 2^((1-theta)d) points carries at least d+1 terms; |S| >= m - |E cap U_R| + |R|
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S0004, S2303, S4103]
assumes: []
concludes: []
related: [S33230, S33122, S33316, S33531, S33532]
proofs: [attacks/round52-first-rungs/30-adaptive-w-stability.md]
referees: [attacks/round52-first-rungs/35-referee-30.md]
superseded_by:
tags: [W-state, stability, NORM-BASED, uncertainty-principle]
lean:
statement_sha: 3a48c537145d183f
---

## Statement

Let $S$ be a set of stabilizer states on $m$ qubits with $W_m\in\operatorname{span}S$ and no proper subset spanning $W_m$. For a flat $A$ among the supports let $s_A$ be the number of terms with support exactly $A$, $d_A=\dim A$, and $\mathrm{ov}(A)$ the number of points of $A$ lying in some other support. Fix $\theta\in(0,1]$ and let $D_\theta$ be the least integer with $\theta d-\log_2(d+2)>12\sqrt{d\log_2(2d)}$ for all $d\ge D_\theta$. If $d_A\ge D_\theta$ and $\mathrm{ov}(A)\le2^{(1-\theta)d_A}$ then $s_A\ge d_A+1$. Consequently $|S|\ge m-|E_m\cap U|+r$, where $r$ is the number of support flats not of this kind and $U$ their union; and if all terms have the same support then $|S|=\Omega(m^2/\log m)$.

## Description

Lemma 8 and Theorem 9 of the route file. NORM-BASED. Off $E_m$ and off the other supports, the sum $g_A$ of the terms on $A$ must vanish, so $|\operatorname{supp}g_A|\le d_A+1+\mathrm{ov}(A)$; Sinha–Lovitz ([[S2303]](2), on a flat [[S4103]](3a)) gives $|\operatorname{supp}g_A|\ge2^{d_A}/2^{12\sqrt{s_A\log_2(2s_A)}}$. This is [[S4103]](3b) at $k=1$ with the overlap term kept. Summing over flats and covering $E_m$ gives the inequality. Meaning: at any excess, decompositions whose supports overlap little are linearly non-optimal ($|S|\ge m$ if all flats are light), so near-optimal decompositions must cover at least half of $E_m$ by low-dimensional or heavily overlapped flats. $D_{1/2}\le10^4$, so the result is asymptotic in the dimension.

## Evidence

`attacks/round52-first-rungs/30-adaptive-w-stability.md`, Section 1.7.

## History

- 2026-11-22 created in round 52 (wave 3) by line 30.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/35-referee-30.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
