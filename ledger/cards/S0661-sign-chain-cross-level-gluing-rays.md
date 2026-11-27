---
id: S0661
aliases: [S0661]
kind: lemma
title: cross-level rays of sign chains - u'-B is a stabilizer state when q is affine and F is a hyperplane
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round29-depth
uses: [S0001, S0562, S0660]
assumes: []
concludes: []
related: [S0660, S0663, S0561]
proofs: [attacks/round29-depth/03-catch-up.md]
referees: [attacks/round29-depth/12-referee-03.md, attacks/round36-referee/referee-N40.md]
superseded_by:
tags: [chain, rays, round29]
statement_sha: 2c8d4ad3d679abf8
---

## Statement

In a sign chain ([[S0562]]) let $u'=(-1)^q\mathbf 1_{T\times k}$ be a level-$k$ piece and $B=\epsilon\mathbf 1_{F\times k}+e\mathbf 1_{(F+c)\times(k+1)}$ a protrusion piece with $F\subseteq T$ and $(-1)^q=\epsilon$ on $F$. Then $u'-B=(-1)^q\mathbf 1_{(T\setminus F)\times k}-e\mathbf 1_{(F+c)\times(k+1)}$; if $F$ is a hyperplane of $T$ and $q$ is affine on $T$, this vector is a stabilizer state (supported on a flat meeting levels $k$ and $k+1$ in parallel cosets). Moreover, if $Z_k\cap T=F=F^k_j$, then $u'-B=-(n_{k,T}+w^{(j)}_k)$ with $n_{k,T}$ the part of $n_k$ on $T$ and $w^{(j)}_k$ the part of $w_k$ on $F+c$.

## Description

These are the "rays supported on two consecutive levels" of round 28 route 02 Computation 2.7: they identify a piece of the level-$k$ complement with a piece of the next virtual protrusion. Summed over the strand they give $n_k+w_k$, which already lies in $L_B$ by [[S0660]]; so they refine the lattice on the parts but are compatible with full depth (in two-strand chains they are the only extra rays and the depth is the presented one, [[S0663]]). Proof: the terms cancel on $F$; $T\setminus F$ and $F+c$ are cosets of $\mathrm{dir}F$ on distinct level labels, so their union is a flat; the phase is constant on each coset.

## Evidence

- `attacks/round29-depth/03-catch-up.md` Lemma 2.1, Lemma 2.4, Section 2 table (the $11$ extra rays of round-28 trial 117 written in the pieces, log `attacks/round29-depth/logs/r29_03_rays_t117.log`).

## History

- 2026-10-10 created in round 29 by route 03.
- 2026-10-10 refereed Correct by round 29 route 12 (independent enumeration scripts/r29_12_verify.py; fixes applied before first build)
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N40.md`): Correct. Pointwise identity, flat and constant-phase argument, and $u'-B=-(n_{k,T}+w^{(j)}_k)$ all check, since $(-1)^q=-\epsilon_k$ off $Z_k$. Only defect: $n_k$ is defined in S0660, which is not in `uses`. |
- 2026-10-30 Referee N40: S0660 defines $n_k$, used in the sealed text. attacks/round36-referee/Y3-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
