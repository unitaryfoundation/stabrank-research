---
id: S4466
aliases: [S4466]
kind: proposition
title: Compression bound K <= 2^t s and isotropic restriction of a union of cosets of a real group
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round39-fullsupport
uses: [S0001, S3444, S4460]
assumes: []
concludes: []
related: [S2300, S4463]
proofs: [attacks/round39-fullsupport/L02-note.md]
referees: [attacks/round39-fullsupport/referee-T04.md]
superseded_by:
tags: [peak, isotropy, chevalley-warning, additive-structure, round39]
lean:
statement_sha: 7d26cd2f69ec58b2
---

## Statement

Let phases be normalised at $x_0=0$. (1) If $M$ is a subspace of codimension $t$ on which every ratio $\phi_j\bar\phi_1$, $j\le s$, is a scalar times a character of $M$, then $K_{\mathrm{span}(\phi_j)}(0)\le2^ts$. (2) Let $h_i=(-1)^{q_i}$, $q_i(0)=0$, $i\le r$, generate $H$, and $n>2r$. Then all $q_i$ vanish on a subspace of dimension $d=\lceil(n-2r)/(r+1)\rceil$. If $\delta_0$ lies in the span of phases in $K$ cosets of $H$, then $\mathrm{fs}(|0^d\rangle)\le K$, so $K\ge d^2/(32\log_2(2d))$.

## Description

(1) is tight on the tower ($t=m$, $s=2^m$, $K=4^m$) and charges $2|I|$ for a cluster with a common linear factor, whose merged code is huge. (2) is the greedy totally singular subspace with Chevalley's theorem. With the quoted polynomial Freiman-Ruzsa theorem over $\mathbb F_2$ (Gowers-Green-Manners-Tao: $|A+A|\le K_0|A|$ gives a cover by $2K_0^{12}$ cosets of a subspace of size at most $|A|$), a real decomposition of $\delta_0$ with $s=n^{O(1)}$ terms has doubling at least $n^{1/6-o(1)}$. That is weak, since the restriction loses a factor $r+1$ in $n$.

## Evidence

`attacks/round39-fullsupport/L02-note.md`, Section 7.

## History

- 2026-10-31 created in round 39 by agent L02.
- 2026-10-31 round 39 referee (`attacks/round39-fullsupport/referee-T04.md`): Correct. (1) Parseval on $M$ plus density $2^{-t}$. (2) $\dim W_k\ge n-(r+1)(k-1)>2r$ exactly for $k\le d$; Chevalley; cosets collapse on $A$; S3444(2) applies since $d\ge1$. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
