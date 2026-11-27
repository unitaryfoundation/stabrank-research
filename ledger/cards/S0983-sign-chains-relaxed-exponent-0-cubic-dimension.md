---
id: S0983
aliases: [S0983]
kind: theorem
title: every sign chain has relaxed exponent 0 at dimension at most 2M^3 + (m/2+2)M^2 - atom closure plus one ladder per top cell
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round29-depth
uses: [S0562, S0825, S0822, S0980, S0741, S0820]
related: [S0828, S0826, S0827, S0981, S0982, S0664, S0984]
proofs: [attacks/round29-depth/19-integral-rank.md]
referees: [attacks/round29-depth/32-referee-19.md]
superseded_by:
tags: [chain, atoms, relaxed, enlargement, round29]
statement_sha: 3d0eff3d3ee402df
---

## Statement

Let $V$ be the span of a sign chain ([[S0562]]) with $M$ pieces on $\mathbb F_2^m\times\mathbb F_2^r$, $n=m+r\ge2$, $M\ge2$. Then $L_V\subseteq L_S(V')$ for a stabilizer-spanned $V'\supseteq V$ with $\dim V'\le2M^3+(\lfloor m/2\rfloor+2)M^2\le(nM)^3$. In particular every integral $t\in V$ has $e^{(K)}(t)=0$ ([[S0741]]) with $K=(nM)^3$, and sign chains satisfy [[S0828]] with exponent $0$.

## Description

$V'$ is spanned by the flat atoms, the cells $\mathbf 1_{E\times k}$ ($k<L$), and for each top cell $E$ the state $\mathbf 1_{E\times L}$ plus the $\le r_E+1$ ladder states ([[S0822]]) of one of its two top atoms. By [[S0980]] every atom indicator is then an $R$-combination of states of $V'$ (non-Z atoms below the top as $\mathbf 1_E$ minus flat atoms; top atoms by the ladder and its complement in $E$), and $L_V\subseteq\bigoplus_aR\mathbf 1_a$ ([[S0825]]). Counting: at most $|T^k||F^{k-1}|$ cells per level, each with at most $|F^k|+1$ atoms, so $|\mathcal A|\le2M^3$ and $\#\{E\}\le M^2$. Covers every chain satisfying the definition of [[S0562]] (in particular the round-28 chains of `scripts/r28_02_chain.py`); two-strand chains ([[S0662]]) have the sharper $M+1$ ([[S0826]]). The cubic term is the atom count, which can really be cubic ([[S0982]]); a linear $V'$ is Question [[S0984]]. With [[S0664]] ($A(M)\ge M/2-1$ through sign chains): sign chains, the only known mechanism with linear lattice depth, are relaxed-depth $0$ at polynomial cost.

## Evidence

`attacks/round29-depth/19-integral-rank.md` Theorem 3.5; instance check [[S0981]] ($a_{\max}(V')=0$ at $\dim V'=M+1$).

## History

- 2026-10-10 created in round 29 by route 19.
- 2026-10-10 refereed Correct by round 29 route 32 (`attacks/round29-depth/32-referee-19.md`, S0983 section). Checked: the inclusion (S0825, S0980, and the S0822 ladder with coefficients $1$ on $E\times L$); the counts $|\mathcal A|\le M^3+2M^2\le2M^3$, $\#\{E\}\le M^2$ and ladder $\le(\lfloor m/2\rfloor+1)M^2$; the final step $\le(nM)^3$; and $K\ge\chi(t)$ for S0741. The theorem's $V'$ was built literally by `scripts/r29_32_chain.py` (independent ladder) on four chains (dimensions $7,7,16,76$). Every atom, piece and target lies in $L_S(V')$ at exponent $0$. Status set to refereed.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
