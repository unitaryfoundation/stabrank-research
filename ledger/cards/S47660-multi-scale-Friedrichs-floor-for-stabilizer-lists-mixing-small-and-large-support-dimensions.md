---
id: S47660
aliases: [S47660]
kind: theorem
title: multi-scale Friedrichs floor - split a stabilizer list into groups by support dimension in each basis; off the supports of the earlier groups a vector of the span equals the sum of the later groups, whose norm the peak bound S47580 controls, so lists mixing small and large support dimensions in one basis get a floor 1 - 2^(-Omega(n))
status: refereed
priority: normal
date: 2026-12-09
round: attacks/auto-S46463-multiscale-dimensions
uses: [S36660, S46460, S46461, S47580, S47581]
assumes: []
concludes: []
related: [S46463, S47340, S47380, S47420, S47540, S46465]
proofs: [attacks/auto-S46463-multiscale-dimensions/README.md#02-proof-multiscale]
referees: [attacks/auto-S46463-multiscale-dimensions/referees.md#03-referee-s47660]
superseded_by:
tags: [capture, T-state, lower-bound, uncertainty-principle, NORM-BASED]
lean:
statement_sha: 45f4b7e526259ca8
---

## Statement

Let $K_r$, $H^\sigma_r$, $U_r$ and $\epsilon_0$ be as in [[S46460]] ($0\le r<n/6$), $\mu$ as in [[S46461]] and $\Lambda$ as in [[S36660]], and let $V(\ell,r)=\sum_{i=0}^{\min(r,\ell)}\binom\ell i$. For a stabilizer state $s$ and $\sigma\in\{X,Y,Z\}$ let $A_\sigma(s)\subseteq\mathbb F_2^n$ be its support in the $\sigma$-eigenbasis, of dimension $\ell_\sigma(s)$. Let $s_1,\dots,s_k$ ($k\ge1$) be stabilizer states on $n$ qubits with span $V$. For each $\sigma$ let $G^\sigma_1,\dots,G^\sigma_{p_\sigma}$ be a partition of $\{1,\dots,k\}$ into nonempty groups, and put
- $S^\sigma_i=\bigcup_{j\in G^\sigma_1\cup\dots\cup G^\sigma_{i-1}}A_\sigma(s_j)$ (empty for $i=1$);
- $m^\sigma_i=\min\{\ell_\sigma(s_j):j\in G^\sigma_i\cup\dots\cup G^\sigma_{p_\sigma}\}$;
- $\tau^\sigma_i=|S^\sigma_i|\,2^{\Lambda(k)+6-m^\sigma_i}$;
- $\rho^\sigma_i=\min\{|K_r|,\,2\sum_{j\in G^\sigma_i}V(\ell_\sigma(s_j),r)\}$;
- $\theta_M=\frac1{1-2\epsilon_0}\sum_\sigma\sum_{i=1}^{p_\sigma}\rho^\sigma_i\,2^{\Lambda(k)+6-m^\sigma_i}/(1-\tau^\sigma_i)$.

If $\epsilon_0<\frac12$ and every $\tau^\sigma_i<1$, then $\|P_{U_r}a\|^2\le\theta_M\|a\|^2$ for every $a\in V$. If moreover $\theta_M<1$, then $U_r\cap V=0$ and $\mu(U_r,V)\ge1-\theta_M$.

## Description

FF ([[S46463]]) for lists that mix small and large support dimensions in the same basis. [[S47581]] charges every container point at the peak level of the smallest dimension, so it misses these lists.

Mechanism, one basis at a time:
1. Off the supports of the earlier groups, the amplitude function $g$ of $a\in V$ equals the tail $g_{\ge i}$ of the later groups.
2. The peak bound [[S47580]] for the tail shows that it cannot put more than a fraction $\tau_i$ of its mass on the small set $S_i$. So $\|g_{\ge i}\|^2\le\|g\|^2/(1-\tau_i)$.
3. Each container point on the new part of the support of group $i$ is charged at the peak level $2^{\Lambda+6-m_i}$ of the tail. Container points are counted on the supports: a flat of dimension $\ell$ meets $K_r$ in at most $2V(\ell,r)$ points, by projecting onto an information set.

With one group per basis, $\theta_M$ is at most $\theta_I$ of [[S47581]].

Size: let $r\le n/30$, $k\le n^{2-\epsilon}$ and $\gamma>0$. Two scales in a basis suffice when:
- the small dimensions lie in a window $[m_1,L_1]$ with $L_1\ge2r$ and $L_1h(r/L_1)\le m_1-\gamma n$;
- the others are at least $\max\{L_1,h(1/30)n\}+\gamma n$.

Then $\theta_M\le2^{-\gamma n+o(n)}$. A single group in such a window works too.

Example: any list of products of the two types $|0\rangle^{0.9n}|{+}\rangle^{0.05n}|{+i}\rangle^{0.05n}$ and $|0\rangle^{n/3}|{+}\rangle^{n/3}|{+i}\rangle^{n/3}$, with any placement and eigenstates. In $Z$ their support dimensions are $0.1n$ and $\frac23n$. At $r=n/30$, a list containing both types is covered neither by [[S47581]] nor by a single-window count.

Limits:
- Groups need a gap of $\gamma n$ between the largest dimension of one group and the least of the next. A list whose dimensions fill an interval densely is not covered beyond a single window.
- The length is limited to $k\le n^{2-\epsilon}$ by $\Lambda$.
- The window count for equal dimensions is the subject of the pending PR 223 (S47620, not on main when this card was written); this card re-proves the counting lemma it needs.

## Evidence

Proof in `attacks/auto-S46463-multiscale-dimensions/README.md#02-proof-multiscale`: Lemma, Steps 1 to 4, then the Size paragraph and the Example. NORM-BASED.

## History

- 2026-12-09 stated and proved by agent E (run 147, claim PR 224).
- 2026-12-09 refereed Correct with minor fixes by a fresh-context referee (`03-referee-S47660.md`). It checked:
  - the notation of the Statement against the proof;
  - the Lemma;
  - padding with zero-coefficient repeats in Step 1;
  - the tail bound of Step 2;
  - the partition and charge of Step 3;
  - Step 4 and the Remark;
  - the Example's numbers ($h(1/3)=0.918296$, $\frac23h(\frac1{20})=0.19093$).

  Fixes applied, Statement unchanged:
  - $\theta_M\le$ in place of $=$, and $m_{\ge1}\ge m_1$;
  - a one-group window case added to the Size paragraph, so that lists of only the small-dimension type are covered;
  - the non-coverage claim of the Example restricted to $r=n/30$.

  The S47580 Statement the referee assumed was confirmed against the card.
