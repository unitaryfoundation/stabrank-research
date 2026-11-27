---
id: S0403
aliases: [S0403]
kind: proposition
title: for n >= 7 every rank-attaining decomposition of 1_{|x| = 1 mod 4} is the sieve pair up to a diagonal Clifford
status: refereed
priority: archived
date: 2026-10-05
round: attacks/round26-towers
uses: [S0001, S0041, S0100, S0133, S4181]
related: [S0182, S0168, S0125, S0402, S0209]
proofs: [attacks/round26-towers/03-invariant-subwebs.md]
referees: [attacks/round36-referee/referee-N90.md]
superseded_by:
tags: [exact, 2-adic, exchange, rank-2, sieve]
statement_sha: 85666b848cdbe8e7
---

## Statement

Let $n\ge7$, $O=\{x:|x|\text{ odd}\}$, $e_2(x)=\binom{|x|}2$ and $t_2=\mathbf 1_{\{|x|\equiv1\ (4)\}}$. Every rank-attaining decomposition of $t_2$ has the form $t_2=\beta_1\tau\mathbf 1_O+\beta_2\tau\rho_0(-1)^{e_2}\mathbf 1_O$ with $\tau$ a Clifford phase on $O$, $\rho_0\in\mu_4$ and $v(\beta_1)=v(\beta_2)=-2$. Its span is rigid, and every Pauli $P$ with $PV=V$ lies, up to sign, in the stabilizer groups of both pieces.

## Description

Route 03 of round 26, Prop 3.2. A decomposition with distinct flats needs $|S|<2^{m(S)+2}$ ($m(S)$ the largest flat dimension inside $S$). This fails: $m(S)\le\lceil(n-1)/2\rceil$ (direction spaces of flats in $S$ are isotropic for $u\cdot v$ on the even-weight space), and $m(S)=2,3$ exactly at $n=7,8$ (computed). A common full-space flat is impossible because $\mathbf 1_S=e_1+e_3$ has degree 3. On $O$ the ratio is forced to be $\pm(-1)^{e_2}$. Rigidity is [[S0110]](iii), and invariant Paulis of rigid spans are trivial ([[S0133]]). This re-derives $e^{\min}(t_2)=2$ for $n\ge7$ ([[S0182]]) and strengthens it: the sieve pair is essentially the only optimal decomposition, so no rank-attaining decomposition of $t_2$ has a non-trivially invariant sub-web.

## Evidence

`attacks/round26-towers/03-invariant-subwebs.md` §3, Lemma 3.1, Prop 3.2. Part E of `scripts/r26_03_invariant_subwebs.py` (largest flats in $S$ for $n\le8$), log `attacks/round26-towers/data/r26_03_invariant_subwebs.log`.

## History

- 2026-10-05 created and proved in round 26 by route 03.
- 2026-10-30 Edge S0110 re-pointed to S4181: rigidity at ratio $\rho_0(-1)^{e_2}$, $\rho_0\in\mu_4$, is clause (iii) with $\gamma=\rho_0$; see attacks/round36-referee/Y2-report.md.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N90.md`): Minor. Lemma 2.2 does not carry over verbatim at $4\mid n$, where $\lvert S\rvert=2^{n-2}=\lvert O\rvert/2$. $\mathrm{aff}(S)=O$ repairs both steps. The $n=7$ flat bound is rechecked by hand. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
