---
id: S37263
aliases: [S37263]
kind: theorem
title: second layer n^(8/7-o(1)) - gamma(m,m) and chi(D^n_2) exceed n^(1+eps) for every eps below 1/7 and all large n; proves the milestone S1125 unconditionally
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round56-milestone
uses: [S37262, S37260, S37021, S36780, S36660, S35821, S36372, S0030, S0320]
assumes: []
concludes: []
related: [S37020, S37025, S37261, S37300, S37024, S36823, S37106, S1125]
proofs: [attacks/round56-milestone/01-ull-window.md]
referees: [attacks/round56-milestone/08-referee-01a.md, attacks/round56-milestone/09-referee-01b.md]
superseded_by:
tags: [W-state, product, Dicke, polynomial, superlinear, NORM-BASED, second-layer]
lean:
statement_sha: 1409d1596635cde1
---

## Statement

Let $\gamma(a,b)=\chi(W_a\otimes W_b)$ and $H_K=\lfloor\Lambda(K)+\log_2K\rfloor+1$ with $\Lambda$ of S36660. (a) If $m\ge2$, $K^*=\gamma(m,m)$, $\pi=\frac{m^2}{16K^*}-\frac12$ and $s\ge0$ is an integer with $2(s+1)^2H_{K^*}\le\pi$, then $K^*\ge\frac{(s+1)m}4$. (b) For every $0<\epsilon<\frac17$ there is $m_0$ with $\gamma(m,m)\ge m^{1+\epsilon}$ for all $m\ge m_0$, and $\chi(D^n_2)\ge n^{1+\epsilon}$ for all large $n$.

## Description

The descent of S37021 (fresh optimal, hence zero-sum free, decompositions of $W_{a_i}\otimes W_{b_i}$; block reach S36372 gives the top term $p_i\ge\pi$; R5 move S35821 removes two coordinates of a block and $s+1$ terms; at least $m/4$ stages) with the shell closure S37020(b) replaced by the square-root cluster S37262, valid at every stage since $H_{K_i}\le H_{K^*}$. Rate: if $K^*<m^{1+\epsilon}$ then $\pi>\frac1{16}m^{1-\epsilon}-\frac12$, $H_{K^*}\le2\Lambda(K^*)\le m^{(1+\epsilon)/2}2^{O(\sqrt{\log m})}$, and $s+1=\lfloor\sqrt{\pi/(2H_{K^*})}\rfloor\ge m^{(1-3\epsilon)/4}2^{-O(\sqrt{\log m})}$, so $K^*\ge m^{1+(1-3\epsilon)/4-o(1)}>m^{1+\epsilon}$ when $\epsilon<\frac17$. Transfer to $D^n_2$ as in S37021 ($\frac12(I-Z_{B_1})$, monotonicity in $n$). In the formula $\beta/(2+3\beta)$ of S37025 the doubling exponent becomes $\beta=\frac12$. This proves the Statement of S1125 (some $\epsilon>0$) without any open hypothesis; `concludes` records that, `assumes` is empty. Independent of ULL and of the frame change S37300 (line 02's route S37300-S37303 gives $\epsilon<0.0718$ through ULL and S37025). NORM-BASED through S37260, i.e. Lemma Q (S36820) and S2303(2). Next exponent: a polylogarithmic UC threshold would give $\epsilon<\frac13$ (`01-ull-window.md` §2).

## Evidence

`attacks/round56-milestone/01-ull-window.md`, Section 1.4 (Corollary B$^+$) and Section 2.

## History

- 2026-11-23 created in round 56 by line 01.
- 2026-11-23 adopted into the ledger from round 56 (`attacks/round56-milestone/`); one-sided assumes/concludes moved to related: S1125; refereed by attacks/round56-milestone/08-referee-01a.md, attacks/round56-milestone/09-referee-01b.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
