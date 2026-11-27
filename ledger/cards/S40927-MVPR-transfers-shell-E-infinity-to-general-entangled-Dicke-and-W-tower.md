---
id: S40927
aliases: [S40927]
kind: theorem
title: MVPR(alpha) transfers shell-E_infinity to general entangled W-towers and Dicke states, beating 32/25 and 4/3 up to n^alpha (NORM-BASED in c)
status: refereed
priority: archived
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S0004, S0030, S0314, S3796, S37385, S38018, S40920]
assumes: []
concludes: []
related: [S0023, S0622, S37700, S37820, S40680, S40681, S40682, S40689, S40926]
proofs: [attacks/round62-dicke-beyond-32-25/14-entangled-shell-E-infinity.md]
referees: [attacks/round62-dicke-beyond-32-25/18-referee-14.md]
superseded_by:
tags: [W-state, W-tower, Dicke, third-layer, entangled-terms, reduction, NORM-BASED, round62]
lean:
statement_sha: 861bf339435abafc
---

## Statement

Suppose Conjecture `MVPR(\alpha)` ([[S40926]]) holds for some $\alpha>\frac43$ with constants $c>0$ and $C\ge 0$. Then:
- (a) (General entangled product-step bound, non-NORM-BASED.) There exists $c_1=c_1(\alpha,c,C)\in(0,\frac12]$ such that for all integers $a\ge 1$ and every nonzero vector $\Phi$ on a disjoint finite qubit set $R$ with $g:=\chi(\Phi)$,
  $$\chi(W_a\otimes\Phi)\ \ge\ c_1\,\frac{\big(a g^2\big)^{\frac{\alpha}{2\alpha+1}}}{\big(\log_2(2a)\big)^{\frac{C}{2\alpha+1}}}.$$
- (b) (General $W$-tower and Dicke states shatter $4/3$ and reach $n^\alpha$, non-NORM-BASED.) For every integer $k\ge 1$, every $m\ge 1$, and every $n\ge k$, putting $e_k(\alpha):=\alpha-(\alpha-1)\left(\frac{2\alpha}{2\alpha+1}\right)^{k-1}\to\alpha$ and $C_k:=C\left(1-\left(\frac{2\alpha}{2\alpha+1}\right)^{k-1}\right)\le C$,
  $$\chi\big(W_m^{\otimes k}\big)\ \ge\ c_1^{2\alpha+1}\,\frac{m^{e_k(\alpha)}}{\big(\log_2(2m)\big)^{C_k}},\qquad \chi\big(D^n_k\big)\ \ge\ c_1^{2\alpha+1}\,\frac{(n/(2k))^{e_k(\alpha)}}{\big(\log_2(2n)\big)^{C_k}}.$$
  In particular, $\chi(D^n_k)$ strictly beats $n^{4/3}$ at constant $k=O_\alpha(1)$ for every $\alpha>\frac43$; at $\alpha=2$ it achieves $e_k(2)=2-(4/5)^{k-1}\to 2$; and if $\alpha>2$, taking $k=\lceil 1+\frac{\ln((\alpha-1)/(\alpha-2-\epsilon))}{\ln((2\alpha+1)/(2\alpha))}\rceil$ ($\epsilon\in(0,\alpha-2)$) establishes [[S0622]] and (via [[S38018]]) [[S0023]].
- (c) (Layer-3 combination with [[S37385]], NORM-BASED.) For every $m\ge 1$ and $n\ge 3$,
  $$\chi\big(W_m^{\otimes 3}\big)\ \ge\ m^{\frac{17\alpha}{5(2\alpha+1)}}\,2^{-O_{\alpha,c,C}(\sqrt{\log_2(2m)})},\qquad \chi\big(D^n_3\big)\ \ge\ n^{\frac{17\alpha}{5(2\alpha+1)}}\,2^{-O_{\alpha,c,C}(\sqrt{\log_2(2n)})},$$
  strictly beating [[S37820]] ($n^{32/25}$) for every $\alpha>\frac{32}{21}$, beating $n^{4/3}$ already at layer 3 for every $\alpha>\frac{20}{11}$, and reaching $n^{34/25-o(1)}$ at $\alpha=2$.

## Description

Exact general-entanglement transfer of the Robust Shell-$E_\infty$ engine ([[S40680]], [[S40681]]). Given an optimal decomposition $T$ of $W_a\otimes\Phi$ projected onto $O_A\times\mathbb F_2^R$, the dimension-shell pigeonhole ($L=\lceil 4K/g\rceil$, $D_{\max}=\lfloor ag/(4K)\rfloor-1$) produces a light middle shell $M_{r^*}$ ($r=|M_{r^*}|\le\lfloor g/4\rfloor$) and a light weight-$1$ coordinate $u\in A$ ($|X_u|\le\lfloor g/4\rfloor$). A random $w$-flat $F=e_u+V_F\subseteq\Gamma_u$ collapses $M_{\mathrm{thin}}$ to $\{e_u\}$, leaving $\delta_{e_u}\otimes\Psi=\sum_{s\in M_{r^*}}c_s s|_{F\times\mathbb F_2^R}+\sum_{t\in S_F}c_t t|_{F\times\mathbb F_2^R}$ with $\chi(\Psi)\ge g-\lfloor g/4\rfloor\ge\frac34 g\ge 2r+1$ (for $g>16$) and $\dim(P_t\cap F)\ge d\ge\frac{ag^2}{27K^2}$ for all $t\in S_F$. Applying `MVPR(\alpha)` gives $K\ge|S_F|\ge c\,d^\alpha/(\log_2(2d))^C$, yielding (a) with fixed point $a^\alpha$! (Running the identical proof with the unconditional $\alpha=\frac43$ bound [[S40920]](b) yields the R5-free general-entanglement bound $\chi(W_a\otimes\Phi)\ge(ag^2)^{4/11}2^{-O(\sqrt{\log_2(2a)})}$.)

Because [[S40926]] is parameterized by $\alpha>\frac43$ and only $\alpha>2$ concludes [[S0622]]/[[S0023]], `assumes`/`concludes` are left empty and [[S40926]], [[S0622]], [[S0023]] are linked in `related` (matching the convention of [[S40682]]). Clauses (a)–(b) are purely non-NORM-BASED reductions; clause (c) is NORM-BASED through [[S37385]].

## Evidence

- `attacks/round62-dicke-beyond-32-25/14-entangled-shell-E-infinity.md`, Section 2 (Theorem 2.1).

## History

- 2026-11-25 created in round 62 by line 14 (wave 3).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
