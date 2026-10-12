---
id: S0544
aliases: [S0544]
kind: lemma
title: a single-flat family with as many atoms as phases has depth only from non-flat atoms, so 2^dim A >= 3M for a deep M-row pattern
status: refereed
priority: normal
date: 2026-10-06
round: attacks/round28-amax
uses: [S0100, S0500]
assumes: []
concludes: []
related: [S0425, S0420, S0426, S0128]
proofs: [attacks/round28-amax/01-adversary.md#lemma-34]
referees: [attacks/round29-depth/17-referee-r28-01.md]
superseded_by:
tags: [exchange-depth, a-max, single-flat, thin-patterns, round28]
lean:
statement_sha: 0d27c636901aa176
---

## Statement

Let $V$ be spanned by $M$ independent Clifford phases $\tau_1,\dots,\tau_M$ on one flat $A$ whose realised pattern set $P$ ([[S0425]]) has $|P|=M$ (atoms $=$ dimension). Then: (a) $V=\tau_1\cdot\{\text{atom-constant functions}\}$ and $L_V=\tau_1R^{\mathcal A}$ ([[S0128]]); (b) for every atom $F$ that is a flat, $\tau_1\mathbf 1_F\in\Sigma(V)$ and $e^{\min}(V,\tau_1\mathbf 1_F)=0$; (c) hence if $e^{\min}(V,\tau_1\mathbf 1_F)>0$ for every atom $F$, then every atom has at least $3$ points and $2^{\dim A}\ge3M$; (d) for the real $M=6$ pattern $P=\{0\}\cup\{\text{weight-}4\text{ vectors}\}\subseteq\mathbb F_2^5$ ($\epsilon(P)=6$, the $J-2I$ class of round 26), a flat atom forces $a_{\max}(V)\le2$, so $a_{\max}(V)=6$ needs six non-flat atoms, and no realisation on a flat of dimension $\le4$ has $a_{\max}(V)>2$.

## Description

For the $J-2I$ pattern a realisation is a partition $A=F_0\sqcup F_1\sqcup\dots\sqcup F_5$ with every $F_0\cup F_j$ a quadric, $q_j=1-\mathbf 1_{F_0}-\mathbf 1_{F_j}$, and the deep vector is $\mathbf 1_{F_0}=\frac18(3+\sum_j(-1)^{q_j})$; six non-flat cells need $18$ points. This is the counting reason behind the collapse of every realisation on $\mathbb F_2^3$ and $\mathbb F_2^4$ found in round 28 route 01 (Computations 2.3, 2.5), and it says where to look for a refutation of [[S0426]] through thin patterns: flats of dimension $\ge5$, cells of size $\ge3$ that are not flats, with all the quadric unions $F_0\cup F_j$.

## Evidence

- Proof: `attacks/round28-amax/01-adversary.md`, Lemma 3.4.
- On $\mathbb F_2^5$, where six non-flat cells fit, the $J-2I$ class has $85392$ reduced realisations and every one has $a_{\max}\le2$ (`scripts/r28_01_realM6_special.py 5 5`, log `attacks/round28-amax/data/r28_01_realM6_special_n5.log`, route file Computation 2.6).

## History

- 2026-10-06 created in round 28 by route 01 (adversary).
- 2026-10-10 refereed Correct by round 29 route 17 (`attacks/round29-depth/17-referee-r28-01.md` Section 2): (a) by dimension count, the same as [[S0500]](a) with $\rho=\tau_1$ (the Statement's pointer [[S0128]] is to the deprecated predecessor; `uses` already points to S0500, which is right); (b) a flat atom gives the ray $\tau_1\mathbf 1_F$; (c) sets of size $\le2$ are flats; (d) own Smith form of $N_P$ for the $J-2I$ pattern gives $\varpi$-exponents $[0,2,2,2,2,6]$ ($\epsilon=6$, $\det=-128$), the identities $(-1)^{q_l}=-1+2\mathbf 1_{F_0}+2\mathbf 1_{F_l}$ and the two-step argument $2\mathbf 1_F\in L_S$ re-derived (`scripts/r29_17_v4.py`). The $\mathbb F_2^5$ count in Evidence was read from the log, not rerun. Status set to refereed.
