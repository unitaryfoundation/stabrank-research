---
id: S0402
aliases: [S0402]
kind: theorem
title: bent quadric target on 6 qubits - e_min = 2 and no rank-attaining decomposition has a Pauli-invariant sub-web (refutes S0209)
status: refereed
priority: archived
date: 2026-10-05
round: attacks/round26-towers
uses: [S0001, S0041, S0100]
related: [S0209, S0203, S0133, S0110, S0181, S0121, S0168]
proofs: [attacks/round26-towers/03-invariant-subwebs.md]
referees: [attacks/round37-referee/referee-R09.md]
superseded_by:
tags: [exact, 2-adic, exchange, rank-2, projection, counterexample]
statement_sha: 92efb34e507ce026
---

## Statement

Let $n=6$, $q=x_1x_2+x_3x_4+x_5x_6$, $S=\{x\in\mathbb F_2^6:q(x)=0\}$ ($|S|=36$) and $t=\mathbf 1_S=\frac12(\mathbf 1+(-1)^q)$. Then $\chi(t)=2$, every rank-attaining decomposition of $t$ is $t=\beta_1\tau\mathbf 1+\beta_2\tau\rho_0(-1)^q$ with $\tau$ a Clifford phase on $\mathbb F_2^6$, $\rho_0\in\mu_4$ and $v(\beta_1)=v(\beta_2)=-2$, so $e^{\min}(t)=2$; and for no rank-attaining decomposition of $t$ is there a non-identity Pauli $P$ with $PV=V$, $V$ the span of its two pieces.

## Description

Route 03 of round 26, Theorem 2.4 (with Lemmas 2.1 to 2.3). Proof: a decomposition with two distinct flats forces a flat of size $>|S|/4=9$ inside $S$, but flats inside a level set of a bent form have totally isotropic direction spaces, of dimension $\le3$. So both pieces have full support, and their ratio is forced to be $\pm(-1)^q$ (a $\pm i$ ratio would make $S$ an affine hyperplane), with coefficients $\frac12\cdot$unit. A Pauli preserving $\tau\,\mathrm{span}(\mathbf 1,(-1)^q)$ must have $Z$-part $0$ (from $P\mathbf 1$) and $X$-part in the radical of $B_q$, which is $0$. Since a rank-2 decomposition has only one sub-web of size $\ge2$, this answers [[S0209]] in the negative, for every rank-attaining decomposition, hence also in the minimal-depth and "after exchange" forms. The span is rigid ([[S0110]](iii)) and the pieces have stabilizer distance $k=n$ ([[S0121]]). It is the full-support analogue of the sieve pair ([[S0168]]), whose pieces share $Z^{\otimes n}$. Same conclusion for every level set of a bent form on $n=2r\ge8$ variables (the larger one at $r=3$). At $n=4$ the minimal-depth form survives: $\mathbf 1_{\{x_1x_2+x_3x_4=1\}}$ has a depth-0 decomposition.

## Evidence

`attacks/round26-towers/03-invariant-subwebs.md` §2. Exact check: `python3 scripts/r26_03_invariant_subwebs.py`, Part A (all $4^6$ Paulis; largest flat in $S$ of dimension 3; $\mathrm{aff}(S)=\mathbb F_2^6$), log `attacks/round26-towers/data/r26_03_invariant_subwebs.log`.

## History

- 2026-10-05 created and proved in round 26 by route 03; settles S0209 (refuted).
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R09.md`): Correct. All clauses rechecked: $m(S)\le3$ excludes distinct flats, the common flat is $\mathbb F_2^6$, the ratio is forced, valuations are $-2$, and Lemma 2.3 leaves only scalars. Part A log agrees. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
