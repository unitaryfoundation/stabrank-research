---
id: S40681
aliases: [S40681]
kind: theorem
title: product and bounded-Schmidt-rank W-towers beat 4/3 at layer 3 and approach m^2 at constant height (NORM-BASED)
status: refereed
priority: archived
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S0004, S0030, S0301, S33590, S33862, S37385, S40680]
assumes: []
concludes: []
related: [S33375, S33596, S37820, S38296, S38297, S38500, S38724, S40682]
proofs: [attacks/round62-dicke-beyond-32-25/08-attacking-BJ-and-layer2-3-exponents.md]
referees: [attacks/round62-dicke-beyond-32-25/11-referee-08.md]
superseded_by:
tags: [W-state, W-tower, product-class, bounded-schmidt-rank, lower-bound, polynomial, NORM-BASED, round62]
lean:
statement_sha: 20ffe5fec3d76aca
---

## Statement

Let $P_0(a,b)$ be the product stabilizer rank of $W_a\otimes W_b$ ([[S33590]]) and $\chi_{\mathrm{prod}}(W_m^{\otimes J})$ the least number of fully-product stabilizer states $\alpha_1\otimes\cdots\otimes\alpha_J$ spanning $W_m^{\otimes J}$.
- (a) For every integer $m\ge 1$, every nonzero vector $\Phi$ on a disjoint qubit set $R$ with $g=\chi(\Phi)$, every integer $j\ge 0$, and every decomposition $T$ of $W_m\otimes\Phi$ into stabilizer states whose reduced states on the $W_m$ block have rank at most $2^j$,
  $$|T|\ \ge\ 2^{-j}\,\chi^{(g)}(W_m)\ \ge\ \frac{2^{-j}}{32}\,\frac{m^{2/5}\,g^{4/5}}{(\log_2(2m))^{1/5}}.$$
  In particular, $P_0(a,b)\ge\frac{1}{32}\max\big(\frac{a^{2/5}\lceil b/2\rceil^{4/5}}{(\log_2(2a))^{1/5}},\,\frac{b^{2/5}\lceil a/2\rceil^{4/5}}{(\log_2(2b))^{1/5}}\big)$ for all $a,b\ge 1$, and whenever $\chi(\Phi)\le m^{2-\delta}$ ($\delta\in(0,2)$), every $C|R$-product decomposition of $W_m\otimes\Phi$ grows by a polynomial factor $\frac{1}{32}m^{\delta/5}(\log_2(2m))^{-1/5}$ over $\chi(\Phi)$.
- (b) For every $m\ge 1$ and $j\ge 0$, every decomposition of $W_m^{\otimes 3}$ into stabilizer states of Schmidt rank at most $2^j$ across $A|(BC)$ has size at least $2^{-j}\,m^{34/25}\,2^{-O(\sqrt{\log m})}$.
- (c) For every integer $J\ge 1$ and every $m\ge 1$,
  $$\chi_{\mathrm{prod}}\big(W_m^{\otimes J}\big)\ \ge\ 2^{-25}\,\frac{m^{2-(4/5)^{J-1}}}{(\log_2(2m))^{1-(4/5)^{J-1}}}.$$

## Description

Immediate consequences of the Robust Shell-$E_\infty$ bound [[S40680]]:
- Expanding any Schmidt-rank-$\le 2^j$ term across $C|R$ into at most $2^j$ product stabilizer states ([[S33590]]) makes the $C$-factors $g$-robust for $W_m$, yielding (a). At $a=b=m$ this removes the $2^{-O(\sqrt{\log m})}$ loss from [[S37385]] for $P_0(m,m)$ (replacing it by $(\log_2(2m))^{-1/5}$), and for $C|R$-product decompositions of $W_m\otimes\Phi$ (covering every known tower construction: tensor products, code trees, $\mathbb Z_q$-gons, cell constructions of [[S38724]]) it upgrades [[S38724]]'s constant $\frac32$ growth factor to a polynomial factor across the entire regime $g\ll m^2/\sqrt{\log m}$.
- Taking $\Phi=W_m\otimes W_m$ and $g=\gamma(m,m)\ge m^{6/5-o(1)}$ ([[S37385]]) gives (b): $m^{34/25-o(1)}=m^{1.36-o(1)}$, strictly beating both [[S37820]] ($m^{32/25}$) and the $m^{4/3}$ annulus-forcing ceiling.
- Iterating [[S40680]] with $g=\chi_{\mathrm{prod}}(W_m^{\otimes J})$ (valid since every $R$-factor of a fully-product decomposition of $W_m^{\otimes(J+1)}$ is itself a fully-product state) yields (c) with the uniform absolute constant $2^{-25}$, reaching $m^{2-\epsilon}$ at constant height $J=O(\log(1/\epsilon))$. NORM-BASED via [[S40680]].

## Evidence

- `attacks/round62-dicke-beyond-32-25/08-attacking-BJ-and-layer2-3-exponents.md`, Section 1.1 (Theorem 1.2).

## History

- 2026-11-25 created in round 62 by line 08 (wave 2).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
