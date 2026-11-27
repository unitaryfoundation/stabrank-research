---
id: S40523
aliases: [S40523]
kind: theorem
title: multi-block summed descent (NORM-BASED, corrected metadata) - chi(Psi tensor W_m^(x)ell) >= g + ell^2 m^2 / (800 D_(ell,m)(K)) when K < 2g, doubling up to (ell m)^(4/3 - o(1)) and bypassing S38471
status: proved
priority: archived
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S0004, S0373, S35500, S35821, S36660, S40522]
assumes: []
concludes: []
related: [S38296, S38297, S38299, S38471, S40445, S40446, S40447, S40524]
proofs: [attacks/round62-dicke-beyond-32-25/02-direct-dicke-pg-and-layer2.md, attacks/round62-dicke-beyond-32-25/04-referee-02.md]
referees: []
superseded_by:
tags: [W-state, tower, product-descent, cross-height, lower-bound, NORM-BASED]
lean:
statement_sha: 1b00a49e8ef9f9ce
---

## Statement

Let $\Lambda$ be the function of [[S36660]], and for integers $\ell\ge2$ and $m\ge3$ put $D_{\ell,m}(N)=2(\Lambda(N)+\log_2(\ell m+1)+1)(2+\ln(\ell m+1))+2$. Let $\Psi\ne0$ be a vector on a finite qubit set $R$, $g=\chi(\Psi)$, and $K=\chi(\Psi\otimes W_m^{\otimes\ell})$.
(a) If $K<2g$, then
$$K\ \ge\ g+\frac{\ell^2 m^2}{800\,D_{\ell,m}(K)}.$$
(b) Consequently, $\chi(\Psi\otimes W_m^{\otimes\ell})\ge2\chi(\Psi)$ whenever $\chi(\Psi)\le(\ell m)^{4/3}\,2^{-15\sqrt{\log_2(2\ell m)}}$.

## Description

Metadata/terminology correction of [[S40446]] (the mathematical Statement and proof are identical and verified in full in `04-referee-02.md` §2.6): replaces the inaccurate phrase "refuting [[S38471]]" in the title and Description of [[S40446]] with "excluding the stagnating profile of [[S38471]] / bypassing barrier [[S38471]]". [[S38471]] is a true arithmetic theorem showing that the stagnating profile $r^*_j(m)$ satisfies axioms (P2)--(P8); this theorem proves a new multi-block inequality outside (P2)--(P8) that $r^*_j(m)$ violates once $\ell=\lceil m^\theta\rceil$ with $\frac34\kappa<\theta<\frac32\kappa$, thereby ruling out $r^*$ as a model for $\chi(W_m^{\otimes j})$ without refuting [[S38471]].

Simultaneous multi-block upgrade of the summed descent [[S38296]], improving the additive increment from $\Omega(\ell m^2/D)$ to $\Omega(\ell^2 m^2/D)$ and the doubling threshold from $(\ell m^2)^{2/3-o(1)}=\ell^{2/3}m^{4/3-o(1)}$ to $(\ell m)^{4/3-o(1)}=\ell^{4/3}m^{4/3-o(1)}$ down to $m=3$ and $\ell=2$. Shrinks the open window of TG$''$ ([[S38297]]) for $\theta>0$ to $[m^{4/3+4\theta/3-o(1)},m^{2+\epsilon})$. NORM-BASED through [[S40522]] ([[S40445]]) / [[S36820]] / [[S2303]].

## Evidence

`attacks/round62-dicke-beyond-32-25/02-direct-dicke-pg-and-layer2.md`, Section 1.6 (Lemma 1.7, Theorem 1.8); referee verification and metadata fix in `attacks/round62-dicke-beyond-32-25/04-referee-02.md`, Section 2.6.

## History

- 2026-11-25 created in round 62 by referee 04, superseding [[S40446]] (fixed inaccurate "refuting S38471" wording in title/Description to "bypassing S38471 / excluding the stagnating profile of S38471"; Statement unchanged).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
