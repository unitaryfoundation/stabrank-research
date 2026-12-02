---
id: S43231
aliases: [S43231]
kind: proposition
title: stabilizer nullity of the Dicke state D^K_d is K - 1 (K - 2 at d = K/2), so a single postselected Clifford circuit needs at least K - 2 T states to prepare it
status: refereed
priority: normal
date: 2026-12-02
round: attacks/auto-S42161-ball-cover-nullity
uses: [S42089]
related: [S41822, S43230, S43105]
proofs: [attacks/auto-S42161-ball-cover-nullity/README.md]
referees: [attacks/auto-S42161-ball-cover-nullity/referees.md#02-referee]
superseded_by:
tags: [Dicke, T-count, barrier, stabilizer-nullity]
lean:
statement_sha: 96025e8c983cc514
---

## Statement

Let $K\ge2$, $1\le d\le K-1$ and $D^K_d=\sum_{|x|=d}|x\rangle$. With the stabilizer nullity $\nu$ of [[S42089]], $\nu(D^K_d)=K-1$ if $2d\ne K$ and $\nu(D^K_{K/2})=K-2$. Hence $D^K_d$ is, up to a nonzero scalar, the image of $|T\rangle^{\otimes n}$ under Clifford gates, stabilizer ancillas and Pauli postselections only if $n\ge K-2$.

## Description

The $Z$-type stabilizers of a layer are $I$ and $(-1)^dZ^{\otimes K}$, since transpositions of coordinates preserve the layer. A translation $x\mapsto x\oplus a$ preserves the layer $L_d$ only for $a=0$, or for $a=1^K$ when $2d=K$, because for $0<|a|<K$ the overlap $|x\wedge a|$ is not constant on $L_d$. So $|G(D^K_d)|$ is $2$ or $4$. The last sentence is [[S42089]](1).

Reading. With single circuits, the synthesis rate $\tau_{\mathrm{Dicke}_2}$ of [[S41822]](3) is at least $1$, so that route gives at most $c_T\ge0.02298384$.

## Evidence

`attacks/auto-S42161-ball-cover-nullity/README.md#01-ball-cover-nullity`, Proposition 7.

## History

- 2026-12-02 proved by agent D (claim S42161, PR 109).
- 2026-12-02 refereed Correct by a fresh-context referee (`02-referee.md`), edge cases $d=1$, $d=K-1$, $2d=K$ checked.
