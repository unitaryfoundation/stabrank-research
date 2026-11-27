---
id: S39944
aliases: [S39944]
kind: proposition
title: weight-window cap - W_m equals a combination of 4 binom(m, <=R) phases off the weights 4R+5, 4R+9, ...; FSW must read weight >= 13, and FSW and GAIN are statements about a function supported on weights >= 13
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round61-gain
uses: [S39941, S4488, S39401, S2303]
assumes: []
concludes: []
related: [S39942, S39943, S39600, S39601, S38645, S4485]
proofs: [attacks/round61-gain/02-direct-sum.md]
referees: [attacks/round61-gain/06-referee-02.md]
superseded_by:
tags: [full-support, W-state, mod-4, barrier, calibration, round61]
lean:
statement_sha: 12685ccf48f0e888
---

## Statement

Let $f_4=\mathbf 1[|x|\equiv1\ (\mathrm{mod}\ 4)]$ on $\mathbb F_2^m$, $p_R(w)=\prod_{s=1}^R\big(1-\frac{w-1}{4s}\big)$, $g_R=f_4\cdot p_R(|x|)$, $h_R=g_R-W_m$, and $Q^{(r)}(n)=\mathrm{fs}_{\{|y|\le r\}}(|0^n\rangle)$ in the notation of [[S39941]]. For all $m,n\ge1$ and $R\ge0$:
(a) $\mathrm{fs}(g_R)\le4\binom m{\le R}$, and $h_R$ is supported on $\{x:|x|\equiv1\ (4),\ |x|\ge4R+5\}$;
(b) $\mathrm{fs}_U(W_m)\le4\binom m{\le R}$ for every $U$ containing no point of weight in $\{4R+5,4R+9,\dots\}$; in particular $\mathrm{fs}_U(W_m)\le4(m+1)$ if $U\subseteq\{|x|\le8\}$ and $\le2m^2+2m+4$ if $U\subseteq\{|x|\le12\}$;
(c) $|\mathrm{fs}(W_m)-\mathrm{fs}(h_R)|\le4\binom m{\le R}$;
(d) $Q^{(4R+3)}(m-1)\le\mathrm{fs}_{\{|x|\le4R+4\}}(W_m)\le4\binom m{\le R}$ and $Q^{(4R+3)}(n)\le4\binom n{\le R}$.

## Description

Proof. $f_4=\frac14\sum_{k=0}^3i^{-k}i^{k|x|}$ is 4 phases. $p_R(|x|)$ is a polynomial of degree $R$ in $|x|$; expanding $|x|^r$ in multilinear monomials of degree $\le r$ and each $x_T$ in characters supported in $T$ puts it in the span of the $\binom m{\le R}$ characters of weight $\le R$; products of phases are phases. $p_R(1)=1$ and $p_R(5)=\dots=p_R(4R+1)=0$ give (a); (b), (c) follow. (d): the flat $\{x_1=1\}$ meets the window $\{|x|\le4R+4\}$ in $e_1$ plus the radius-$(4R+3)$ ball of the other coordinates, on which $W_m=\delta_{e_1}$; restrict and translate ([[S39401]]). The cap for $\delta_0$ is the truncation of [[S4488]]'s tight construction, $\mathbf 1[|y|\equiv0\ (4)]\prod_{s\le R}(1-\frac{|y|}{4s})$.

Meaning.
- Since $Q(m-1)\ge m^2/(300\log_2m)>4(m+1)$ for large $m$ ([[S2303]]), even the trivial bound $\mathrm{fs}(W_m)\ge Q(m-1)$ reads a point of weight $9,13,\dots$; and since $2m^2+2m+4<m^{2+\epsilon}$, **every proof of FSW ([[S39600]]) reads $W_m$ at a point of weight $\equiv1\ (4)$, $\ge13$**. This sharpens the brief's mod-4 calibration (weight $\ge5$, S38645) and, in [[S39942]], the window index $R(S_j)$ of each group.
- By (c) at $R=2$, FSW is equivalent to $\mathrm{fs}(h_2)\ge m^{2+\epsilon}$ and GAIN$_\eta$ to $\mathrm{fs}(h_2)\ge m^\eta Q(m-1)$ up to a factor $1-o(1)$; $h_2$ lives on weights $13,17,\dots$ only.
- By (d), in a fixed window the W problem and its pinned point problem have the same cap order $m^R$; if the windowed point problem were tight, the windowed gain would be $O_R(1)$, and tightness at $R=3$ would already be superquadratic AND.

Tests: $R=0$ is the calibration $f_4=W_m$ on weights $\le4$; $m=4$ gives $\mathrm{fs}(W_4)\le4$ ([[S4485]]); $m=5$, $R=1$: $f_4\cdot\frac{5-|x|}4=W_5$.

## Evidence

`attacks/round61-gain/02-direct-sum.md` §1.5.

## History

- 2026-11-23 created in round 61 by line 02.
- 2026-11-24 adopted into the ledger from round 61 (`attacks/round61-gain/`); refereed by attacks/round61-gain/06-referee-02.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
