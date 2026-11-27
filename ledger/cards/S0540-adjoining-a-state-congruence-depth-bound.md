---
id: S0540
aliases: [S0540]
kind: lemma
title: adjoining a stabilizer state - a_max(V + Q(i)s) <= a_max(V) + k_0(V,s), the congruence depth of s against L_V
status: refereed
priority: archived
date: 2026-10-06
round: attacks/round28-amax
uses: [S0100, S4180]
assumes: []
concludes: []
related: [S0422, S0392, S0426, S0541, S0701, S0703]
proofs: [attacks/round28-amax/01-adversary.md#lemma-31]
referees: [attacks/round29-depth/17-referee-r28-01.md]
superseded_by:
tags: [exchange-depth, lattice, a-max, round28]
lean:
statement_sha: 04d0f7376edb1a83
---

## Statement

Let $V\subseteq\mathbb Q(i)^{2^n}$ be stabilizer-spanned, $s$ a stabilizer state with $s\notin V$, $V'=V+\mathbb Q(i)s$, and
$$k_0(V,s)=\max\{k\ge0:\ s\in L_V+\varpi^kR^{2^n}\}$$
(finite, since $L_V$ is saturated in $R^{2^n}$). Then $L_{V'}\subseteq\varpi^{-k_0}(L_V\oplus Rs)$, $L_S(V')\supseteq L_S(V)\oplus Rs$, and
$$a_{\max}(V')\ \le\ a_{\max}(V)+k_0(V,s).$$

## Description

Every $(M+1)$-dimensional stabilizer span is $V+\mathbb Q(i)s$ for an $M$-dimensional sub-span $V$ and a basis ray $s$, so the growth of $A(M)$ ([[S0392]]) is governed by the congruence depth $k_0$: how far $s$ agrees $\varpi$-adically with an integral vector of $V$. Proof: for $t'=t+cs\in L_{V'}$ with $v(c)=-k<0$, $\varpi^kt\in L_V$ and $s\equiv-u^{-1}\varpi^kt\pmod{\varpi^k}$ with $u=\varpi^kc$ a unit, so $k\le k_0$; then $L_{V'}/L_S(V')$ is a quotient of a submodule of $\varpi^{-k_0}(L_V\oplus Rs)/(L_S(V)\oplus Rs)$, killed by $\varpi^{k_0+a_{\max}(V)}$. Sharp on the sieve step ($V=\mathbb Q(i)\mathbf 1_{\mathrm{odd}}$, $s=(-1)^{e_2}\mathbf 1_{\mathrm{odd}}\equiv\mathbf 1_{\mathrm{odd}}\pmod2$, $k_0=2$, $a_{\max}=2$) and on the rigid pair $V_1$ ($k_0=1$). Companion: [[S0541]] bounds $k_0$ by $2$ unless $s$ is constant on the atoms of $V$.

## Evidence

- Proof: `attacks/round28-amax/01-adversary.md`, Lemma 3.1 (round 28 route 01).

## History

- 2026-10-06 created in round 28 by route 01 (adversary).
- 2026-10-10 refereed Correct by round 29 route 17 (`attacks/round29-depth/17-referee-r28-01.md` Section 2): finiteness of $k_0$ via $R^{2^n}=L_V\oplus C$ (saturation), the inclusion $\varpi^{k_0}L_{V'}\subseteq L_V\oplus Rs$, and the quotient step re-derived; consistent with the refereed glue form [[S0701]], [[S0703]](i) ($\gamma=k_0$). Status set to refereed.
- 2026-10-30 Edge S0103 re-pointed to S4180: only the identity $a_{\max}=\max_te^{\min}$ is cited; see attacks/round36-referee/Y2-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
