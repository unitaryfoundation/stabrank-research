---
id: S39941
aliases: [S39941]
kind: definition
title: restricted full-support rank fs_U, isolating families of flats for W_m, traces, window index, W-content kappa, heavy hypergraph
status: stated
priority: normal
date: 2026-11-23
round: attacks/round61-gain
uses: [S0001, S0004]
assumes: []
concludes: []
related: [S39942, S39943, S39944, S39601]
proofs: []
referees: []
superseded_by:
tags: [full-support, W-state, direct-sum, definition, round61]
lean:
statement_sha: 5ee4f5383f1f8b8a
---

## Statement

Phases are $\mathbb Z_4$-quadratic phases on $\mathbb F_2^m$; $e_1,\dots,e_m$ are the units and $W_m=\sum_i\delta_{e_i}$.
1. For $U\subseteq\mathbb F_2^m$ and a function $f$, $\mathrm{fs}_U(f)$ is the least $s$ such that some combination of $s$ phases agrees with $f$ on $U$.
2. An isolating family is $\mathcal F=(F_i)_{i\in S}$, $S\subseteq[m]$, $t=|S|\ge1$, of affine flats with $F_i\cap\{e_1,\dots,e_m\}=\{e_i\}$. Put $U_{\mathcal F}=\bigcup_iF_i$, $D_{\mathcal F}=\max_i\dim F_i$, and the certified gain $\Gamma(\mathcal F)=\mathrm{fs}_{U_{\mathcal F}}(W_m)/Q(D_{\mathcal F})$, $Q(n)=\mathrm{fs}(|0^n\rangle)$.
3. For $S'\subseteq S$, $\mathrm{aff}(S')$ is the affine hull of $\{e_i:i\in S'\}$ and the trace of $S'$ is $U_{\mathcal F}\cap\mathrm{aff}(S')$. The window index $R(S')$ is the least integer $R\ge0$ such that the trace contains no point of Hamming weight in $\{4R+5,4R+9,4R+13,\dots\}$.
4. The W-content is $\kappa(\mathcal F)=\min\sum_j\binom{|S_j|}{\le R(S_j)}$ over partitions $S=S_1\sqcup\dots\sqcup S_k$, where $\binom a{\le R}=\sum_{r\le R}\binom ar$.
5. The heavy hypergraph $\mathcal H_{\mathcal F}$ on vertex set $S$ has edge set $\{B\subseteq S:|B|\ge5,\ |B|\equiv1\ (\mathrm{mod}\ 4),\ \sum_{i\in B}e_i\in U_{\mathcal F}\}$.
6. $\mathcal F$ is clean if $U_{\mathcal F}\cap\mathrm{aff}(S)=\{e_i:i\in S\}$.

## Description

A direct-sum argument with family $\mathcal F$ is any lower bound on $\mathrm{fs}_{U_{\mathcal F}}(W_m)$: it may use that one phase list with one coefficient vector restricts on every $F_i$ to a decomposition of $\delta_{e_i}$, and nothing else. Always $Q(D_{\mathcal F})\le\mathrm{fs}_{U_{\mathcal F}}(W_m)\le\mathrm{fs}(W_m)$.

Elementary facts: $\mathrm{aff}(S')$ is the set of odd-weight vectors supported in $S'$ (dimension $|S'|-1$), so hulls of disjoint groups are disjoint and the trace of $S'$ contains, besides its units, only zeros of $W_m$. $R(S')=0$ iff $S'$ contains no edge of $\mathcal H_{\mathcal F}$, so $\kappa(\mathcal F)\le\chi(\mathcal H_{\mathcal F})$ (least number of colours with no monochromatic edge) and $\kappa(\mathcal F)\le\lceil t/4\rceil$. $F_i$ is clean-compatible iff its direction space meets $\mathrm{span}\{e_a+e_b:a,b\in S\}$ only in $0$.

Canonical family: $F_i=O\cap\{x_i=1\}$, $i\in[m]$, with $O$ the odd coset; $U=O$, $D=m-2$, $\kappa=\lceil m/4\rceil$.

## Evidence

`attacks/round61-gain/02-direct-sum.md` §1.2.

## History

- 2026-11-23 created in round 61 by line 02.
- 2026-11-24 adopted into the ledger from round 61 (`attacks/round61-gain/`).
