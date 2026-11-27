---
id: S33066
aliases: [S33066]
kind: proposition
title: closed construction routes for high-dimensional W decompositions - sieve corrections are W again (within 2), junk of sector-confined terms never cancels across block-parity sectors
status: refereed
priority: archived
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0001, S0004, S0403]
assumes: []
concludes: []
related: [S1160, S32865, S32869, S33060]
proofs: [attacks/round52-first-rungs/11-w-stability-adversary.md]
referees: [attacks/round52-first-rungs/23-referee-11.md]
superseded_by:
tags: [W-state, sieve, construction, stability]
lean:
statement_sha: 8186b211bb0d8311
---

## Statement

(i) Let $\chi_{>w}(f)$ be the least size of a set of stabilizer states with supports of dimension $>w$ whose span contains $f$, and $R_m=\sum_{j\ge1}\mathbf 1_{\{|x|=4j+1\}}$ on $\mathbb F_2^m$. For $w<m-1$, $|\chi_{>w}(\mathbf 1_{E_m})-\chi_{>w}(R_m)|\le2$. (ii) For a partition $[m]=B_1\sqcup\dots\sqcup B_k$ and $\epsilon\in\mathbb F_2^k$ let $\Pi_\epsilon=\prod_j\frac12(1+(-1)^{\epsilon_j}Z^{B_j})$. Then $\Pi_\epsilon\mathbf 1_{E_m}=\mathbf 1_{E_{B_i}}\otimes\delta_0$ if $\epsilon=e_i$ and $0$ otherwise, and $\Pi_\epsilon$ maps every stabilizer state to a stabilizer state or $0$ without raising support dimension.

## Description

(i) from $\mathbf 1_{E_m}=\mathbf 1_{\{|x|\equiv1(4)\}}-R_m$ and the two-term sieve pair on the odd hyperplane ([[S0403]]): paying the $\Lambda_5,\Lambda_9,\dots$ corrections with high-dimensional terms is the original problem. (ii) means a decomposition splits by block parity; terms whose support lies in one parity sector cannot cancel junk of another sector, so high-dimensional constructions need terms whose support has a block-parity image of dimension $\ge1$ (as line 09's exported-point recursion has). Logical encodings of $W_4$-blocks are sector-confined and leave weighted-$W$ junk.

## Evidence

`attacks/round52-first-rungs/11-w-stability-adversary.md` Section 1.6.

## History

- 2026-11-21 created in round 52 (wave 2) by line 11.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/23-referee-11.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
