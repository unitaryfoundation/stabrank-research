---
id: S40922
aliases: [S40922]
kind: theorem
title: average-Schmidt-rank shell-E_infinity lower bound for W_a tensor Phi with exponent -3/5 on average Schmidt rank (NORM-BASED)
status: refereed
priority: archived
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S0004, S0030, S33590, S37385, S39561, S40484, S40921]
assumes: []
concludes: []
related: [S33375, S37820, S40680, S40681, S40689, S40923]
proofs: [attacks/round62-dicke-beyond-32-25/14-entangled-shell-E-infinity.md]
referees: [attacks/round62-dicke-beyond-32-25/18-referee-14.md]
superseded_by:
tags: [W-state, bounded-schmidt-rank, average-schmidt-rank, lower-bound, polynomial, third-layer, NORM-BASED, round62]
lean:
statement_sha: a7ae2b72fceb5632
---

## Statement

Let $a\ge 1$ be an integer, $\Phi$ a nonzero vector on a disjoint finite qubit set $R$ with $g:=\chi(\Phi)$, and $W_a\otimes\Phi=\sum_{t\in T}c_t\,t$ any decomposition of size $K:=|T|$ into stabilizer states on $A\cup R$ ($|A|=a$) with average Schmidt rank $\bar S:=\frac{1}{K}\sum_{t\in T}\mathrm{SR}_{A|R}(t)\ge 1$ across $A\mid R$, where $\mathrm{SR}_{A|R}(t):=\mathrm{rank}(\mathrm{Tr}_R(|t\rangle\langle t|))$. Then
$$K\ \ge\ \frac{1}{32}\,\bar S^{-3/5}\,\frac{a^{2/5}\,g^{4/5}}{(\log_2(2a))^{1/5}}.$$
Moreover, if every $t\in T$ satisfies $P_t:=\pi_A(\mathrm{supp}\,t)\subseteq O_A$, setting $D_{\max}:=\lfloor\frac{ag}{4K}\rfloor-1$, $s_{\mathrm{low}}:=\max\!\big(1,\,\frac{1}{K}\sum_{1\le\dim P_t\le D_{\max}}\mathrm{SR}_{A|R}(t)\big)$, and $s_{\mathrm{tot}}:=\max\!\big(1,\,\frac{1}{K}\sum_{\dim P_t\ge 1}\min(\lfloor g/4\rfloor+1,\,\mathrm{SR}_{A|R}(t))\big)$,
$$K\ \ge\ \frac{1}{32}\,\frac{a^{2/5}\,g^{4/5}}{\big(s_{\mathrm{low}}^2\,s_{\mathrm{tot}}\,\log_2(2a)\big)^{1/5}}.$$
In particular:
- (a) Every decomposition $T$ of $W_m\otimes W_m$ ($m\ge 1$) with average Schmidt rank $\bar S$ across $A\mid B$ satisfies $|T|\ge\frac{1}{64}\bar S^{-3/5}m^{6/5}/(\log_2(2m))^{1/5}$.
- (b) Every decomposition $T$ of $W_m^{\otimes 3}$ ($m\ge 1$) with average Schmidt rank $\bar S$ across $A\mid(BC)$ satisfies $|T|\ge\bar S^{-3/5}m^{34/25}2^{-O(\sqrt{\log m})}$.

## Description

Strictly strengthens [[S40681]](a)–(b) in two ways: (1) replaces the worst-case Schmidt-rank hypothesis $\max_{t\in T}\mathrm{SR}_{A|R}(t)\le 2^j$ by the average Schmidt rank $\bar S$ (allowing maximally entangled terms of Schmidt rank $2^a$ as long as the average stays controlled); and (2) improves the entanglement loss exponent from $2^{-j}$ to $\bar S^{-3/5}$ (nearly doubling the entanglement range at layer 2 from $m^{1/5}$ to $m^{1/3}/\log^{1/3}m$, and at layer 3 from $m^{2/25}$ to $m^{2/15-o(1)}$ for beating $m^{32/25}$ and from $m^{2/75}$ to $m^{2/45-o(1)}$ for beating $m^{4/3}$).

Proof idea: applying $\Pi_{O_A}\otimes I_R$ does not increase $\mathrm{SR}_{A|R}(t)$. Weight-$1$ averaging for thin terms needs zero Schmidt-rank expansion ($|X_u|\le\lfloor g/4\rfloor$ moves to the LHS directly on the random $w$-flat $F$, as in [[S40689]]). Partitioning $(0,D_{\max}]$ into $L=\lceil 4s_{\mathrm{low}}K/g\rceil$ shells finds a middle shell $M_{r^*}$ with total Schmidt rank $R_{\mathrm{mid}}=\sum_{t\in M_{r^*}}\mathrm{SR}_{A|R}(t)\le\lfloor g/4\rfloor<\frac34 g\le\chi(\Psi)$, with shell width $\Delta\gtrsim\frac{ag^2}{26 s_{\mathrm{low}}K^2}$ (in which $s_{\mathrm{low}}$ cancels identically in the lower bound $\Delta\gtrsim a^{1/2}\sqrt{\log a}$). Applying [[S40921]](c) and [[S40484]](b) gives $s_{\mathrm{tot}}K\ge d^2/(32\log_2(2d))\gtrsim a^2 g^4/(23328\,s_{\mathrm{low}}^2 K^4\log_2(2a))$, yielding $K^5\ge a^2 g^4/(23328\,s_{\mathrm{low}}^2 s_{\mathrm{tot}}\log_2(2a))$ with the same constant $\frac{1}{32}$ as [[S40680]]. NORM-BASED via [[S40484]](b) (and [[S37385]] in (b)).

## Evidence

- `attacks/round62-dicke-beyond-32-25/14-entangled-shell-E-infinity.md`, Section 1.2 (Theorem 1.3).

## History

- 2026-11-25 created in round 62 by line 14 (wave 3).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
