---
id: S3845
aliases: [S3845]
kind: lemma
title: Kraft density of low-dimension m-cell parity hulls inside a high (m-1)-flat
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S2940, S2943]
assumes: []
concludes: []
related: [S2947, S2949, S2803]
proofs: [attacks/round31-argon/33-zero-crosstalk-4cell-extension-k5-k7.md#thm-53]
referees: [attacks/round36-referee/referee-N88.md]
superseded_by:
tags: [kraft-subcriticality, parity-hull, successor]
lean:
statement_sha: 856d70f2e33ee306
---

## Statement

In the setting of `S2940`, put $M_{\mathrm{deep}}:=|H_{\mathrm{deep}}|$, let $m\ge3$, $t\ge0$, and let $S\in\binom{H_{\mathrm{deep}}}{m-1}$ have $\dim A_S\ge t+c+1$ for an integer $c\ge0$. Then
$$\sum_{l\in H_{\mathrm{deep}}\setminus S}\ \sum_{\substack{a\in W_{S\cup\{l\}},\ \Omega_{S\cup\{l\},a}^\circ\ne\emptyset\\\dim F_*(S\cup\{l\},a)\le t}}\frac{|F_*(S\cup\{l\},a)|}{|A_S|}\le2^{m-1}M_{\mathrm{deep}}\,2^{-(c+1)}.$$
At $m=4$ the factor $2^{m-1}=8$ may be replaced by $4$ on the part of the sum over those $l$ for which $S\cup\{l\}$ has top depth $\ge e_{\mathrm{sh}}+3$ or is not of Type $(4)$ in the sense of `S2943`(1).

## Description

The true form of clause 3 of S2947, and clause 2 of S2949 (Correct there; R08). S2947(3) used the cap $|W_T^{\mathrm{act}}|\le4$ of `S2943`(2) with no depth hypothesis, and the cap needs one. R08's counterexample has $e_1=e_{\mathrm{sh}}+1$, $M_{\mathrm{deep}}=8$, $c_*=7$ and Kraft sum $5/64>1/16$. So the bound $1/16$ of the root becomes $1/8$ at $c=c_*+1$, $c_*\ge\lceil\log_2M_{\mathrm{deep}}\rceil+4$, unless the cap applies. Types $(2+2)$, $(2+1+1)$ have $e_1\ge e_{\mathrm{sh}}+2$ automatically, so only a shallow Type $(4)$ cell needs the factor $8$.

Proof: each hull lies in $A_S$ and has at most $2^t$ points against $|A_S|\ge2^{t+c+1}$. There are at most $M_{\mathrm{deep}}$ choices of $l$ and at most $|W_{S\cup\{l\}}|=2^{m-1}$ fibres for each.

## Evidence

Route 33 Theorem 5.3(2) and Theorem 5.1(3); `attacks/round35-repair/referee-R08.md`, sections S2947, S2949.

## History

- 2026-10-30 created in round 35 by agent W2-D as successor of clause 3 of S2947 and clause 2 of S2949.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N88.md`): Minor. Main bound is a term count. The $m=4$ factor 4 needs S2943(2), stated for normalized phases; normalization moves only $\kappa_l$, not $\lambda_l$, so $A_{T,a}$ and the fibres are unchanged. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
