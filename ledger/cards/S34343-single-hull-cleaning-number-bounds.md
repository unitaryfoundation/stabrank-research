---
id: S34343
aliases: [S34343]
kind: theorem
title: the single-hull cleaning number - mu - 2 <= rho(mu) <= mu ceil(log_2 mu), rho(3), rho(4), rho(5) = 1, 2, 4 for every phase graph
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S33564, S34342]
assumes: []
concludes: []
related: [S34344, S34345]
proofs: [attacks/round52-first-rungs/55-hw2-matchings.md]
referees: [attacks/round52-first-rungs/61-referee-55.md]
superseded_by:
tags: [restricted-class, junk, cleaning, flats, small-values]
lean:
statement_sha: d85fbabbdd14c1c7
---

## Statement

With $\rho(\mu,G)$ as in [[S34342]] and $\bar\rho(\mu)=\max_G\rho(\mu,G)$: (a) $\rho(\mu+1,G)\ge\rho(\mu,G-(\mu+1))$, so $\rho$ and $\bar\rho$ are non-decreasing; (b) $\rho(\mu,G)\ge\mu-2$ for $\mu\ge2$; (c) $\rho(1,G)=\rho(2,G)=0$, $\rho(3,G)=1$, $\rho(4,G)=2$, $\rho(5,G)=4$ for every $G$; (d) $\bar\rho(\nu_1+\nu_2)\le\bar\rho(\nu_1)+\bar\rho(\nu_2)+\nu_1+\nu_2-2$, hence $\bar\rho(\mu)\le\mu\lceil\log_2\mu\rceil$; (e) the least number $\kappa(\mu)$ of flats avoiding the weight-1 vectors whose union contains $J_\mu$ satisfies $\mu-2\le\kappa(\mu)\le\rho(\mu,G)$ and $\kappa(\mu)\le\lceil\mu\ln2/\ln\frac97\rceil$.

## Description

WLOG cleaners lie in the odd vectors $O_\mu$ (project with $\frac12(1-Z^{\mathbf 1})$). (a) restrict to $y_{\mu+1}=0$. (b) Lemma J ([[S33564]]) on the window $\{y\in O_\mu:y_a=1\}$, where only $\phi_G$ covers $e_a$. (c) A flat in $O_\mu$ avoiding all units has codimension $\ge2$ in $O_\mu$ (the units affinely span $O_\mu$), so at most $2^{\mu-3}$ points; at $\mu=5$ three cleaners would be three 2-flats sharing exactly one point $x$, and the cross-ratio of a stabilizer state on a 2-flat ($v(a)v(a+b+c)=\pm v(b)v(c)$) forces both to be $\pm\phi_G(x)$ there, so their sum is never $\phi_G(x)$; four flats $\{123,124,125,12345\}$, $\{135,145,235,245\}$, $\{134,234\}$, $\{345\}$ partition $J_5$. (d) $J_\mu=[O_L\times(E_R\setminus0)]\sqcup[J_L\times0]\sqcup[(E_L\setminus0)\times O_R]\sqcup[0\times J_R]$, with Jamison chains partitioning $E_R\setminus0$, $E_L\setminus0$. (e) random 3-partition flats $\{y:|y\cap X|,|y\cap Y|,|y\cap Z|\text{ odd}\}$ contain a fixed point of $J_\mu$ of weight $w$ with probability $\frac14(1-3^{1-w})\ge\frac29$. These flats avoid all units and hold up to $\frac29$ of the weight-3 points; they are why counting cannot separate $\rho$ from $\mu$, and $\rho(5)=4>\mu-2$ is an exact-cancellation effect. Whether $\rho(\mu)-2\mu\to\infty$ is [[S34345]].

## Evidence

`attacks/round52-first-rungs/55-hw2-matchings.md`, Section 1.4 (Lemma 1.4 and the covering remark).

## History

- 2026-11-22 created in round 52 by line 55.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/61-referee-55.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
