---
id: S33286
aliases: [S33286]
kind: theorem
title: slice counts at layer k - straddle |T| + beta_T(i) >= chi(D^(n-1)_k) + chi(D^(n-1)_(k-1)) and reach sum |N(s)| >= n chi(D^(n-1)_(k-1))
status: refereed
priority: archived
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0004, S0314, S32861]
related: [S0211, S32863, S33287, S33298, S33300]
proofs: [attacks/round52-first-rungs/15-layer-amplification.md]
referees: [attacks/round52-first-rungs/25-referee-15.md]
superseded_by:
tags: [Dicke, layer-k, averaging, slicing, structure]
lean:
statement_sha: 1f0592efb53639f2
---

## Statement

Let $1\le k\le n-1$ and let $T$ be a set of stabilizer states with $\delta_{n,k}=\sum_{|x|=k}|x\rangle\in\operatorname{span}T$. For $s\in T$ with support $A_s$ let $T_\beta(s)=\{i:x_i\equiv\beta\text{ on }A_s\}$, $N(s)=[n]\setminus T_0(s)$ and $B(s)=[n]\setminus(T_0(s)\cup T_1(s))$. For a coordinate $i$ let $\beta_T(i)=|\{s\in T:i\in B(s)\}|$. Then, with $\chi(D^m_0)=1$:
(a) $|T|+\beta_T(i)\ge\chi(D^{n-1}_k)+\chi(D^{n-1}_{k-1})$ for every $i$;
(b) $\sum_{s\in T}|N(s)|\ge n\,\chi(D^{n-1}_{k-1})$, and for $1\le j\le k$, $\sum_{s\in T}N_j(s)\ge\binom nj\chi(D^{n-j}_{k-j})$, where $N_j(s)$ is the number of $j$-sets $J$ with $A_s\cap\{x_J=1\}\ne\emptyset$;
(c) $|T|\ge\chi(D^{n-1}_k)+\chi(D^{n-1}_{k-1})-\frac1n\sum_{s\in T}|B(s)|$.

## Description

Restricting $x_i=\beta$ maps $\delta_{n,k}$ to $\delta_{n-1,k-\beta}$ and kills exactly the terms with $i\in T_{1-\beta}(s)$. So $|T|-|\{s:i\in T_1(s)\}|\ge\chi(D^{n-1}_k)$ and $|T|-|\{s:i\in T_0(s)\}|\ge\chi(D^{n-1}_{k-1})$. Adding gives (a). Summing the second over $i$ gives (b) at $j=1$; for general $j$ restrict $x_J=1$. Averaging (a) gives (c). These are [[S32861]] with restrictions.

Meaning. (a) is Pascal superadditivity up to straddling: terms constant at $x_i$ feed only one slice. So the Pascal deficit $\chi(D^{n-1}_{k-1})-(\chi(D^n_k)-\chi(D^{n-1}_k))$ is at most the straddle number of every coordinate of an optimal $T$. (b) is the multiplicative mechanism: $\chi(D^n_k)\ge n\chi(D^{n-1}_{k-1})/\bar\nu$ for $\bar\nu$ the average reach. It is tight for $W_n$ by pairs. If $\chi(D^n_3)\le\Lambda n$, then for at least half of the $n\le N$ every coordinate of an optimal $T$ is straddled by at least $\chi(D^{n-1}_2)-2\Lambda$ terms, and the average reach is $\ge\frac{n-2}{2\Lambda}$ (route file, Section 1.4). Inputs of [[S33299]] and [[S33301]].

## Evidence

`attacks/round52-first-rungs/15-layer-amplification.md`, Section 1.4 (Lemma 1.4; the card's (a), (b), (c) are (b), (c), (d) there).

## History

- 2026-11-21 created in round 52 by line 15.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/25-referee-15.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
