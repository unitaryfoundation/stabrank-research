---
id: S38683
aliases: [S38683]
kind: theorem
title: Rigidity profile of a collapse-free span - if every admissible map of full image rank has kernel at most kappa_0 on V, then every basis of V is near-full, entangled and incoherently twisted with Delta replaced by kappa_0, and V has little low-entanglement, product or Pauli-pair content
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round59-bk-star
uses: [S0001, S0004]
assumes: []
concludes: []
related: [S38250, S38251, S38252, S38331, S38332, S38500, S38682, S38684, S38501, S38255, S38256]
proofs: [attacks/round59-bk-star/03-choice-of-decomposition.md]
referees: [attacks/round59-bk-star/06-referee-03.md]
superseded_by:
tags: [W-tower, BK-star, barrier, rigidity, kernel, entanglement, choice-of-decomposition]
lean:
statement_sha: b9f719ebbd9a046d
---

## Statement

Let $m\ge3$, $\Psi\ne0$ on a qubit set $R$, $\Phi=W_m\otimes\Psi$ on $C\cup R$ with $|C|=m$, $g=\chi(\Psi)$, and let $V\ni\Phi$ be spanned by stabilizer states, $K=\dim V$. Let $\kappa_0=\max\dim(V\cap\ker F)$ over linear maps $F$ that send stabilizer states to stabilizer states or $0$ and satisfy $\chi(F\Phi)\ge g$. For a stabilizer state $s$ on $C\cup R$ let $2^{r_s}$ be its Schmidt rank across $C|R$, $n_s=|\{i:\langle e_i|_Cs\ne0\}|$, and $p_s$ the probability that $\langle\sigma|_Cs=0$ for $\sigma$ uniform among stabilizer states on $C$. Then for every basis $T$ of $V$ made of stabilizer states:
1. $\sum_{t\in T}(m-n_t)\le m\kappa_0$;
2. $\kappa_0\ge\frac17\sum_{t\in T}2^{-r_t}-\frac{3K}{7(m-1)}$;
3. $\kappa_0\ge\sum_{t\in T}p_t-\frac{40}mK$;
4. for distinct $j,k\in C$ and every Pauli $Q$ on $R$, at most $5\kappa_0$ terms $t$ have $\langle e_j|_Ct\ne0\ne\langle e_k|_Ct$ and $\langle e_k|_Ct\parallel Q\langle e_j|_Ct$.

Moreover:
5. for $0\le r\le m-1$, the stabilizer states $s\in V$ with $r_s\le r$ span at most $12\cdot2^r(\kappa_0+\frac{40}mK)$ dimensions;
6. for every Clifford $U$ on $C$, $\sum_{x\in\mathbb F_2^m}\dim\big(V\cap(U|x\rangle\otimes\mathbb C^{2^{|R|}})\big)\le\frac3{1-2^{-m}}(\kappa_0+\frac{40}mK)$.

## Description

**Barrier for BK$^*$ ([[S38501]]); the transfer principle.** Always $\kappa_0\le K-g$. A stall ($K<(1+\delta)g$) gives $\kappa_0<\delta g$; a failure of the kernel form of BK$^*$ gives $\kappa_0<\delta'K$ on every optimal span. Items 1–4 are [[S38251]](a),(d), [[S38252]] and Theorem RB [[S38332]] with $\Delta=K-g$ replaced by $\kappa_0$, now for every basis of every such span. So every kill-type structural consequence of a stall in rounds 57–58 describes a BK$^*$ counterexample just as well: near-full, entangled at level $\gtrsim\log_2(K/\kappa_0)$, incoherently twisted, with little low-entanglement stabilizer content (5) and little product content in any frame, even with non-stabilizer $R$-parts (6). Add the Pauli-pair and symmetric-intersection bounds $\le2\kappa_0$, $\le\kappa_0$ from [[S38682]]. What does not transfer is the size bound $|T^{(i)}|<(1+\delta)g$ on slice decompositions ([[S38251]](b), [[S38255]], IR$_m$ [[S38256]]). When growth holds but BK$^*$ fails, contractions of optimal spans are wasteful decompositions of $\Psi$ with $\ge(1-\delta')K$ terms: the wasteful-slice regime.

Proof.
- 1–4: those proofs use $\Delta$ only through $|\{t\in T:Ft=0\}|\le\Delta$ for maps of the kind in the definition of $\kappa_0$: unit bras $\langle e_i|_C$, two-point twisted contractions ([[S38250]]), and stabilizer bras with $\langle\sigma|W_m\rangle\ne0$. Killed basis vectors are independent elements of $V\cap\ker F$. For 1, $|\{t\in T:\langle e_i|_Ct\ne0\}|\ge\dim\langle e_i|_CV\ge K-\kappa_0$; sum over $i$. For 3, the survivors' images span $F(V)$ of dimension $\ge K-\kappa_0$ whenever $\langle\sigma|W_m\rangle\ne0$, and that fails with probability $\le\frac{40}m$ ([[S38331]](iii)); so $\sum_t(1-p_t)\ge(K-\kappa_0)(1-\frac{40}m)$.
- 5: independent $s_1,\dots,s_\rho$ with $r_{s_k}\le r$; killed ones are independent kernel vectors, and $p_s\ge2^{-r_s}/12$ for $r_s\le m-1$ ([[S38331]](ii); products have $p=\frac13(1-2^{-m})$, [[S38500]]). Hence $\rho2^{-r}/12\le\mathbb E\dim(V\cap\ker\langle\sigma|_C)\le\kappa_0+\frac{40}mK$.
- 6: the spaces $V\cap(U|x\rangle\otimes\mathbb C^{2^{|R|}})$ are independent, and each is killed with probability $\frac13(1-2^{-m})$ by Clifford invariance; average the same way.

$T\otimes T$ check (with $\phi=T$ on $C$ in place of $W_m$; no stabilizer bra is orthogonal to $T$, so the $\frac{40}m$ terms vanish, and $\kappa_0=0$). Item 5: both elements of $\Sigma(V)$ are maximally entangled, and the span is rigid by [[S0122]]. Item 6: the only product vectors in $V$ are multiples of $T\otimes T$ and $(|0\rangle-e^{i\pi/4}|1\rangle)^{\otimes2}$, in no stabilizer frame.

## Evidence

`attacks/round59-bk-star/03-choice-of-decomposition.md` §1.4 (Theorem 1.4, transfer principle) and §2.3 (sufficient conditions S1–S4).

## History

- 2026-11-23 created in round 59 by line 03.
- 2026-11-23 adopted into the ledger from round 59 (`attacks/round59-bk-star/`); refereed by attacks/round59-bk-star/06-referee-03.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
