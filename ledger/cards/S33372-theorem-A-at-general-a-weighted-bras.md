---
id: S33372
aliases: [S33372]
kind: theorem
title: Theorem A at general a - weighted L-bras charge each term 1/(2^(j+1)+1) times the part of W_a outside its L-range; class bounds and the no-maximal-term constant 1/(a(2^(a-1)+1))
status: refereed
priority: archived
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0001, S0004, S0032, S0316, S0326, S0373, S33370, S33371]
related: [S32800, S32830, S32920, S32941, S0339, S0338, S33373]
proofs: [attacks/round52-first-rungs/18-theorem-A-general-a.md]
referees: [attacks/round52-first-rungs/26-referee-18.md]
superseded_by:
tags: [W-state, lower-bound, structure, entangled-terms]
lean:
statement_sha: e61f2287b688d1ea
---

## Statement

Let $a\ge3$, $L$ a set of $a$ qubits with $Z_L=\prod_{i\in L}Z_i$, $\mathcal O_a$ the $(-1)$-eigenspace of $Z_L$, $\phi\ne0$ a vector on further qubits $R$, and $T$ a decomposition of $W_a\otimes\phi$ into stabilizer states $s$ with $Z_Ls=-s$. For $s\in T$ let $V_s\subseteq\mathcal O_a$ be the range of its reduced state on $L$, of dimension $2^{j_s}$. Then
$$\sum_{s\in T}\frac1{2^{j_s+1}+1}\Bigl(1-\frac{\|\Pi_{V_s}W_a\|^2}{a}\Bigr)\le|T|-\chi(\phi).$$
Consequently, with $t_{>j}$ the number of $s$ with $j_s>j$ and $\kappa_j(a)=\frac1{2^{j+1}+1}\bigl(1-\frac1a\min(\frac94 2^j,a-1)\bigr)$ for $0\le j\le a-2$, $a\ge4$: $|T|-\chi(\phi)\ge\kappa_j(a)(|T|-t_{>j})$. In particular, if all $s$ are products across $L\mid R$ then $|T|\ge\frac{3}{2+9/(4a)}\chi(\phi)$, and for $a\ge4$ at most $a(2^{a-1}+1)(|T|-\chi(\phi))$ terms have $j_s<a-1$.

## Description

Route file Sections 1.4 and 1.7. Contract $L$ with a stabilizer bra $\beta$ drawn with probability proportional to $|\langle\beta|W_a\rangle|^2$; each contraction kills at most $|T|-\chi(\phi)$ terms, and by [[S33371]] (b) the kill probability of a term is exactly the displayed weight. Lemma 3: $\|\Pi_VW_a\|^2\le\frac94\dim V$ by $F(W_a)=\frac9{4a}$ ([[S0032]], a fidelity input), and $\le a-1$ for $V\ne\mathcal O_a$, $a\ge4$ (the largest $\langle W_a|g|W_a\rangle$ over Paulis $g\notin\pm\langle Z_L\rangle$ is $a-2$). The same argument with any measure on the bras of [[S33370]] gives $\sum_s\mu\{\beta\perp V_s\}\le|T|-\chi(\phi)$; line 01's [[S32800]] is the uniform measure at $a=3$ (better there: $\frac5{56}$ against $\frac1{30}$), line 02's row count is the uniform measure on $\{|e_i\rangle\}$. For $\phi=W_b$: $|T|\ge\lceil b/2\rceil+\frac{\lceil b/2\rceil-|T_{\max}|}{a(2^{a-1}+1)}$, against $\frac1{a-1+(2^{a-1}-1)2^a}$ in [[S32830]] ($\frac1{36}$ vs $\frac1{115}$ at $a=4$, $\frac1{85}$ vs $\frac1{484}$ at $a=5$), valid for every $\phi$. The constants are asymptotically optimal for the method ([[S33373]]): $\kappa_j(a)\to\frac1{2^{j+1}+1}$. They cannot grow with $a$, so no class-quadratic bound towards [[S0339]] comes from here.

## Evidence

`attacks/round52-first-rungs/18-theorem-A-general-a.md`, Sections 1.4, 1.7, 1.8 (table of $\kappa_j(a)$ at $a=3,4,5$).

## History

- 2026-11-21 created in round 52 (wave 2b) by line 18.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/26-referee-18.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
