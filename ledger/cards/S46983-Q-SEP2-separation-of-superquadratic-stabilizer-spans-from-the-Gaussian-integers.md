---
id: S46983
aliases: [S46983]
kind: question
title: Q SEP_2 - is there eps > 0 such that every span of at most m^(2+eps) stabilizer states on m qubits lies at distance at least 2^(-m^2/2+2m) from every Gaussian-integer vector outside it
status: refuted
priority: normal
date: 2026-12-07
round: attacks/auto-S44741-certificate-height
uses: [S0001, S46985]
assumes: []
concludes: []
related: [S44741, S46984, S46980, S46981, S41583, S46986, S41605]
proofs: []
referees: []
superseded_by:
tags: [approximate-rank, integrality, lattice, error-ladder, question, open]
lean:
statement_sha: 0d49aaa8dd347718
---

## Statement

With $\mathrm{sep}(W)$ as in [[S46982]]: is there $\epsilon>0$ such that, for all sufficiently large $m$, every complex span $W$ of at most $m^{2+\epsilon}$ stabilizer states on $m$ qubits (scaled to functions with values in $\{0,\pm1,\pm i\}$) satisfies $\mathrm{sep}(W)\ge2^{-m^2/2+2m}$?

## Description

Answered no ([[S46986]]): padding the growth gadget of [[S41605]] gives spans of fewer than $3m^2$ stabilizer states with $\mathrm{sep}(W)<2^{-0.51m^2}$. The text below is the original motivation, kept as a record.

Why it matters. A yes answer implies E$_2$ ([[S44741]]) by [[S46984]], and the question does not mention $T$: it asks how close a polynomially generated stabilizer span can come to a Gaussian-integer point it does not contain.

Known. [[S46982]](3) gives $\mathrm{sep}(W)\ge(D+1)^{-D/2}$, so the answer is yes for $D\le(1-o(1))\,m^2/(2\log_2m)$, which is the range of [[S44740]]. SEP$_2$ asks for $2^{-D^{1-\delta}}$ at $D=m^{2+\epsilon}$, i.e. that stabilizer spans are never as ill-conditioned against $\mathbb Z[i]^N$ as the worst $\{0,\pm1\}$ matrices. The circuit argument of [[S46982]](3) shows $\mathrm{sep}(W)$ is at least the least $\mathrm{sep}$ of its restrictions to circuits, so a negative answer needs ill-conditioning on circuits of size at least about $m^2/\log m$. Planted sign matrices on at most $m$ independent points are harmless.

It is stronger in form than E$_2$: it covers all integer targets, stabilizer states among them. A negative answer would not refute E$_2$.

## Evidence

None either way beyond the Hadamard bound; `attacks/auto-S44741-certificate-height/README.md#4-reduction-of-e_2-to-a-tau-free-separation-statement-checks-stalled-lines`.

## History

- 2026-12-07 stated by agent B (claim PR 205).
- 2026-12-07 `uses` repointed from [[S46982]] (deprecated) to its successor [[S46985]]. The Statement cites [[S46982]] only for the definition of $\mathrm{sep}$, which is the same in [[S46985]]; the spans here are of at most $m^{2+\epsilon}<2^m$ states, so $W\ne\mathbb C^N$ for large $m$.
- 2026-12-07 refuted: [[S46986]] (refereed, `08-referee-S46986.md`) answers the question no for every $\epsilon>0$, already with fewer than $3m^2$ states; the idea is in [[S41605]], archived since 2026-11-27, which this card overlooked. The Statement takes $\mathrm{sep}$ from [[S46982]], whose sealed Statement read literally has $W=\mathbb C^N$; the refutation is against the intended definition, the one in [[S46985]], under which the spans of [[S46986]] satisfy $W\ne\mathbb C^N$.
