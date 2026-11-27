---
id: S38605
aliases: [S38605]
kind: theorem
title: Slice-space bounds - under a bra on the block, merges and dependences are bounded by the overlap of the R-slice spaces of the terms, generic merges by grouping; with independent slice spaces the kernel is the kill set, so S38334 extends to kernel dimension
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round59-bk-star
uses: [S0001, S38820, S38331, S38334]
assumes: []
concludes: []
related: [S38330, S38606, S38607, S38609, S38253]
proofs: [attacks/round59-bk-star/01-linear-merge-law.md]
referees: [attacks/round59-bk-star/07-referee-01.md]
superseded_by:
tags: [kernel, merge, barrier, slice-space]
lean:
statement_sha: 232ec2226eabf56a
---

## Statement

Let $C$, $R$ be disjoint qubit sets, $T$ a linearly independent set of stabilizer states on $C\cup R$, $V=\mathrm{span}\,T$. For $t\in T$ let $Y_t\subseteq\mathcal H_R$ be the span of the vectors $(\langle x|_C\otimes I)t$, $x\in\mathbb F_2^C$ (its dimension is $2^{r_t}$, the Schmidt rank of $t$ across $C|R$). For a vector $f$ on $C$ write $\langle f|$ for $\langle f|_C\otimes I_R$ and $\mathrm{Kill}(f)=\{t:\langle f|t=0\}$. Then:
(a) for every partition $\mathcal G$ of $T$, $\dim(V\cap\ker\langle f|)\ge\sum_{G\in\mathcal G}\big(|G|-\dim\sum_{t\in G}Y_t\big)_+$;
(b) $\dim(V\cap\ker\langle f|)-|\mathrm{Kill}(f)|\le\sum_{t\notin\mathrm{Kill}(f)}2^{r_t}-\dim\sum_{t\notin\mathrm{Kill}(f)}Y_t$;
(c) if the sum $\sum_{t\in T}Y_t$ is direct, then $V\cap\ker\langle f|=\mathrm{span}\,\mathrm{Kill}(f)$ for every $f$;
(d) for every probability distribution $\mathcal D$ on stabilizer states of $C$ ($|C|=m$), every $0\le r\le m$ and $K\ge1$ with $|R|\ge r+\lceil\log_2K\rceil$, there are $K$ pairwise orthogonal stabilizer states on $C\cup R$, each with Schmidt rank $2^r$ across $C|R$, whose span $V$ satisfies $\mathbb E_{\sigma\sim\mathcal D}\dim(V\cap\ker\langle\sigma|)<K2^{-r}$.

## Description

Proof. $\langle f|t\in Y_t$. (a) S38604(iii) with $U_G=\mathrm{span}\,G$ and $\dim\langle f|U_G\le\dim\sum_GY_t$. (b) A relation $\sum_{t\notin\mathrm{Kill}}a_t\langle f|t=0$ maps injectively (all $\langle f|t\ne0$) into the kernel of the addition map $\bigoplus Y_t\to\mathcal H_R$; then S38604(ii). (c) is (b). (d) S38334 gives an isotropic $L$ of dimension $m-r$ with $\Pr_{\mathcal D}[S_\sigma\cap L\ne0]<2^{-r}$ (also for $r=0$ and $r=m$); take $t_0$ on $C\cup R_1$ ($|R_1|=r$) with $C$-local group $L$ and $t_k=t_0\otimes|b_k\rangle_{R_2}\otimes|0\rangle$ with distinct strings $b_k$; the slice spaces are orthogonal, so by (c) the kernel is spanned by kills, and all $t_k$ are killed exactly when $t_0$ is, which needs $S_\sigma\cap L\ne0$ (S38331(i)).

Meaning. Merges and dependences under a bra on the block live in the overlap of slice spaces; the generic part (a) holds for every $f$ and is the factor-sharing mechanism of products. (d) extends the sharpness S38334 from kills to kernel dimension, with the same scope: a per-family worst case for bra distributions fixed before $T$, not a decomposition of $W_m\otimes\Psi$; maps acting on $R$ and $T$-dependent bras are not covered. In a stall (S38609(b)) the grouping bound (a) is at most $\Delta$.

## Evidence

`attacks/round59-bk-star/01-linear-merge-law.md` §1.3.

## History

- 2026-11-23 created in round 59 by line 01.
- 2026-11-23 adopted into the ledger from round 59 (`attacks/round59-bk-star/`); refereed by attacks/round59-bk-star/07-referee-01.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
