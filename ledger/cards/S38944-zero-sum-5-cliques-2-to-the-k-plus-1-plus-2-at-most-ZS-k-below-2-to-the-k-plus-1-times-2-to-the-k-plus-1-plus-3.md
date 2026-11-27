---
id: S38944
aliases: [S38944]
kind: lemma
title: zero-sum 5-cliques - the largest N with an F_2^k edge colouring of K_N having no 5-clique of colour sum zero satisfies 2^(k+1)+2 <= ZS(k) < 2^((k+1)(2^(k+1)+3)), and ZS(1) = 6
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round59-bk-star
uses: []
assumes: []
concludes: []
related: [S38943, S38945, S38946, S38948]
proofs: [attacks/round59-bk-star/09-imitation-rank.md]
referees: [attacks/round59-bk-star/16-referee-09.md]
superseded_by:
tags: [Ramsey, zero-sum, combinatorics, imitation-rank]
lean:
statement_sha: 84031f5e3c4a0cd2
---

## Statement

For $k\ge1$ let $\mathrm{ZS}(k)$ be the largest $N$ for which some $\chi:E(K_N)\to\mathbb F_2^k$ has $\sum_{e\subseteq S}\chi(e)\ne0$ for every 5-vertex set $S$. Then $2^{k+1}+2\le\mathrm{ZS}(k)<2^{(k+1)(2^{k+1}+3)}$, and $\mathrm{ZS}(1)=6$.

## Description

Proof. Upper: the end-homogeneous chase gives, when $N\ge2^{(k+1)t}$, vertices $v_1,\dots,v_t$ with $\chi(v_iv_l)=\gamma_i$ for $i<l$; a 5-clique $i_1<\dots<i_5$ has sum $\gamma_{i_2}+\gamma_{i_4}$, and for $t=2^{k+1}+3$ some colour occurs three times among $\gamma_2,\dots,\gamma_{t-1}$. Lower: $\chi(il)=\gamma_i$ with each colour used on two adjacent positions of $\gamma_2,\dots,\gamma_{N-1}$. $k=1$: in 7 vertices the 21 five-subset parities sum to $10e\equiv0$, so one is even; $K_{1,3}\sqcup K_2$ attains $6$. Whether $\mathrm{ZS}(k)$ is single or double exponential is Question S38948; it governs both the edge part of the lower bound S38945 and the upper construction S38946.

## Evidence

`attacks/round59-bk-star/09-imitation-rank.md` §1.3 Lemma 4.

## History

- 2026-11-23 created in round 59 by line 09.
- 2026-11-23 adopted into the ledger from round 59 (`attacks/round59-bk-star/`); refereed by attacks/round59-bk-star/16-referee-09.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
