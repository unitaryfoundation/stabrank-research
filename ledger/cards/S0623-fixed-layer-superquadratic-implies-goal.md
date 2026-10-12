---
id: S0623
aliases: [S0623]
kind: theorem
title: S0622 (superquadratic at some fixed layer) implies the goal S0023
status: refereed
priority: normal
date: 2026-10-10
round: attacks/round29-depth
uses: [S0001, S0004, S0302, S0303]
assumes: [S0622]
concludes: [S0023]
related: [S0354, S0352]
proofs: [writeup/series/01_transfer.tex, attacks/round29-depth/01-general-k.md]
referees: [attacks/round29-depth/09-referee-01.md]
superseded_by:
tags: [Dicke, transfer, T-state, reduction, general-k]
lean:
statement_sha: b943a2d7e6801a58
---

## Statement

If there are $k\ge3$ and $\epsilon>0$ with $\chi(D^n_k)\ge n^{2+\epsilon}$ for all large $n$ ([[S0622]]), then $\chi(T^{\otimes m})=\Omega(m^{2+\epsilon})$, hence $\chi(T^{\otimes m})\ge m^{2+\epsilon'}$ for every $\epsilon'<\epsilon$ and all large $m$ ([[S0023]]).

## Description

Reduction card, the general-$k$ sibling of [[S0354]]: [[S0303]] at layer $k$ with $\alpha=2+\epsilon$. The transfer [[S0302]] ($\chi(D^n_k)\le\chi(T^{\otimes(4n-4)})$) holds for every $0\le k\le n$, so nothing depends on the layer. Explicitly: for $m\ge4$ put $n=\lfloor m/4\rfloor+1$; then $4n-4\le m$ and $\chi(T^{\otimes m})\ge\chi(T^{\otimes(4n-4)})\ge\chi(D^n_k)\ge(m/4)^{2+\epsilon}$ (monotonicity of $\chi(T^{\otimes j})$ in $j$ by a one-qubit $\langle0|$ projection).

## Evidence

`writeup/series/01_transfer.tex` (Corollary 2, item 1); `attacks/round29-depth/01-general-k.md` Lemma 5.0 (the same transfer step).

## History

- 2026-10-10 created in round 29 by route 01.
- 2026-10-10 refereed Correct by round 29 route 09 (`attacks/round29-depth/09-referee-01.md` §5, §6: explicit transfer with $n=\lfloor m/4\rfloor+1>m/4$ and the one-qubit monotonicity re-derived). Status set to refereed.
