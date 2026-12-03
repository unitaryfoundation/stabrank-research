---
id: S44022
aliases: [S44022]
kind: theorem
title: Window for CONF under S43101 - every witness of S43146 has 32Q >= 35P, so with S44020 ceil(35P/32) <= Q <= 3P - 1 and P >= 7
status: refereed
priority: normal
date: 2026-12-03
round: attacks/auto-S43146-koszul-floor
uses: [S41561, S43101, S43147, S44020]
assumes: []
concludes: []
related: [S43146, S43148]
proofs: [attacks/auto-S43146-koszul-floor/README.md#02-window]
referees: [attacks/auto-S43146-koszul-floor/referees.md#03-referee-s44020]
superseded_by:
tags: [T-state, lower-bound, exponent, asymptotic-spectrum, tensor, matrix-multiplication, barrier]
lean:
statement_sha: b796397c266cecbd
---

## Statement

Let $P\ge1$, $Q\ge0$ and a set $G$ of pairwise non-proportional $2P$-qubit Paulis satisfy the two conditions of [[S43146]]:
- $M_{P,Q}$ is a degeneration of $\Lambda_G(|T\rangle^{\otimes2P})$;
- $32\log_2|G|\le32Q+37P$.

If the spectral point of [[S43101]] at $k=1$ exists, then $32Q\ge35P$. Together with [[S44020]], every such triple then has $P\ge7$ and $\lceil35P/32\rceil\le Q\le3P-1$.

## Description

**Proof** (`attacks/auto-S43146-koszul-floor/README.md#02-window`). Take the point of [[S43101]] at $k=1$, so $t_A+t_B+t_C\ge\frac94$. A degeneration does not raise a spectral point, and $\phi(\Lambda_G\psi)\le|G|$, so $P(t_B+t_C)+Qt_A\le Q+\frac{37}{32}P$. Since $0\le t_A\le1$:
- the case $Q<P$ forces $\frac54\le\frac{37}{32}$, which is false;
- the case $Q\ge P$ gives $Q\ge\frac{35}{32}P$.

**Status.** This card is conditional on the unchecked import [[S43101]], as [[S43148]] is, but it uses a different point.
- This card uses S43101 at $k=1$, which is the claim $\omega\ge\frac94$.
- S43148 uses S43101 at $k=\frac{27}{32}$.
- Both points come from the same import, so on the route to [[S43105]] the window adds no new kind of dependence.

The monotonicity of spectral points under degeneration (F4') is proved with [[S43147]].

**Relation to the Description of [[S43146]].** That Description gives $Q\ge\frac85P$ from the claimed exponents at $k>1$, which lie outside S43101. The present bound uses only S43101.

The smallest admissible case is $P=7$, $8\le Q\le20$, with $|G|\ge255\cdot2^Q$.

## Evidence

`attacks/auto-S43146-koszul-floor/README.md#02-window`.

## History

- 2026-12-03 proved by agent A (round `attacks/auto-S43146-koszul-floor`); awaiting a referee.
- 2026-12-03 fresh-context referee `03-referee-S44020.md`: Correct with minor fixes, conditional on S43101 as stated. The referee checked facts (a) to (d), F4' included, both cases, and the window at $P=7$. Fixes applied:
  - S43147 was added to `uses`;
  - the Description now says that this card uses S43101 at $k=1$, and S43148 uses it at $k=\frac{27}{32}$.
  Status set to refereed. The Statement is unchanged.
