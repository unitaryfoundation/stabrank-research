---
id: S35780
aliases: [S35780]
kind: proposition
title: cap of the layer-2 inequality system - K0 copies of Even, one half and O(log n) separating flats Ev(P) satisfy every support-level inequality including the face lemma
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round54-second-layer
uses: [S0001, S0004, S2303, S35500, S35502, S35611, S35660, S32863, S33091]
assumes: []
concludes: []
related: [S35505, S35613, S35662, S32860, S32867, S1125, S35781, S35782]
proofs: [attacks/round54-second-layer/01-inequality-system.md]
referees: [attacks/round54-second-layer/08-referee-01.md]
superseded_by:
tags: [Dicke, second-layer, barrier, cap, uncertainty, faces, NORM-BASED]
lean:
statement_sha: 7021fd62a2bd0e68
---

## Statement

Let $n$ be large, $R=\lceil192\ln n\rceil$, and $P_1,\dots,P_R\subseteq[n]$ with $\frac n4\le|P_t|\le\frac{3n}4$ and $\#\{t:\tau\subseteq P_t,\ a\notin P_t\}\ge R/16$ for every 2-set $\tau$ and every $a\notin\tau$ (such sets exist). Put $\mathrm{Ev}(P)=\{x:|x|\text{ even},\ \mathrm{supp}\,x\subseteq P\}$, $H_1=\{x:|x|\text{ even},\ x_1=1\}$, and let $K_0\ge\lfloor n/2\rfloor+1$. The configuration $\Sigma^\flat$ of $K_0$ pairwise non-proportional stabilizer states with support $\mathrm{Even}$, the states $\mathbf 1_{\mathrm{Ev}(P_t)}$ ($t\le R$) and $\mathbf 1_{H_1}$, with each flat in the role of a support, satisfies: every restriction inequality $\#\{t:A_t\cap L\ne\emptyset\}\ge\beta$ for flats $L$ meeting $\mathrm{Even}$ and input bounds $\beta\le K_0$ (in particular the block dimension reach of [[S35500]] at $k=2$); both layer-2 junk budgets; the layer-2 group and vertex bounds; the face lemma [[S35611]](a),(b),(c) transferred to layer 2, at every pair $\tau$, every flat $W$ with $\mathbf 1_\tau\in W\subseteq\{x_\tau=11\}\cap\mathrm{Even}$ and every split, with every face a single point; [[S35660]](i)-(iv) in support-level form and at $W=\mathrm{Even}$ under linear independence; [[S32863]]; and, for generic phases, [[S33091]].

## Description

The layer-2 analogue of the caps [[S35505]], [[S35613]], [[S35662]], with $\lfloor n/2\rfloor+2+\lceil192\ln n\rceil$ terms: an argument built from these inequalities and restriction values at most $\lfloor n/2\rfloor+1$ cannot prove R2 ([[S32867]]) or $\chi(D^n_2)/n\to\infty$. Mechanism: the face lemma bites only on faces, and the $O(\log n)$ co-covering flats $\mathrm{Ev}(P_t)$ cut every face to a point; on any flat $W$ through the pair they meet $W$ in total codimension $\ge\dim W\cdot R/16$, so the S2303 expansion costs $s\ge2^{\dim W/16}$ phases, and $12\cdot2^{m/32}\sqrt{1+m/16}\ge m$ for all $m$. The same separating family improves the layer-3 cap of [[S35613]] from $O(n\log n)$ extra staircase flats to $O(\log n)$ flats $\mathrm{Od}(P_t)$ (fraction $1/32$, $R=\lceil512\ln n\rceil$). The configuration is killed by the dichotomy-restriction inequality [[S35781]], which uses the exact vanishing of the full terms on $\mathrm{Even}\cap\{x_1=0\}$; the cap for the system with it is [[S35782]].

## Evidence

`attacks/round54-second-layer/01-inequality-system.md`, Section 1.3 (Lemma 1.2, Proposition 1.3, Corollary 1.4, Remark on layer 3).

## History

- 2026-11-22 created in round 54 by line 01.
- 2026-11-23 adopted into the ledger from round 54 (`attacks/round54-second-layer/`); refereed by attacks/round54-second-layer/08-referee-01.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
