---
id: S39404
aliases: [S39404]
kind: conjecture
title: Conj QUP_gamma - support uncertainty with exponent gamma < 1/2, def_D(g) <= C ph_D(g)^gamma for every phase sum; equivalently fs(|0^l>) >= (l/C')^(1/gamma) (superquadratic AND)
status: stated
priority: high
date: 2026-11-23
round: attacks/round60-skeleton-uncertainty
uses: [S0001, S39400]
assumes: []
concludes: []
related: [S2303, S39401, S39409, S0067, S4532, S36660, S38253, S39406, S39408]
proofs: []
referees: []
superseded_by:
tags: [uncertainty-principle, AND, full-support, exponent, open, round60]
lean:
statement_sha: 90b11fe04a00e5c9
---

## Statement

There are $\gamma<\frac12$ and $C>0$ such that $\mathrm{def}_D(g)\le C\,\mathrm{ph}_D(g)^\gamma$ for every $n$, every affine subspace $D\subseteq\mathbb F_2^n$ and every nonzero $g:D\to\mathbb C$ (notation of [[S39400]]).

## Description

The quadratic uncertainty exponent below Sinha–Lovitz: [[S2303]](2) is the case $\gamma=\frac12+o(1)$. By [[S39401]] it is equivalent to $A(s)\le C's^\gamma$, i.e. $\mathrm{fs}(|0^\ell\rangle)\ge(\ell/C')^{1/\gamma}$, the superquadratic AND case (line 05 of round 60). Known: $\mathrm{fs}(|0^n\rangle)\ge n^2/(288\log_2n+O(1))$ ([[S2303]](3)) and $\le7^{\lceil n/6\rceil}$ (S4532); nothing refutes even $A(s)=O(\log s)$.

Restatement check. Base- and target-independent; this is direction 2 itself, not W-specific. It is implied by a positive answer to [[S0067]] ([[S39409]]). It does not by itself bound $\chi$ of anything: it bounds phase counts, and the link to stabilizer rank needs a compression statement ([[S39405]], [[S39407]]; reductions [[S39406]], [[S39408]]). The cap [[S38253]](ii) is the statement that the case $\gamma=\frac12$ is too weak for the tower.

What it buys alone (SKETCH, `01-formulation.md` §1.5): if every use of S2303(2) in the product descent ([[S37700]], [[S38470]]) goes through $A$ (true for [[S36660]]), TG$'$ holds below $m^{2/(1+\gamma)-o(1)}$. That moves the bottom of the window but never past $m^2$, because of the per-block cap.

## Evidence

`attacks/round60-skeleton-uncertainty/01-formulation.md` §1.5.

## Attempts

- 2026-11-25 `attacks/round62-dicke-beyond-32-25/07-beyond-sqrt-k-and-tau.md` **barrier**: multi-cluster code-valued elimination at $\delta_0$ is floored at $2^{\lceil m/2 \rceil} \ge (\sqrt{2})^m$ (`S40761`), capping code-valued uncertainty certificates at $\gamma = 1/2$; Gowers $U^3$ norm is $1$ on $L^2$-normalized $\delta_0$.
- 2026-11-25 `attacks/round62-dicke-beyond-32-25/07-beyond-sqrt-k-and-tau.md` **reduced**: reduced `S39404` (jointly with exact `S0023`) to the full-support fidelity conjecture `FID^{\mathrm{fs}}_\gamma` (`S40648`) via `S40649`.
- 2026-11-25 `attacks/round62-dicke-beyond-32-25/13-noncode-clifford-elimination-and-fid.md` **barrier**: non-code / arbitrary-$A$ multi-cluster elimination identities are still floored at $(\sqrt{2})^m$ (`S41000`), and uniform moments over $\mathcal{P}_{\mathrm{fs}}$ of order $o(n)$ cannot beat $2^{-n}$ (`S40885`).

## History

- 2026-11-23 created in round 60 by line 01 (formulation).
- 2026-11-24 adopted into the ledger from round 60 (`attacks/round60-skeleton-uncertainty/`).
