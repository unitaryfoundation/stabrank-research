---
id: S1064
aliases: [S1064]
kind: lemma
title: real targets - conjugate rank-attaining spans have equal e_min; a real decomposition with at most 2M terms and depth at most e+2 always exists
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round29-depth
uses: [S0001, S0100]
related: [S0763, S0764, S0925, S0726]
proofs: [attacks/round29-depth/23-zero-one-shallow.md]
referees: [attacks/round29-depth/30-referee-23.md]
superseded_by:
tags: [real, 2-adic, exchange, 0/1-target, round29]
lean:
statement_sha: 28c262b8e4545375
---

## Statement

Let $t\in\mathbb Q(i)^{2^n}$ be real-valued. (1) If $V$ is a rank-attaining span of $t$, so is its complex conjugate $\bar V$, and $e^{\min}(\bar V,t)=e^{\min}(V,t)$. (2) If $t=\sum_{l\le M}b_ls_l$ with stabilizer states $s_l$ and $\min_lv(b_l)=-e$, then $t$ is a combination of at most $2M$ real-valued stabilizer states (phases in $\{\pm1\}$) with coefficients of valuation $\ge-e-2$.

## Description

(1) Conjugation is a ring automorphism of $R$ with $v(\bar z)=v(z)$ ($\bar\varpi=-i\varpi$); it maps $\Sigma(V)$ onto $\Sigma(\bar V)$, $L_V$ onto $L_{\bar V}$ and $L_S(V)$ onto $L_S(\bar V)$, and fixes $t$. (2) Write $s_l=c_l\,i^{\ell_l}(-1)^{q_l}\mathbf 1_{A_l}$ with $\ell_l$ affine mod $2$; then $t=\mathrm{Re}\,t=\sum_l\big(\mathrm{Re}(b_lc_l)(-1)^{q_l}\mathbf 1_{A_l\cap\{\ell_l=0\}}-\mathrm{Im}(b_lc_l)(-1)^{q_l}\mathbf 1_{A_l\cap\{\ell_l=1\}}\big)$ and $v(\mathrm{Re}\,z),v(\mathrm{Im}\,z)\ge v(z)-2$. In fact more holds: $R=\mathbb Z_{(2)}+i\mathbb Z_{(2)}$ and $\varpi^kR\subseteq2^{\lfloor k/2\rfloor}R$, so $v(\mathrm{Re}\,z),v(\mathrm{Im}\,z)\ge2\lfloor v(z)/2\rfloor\ge v(z)-1$, and the real decomposition has depth $\le2\lceil e/2\rceil$ (no loss for even $e$; the termwise loss $1$ occurs for $t=(1,1)=bs+\bar b\bar s$, $s=(1,i)$, $b=(1-i)/2$). Recorded for mechanism (C) of round 29 route 23: realness costs at most a factor $2$ in rank and $2$ in depth, which is why it does not help [[S0925]] (the real decomposition is not rank-attaining, and the real-piece results [[S0763]], [[S0764]] need independent real bases). Whether every $0/1$ target has a real rank-attaining decomposition is open; all route 06 witnesses are real ([[S0726]]).

## Evidence

- `attacks/round29-depth/23-zero-one-shallow.md` Section 3 (C).

## History

- 2026-10-10 created in round 29 by route 23.
- 2026-10-10 refereed Correct after fixes by round 29 route 30 (`attacks/round29-depth/30-referee-23.md` Section 5): (1) and the factor $2$ in (2) re-derived (normal form $c\,i^{\ell}(-1)^q\mathbf 1_A$ checked); the $+2$ is correct but not sharp, the depth loss is at most $1$ and zero for even $e$ (added to the Description; Statement unchanged). Note for the build: S0763, S0764 in `related` and the Description are not yet in the ledger. Status set to refereed.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
