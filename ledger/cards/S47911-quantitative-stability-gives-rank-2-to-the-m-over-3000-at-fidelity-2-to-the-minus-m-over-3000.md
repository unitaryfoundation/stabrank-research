---
id: S47911
aliases: [S47911]
kind: theorem
title: "Quantitative planar stability gives chi(v) >= 2^(m/3000) for every m-qubit v with squared fidelity at least 2^(-m/3000) with T^m, hence exponential rank at every fixed error below one"
status: refereed
priority: high
date: 2026-12-13
round: attacks/auto-S41800-projector-chain
uses: [S0001, S0040, S41577, S47906, S47909, S47910]
assumes: [S47901]
concludes: [S41800, S43620]
related: [S47827, S47825, S47908, S41584]
proofs: [attacks/auto-S41800-projector-chain/projector-paper.tex]
referees: [attacks/auto-S41800-projector-chain/referees.md#05-referee-s47911, attacks/auto-S41800-projector-chain/referees.md#06-referee-s47911]
superseded_by:
tags: [approximate-rank, asymptotic-spectrum, T-state, lower-bound, reduction, fidelity, planar-stability]
statement_sha: a54e80c462945bc0
---

## Statement

Assume a positive answer to [[S47901]]. Then for every $m\ge1$ and every nonzero $m$-qubit vector $v$ with
$$\frac{|\langle T^{\otimes m},v\rangle|^2}{\|v\|_2^2}\ \ge\ 2^{-m/3000},$$
the stabilizer rank of $v$ is at least $2^{m/3000}$. Consequently $\chi_\delta(T^{\otimes m})\ge2^{m/3000}$ whenever $0\le\delta<1$ and $1-\delta^2\ge2^{-m/3000}$. In particular [[S41800]] and [[S43620]] hold.

## Description

The second theorem of the manuscript: exponential approximate stabilizer rank of $T^{\otimes m}$ at every fixed error below one, with an explicit rate and no "sufficiently large $m$", from the one open input [[S47901]]. Unlike [[S47827]] it does not pass through Liu's preprint: the error reduction is [[S47910]], and the algebraic-geometry input is the tower [[S47909]].

Proof outline (manuscript, last subsection). Let $v$ have rank $R$ and squared fidelity $f\ge2^{-m/3000}$. For $u=16^i$, $i\ge1$, take $r=130u$, $t=9u/2$, so $s=65u/2$, $d=69u-1$, $P=207u-2$, $s+P\le240u$ and $N=108P=22356u-216$. With $j=\lceil N/m\rceil$ the vector $v^{\otimes j}$ has rank at most $R^j$ and its line is at distance $\delta=\sqrt{1-f^j}$ from $T^{\otimes mj}$. Dropping copies ([[S41577]]) and [[S47910]] give $\chi_\epsilon(c_r)\le R^j$ with $\epsilon=a_\delta255^{-9u/4}\le2^{mj/6000}255^{-9u/4}$. Since $mj\le N+m$ and $\tfrac94\log_2255-\tfrac{22356}{6000}>0.10175\cdot130$, this $\epsilon$ is $o(2^{-0.10175r}/r)$ as $i\to\infty$ with $m$ fixed, so [[S47906]], applied to the error sequence equal to this $\epsilon$ at $k=130\cdot16^i$ and to $0$ at every other $k$, gives $j\log_2R\ge(0.0582-o(1))\,130u$, and $j\le N/m+1$ gives $\log_2R\ge m\cdot130\cdot0.0582/22356>m/3000$ in the limit. The tensor power is what removes the dependence on $m$ being large: the asymptotic statement [[S47906]] is applied along $i\to\infty$, not along $m\to\infty$.

[[S41800]]: for a fixed $\delta<1$ the condition $1-\delta^2\ge2^{-m/3000}$ holds for large $m$, and $2^{m/3000}\ge m^3$ eventually. [[S43620]]: its error $2^{-cm/2-1}$ is at most $\frac12$.

Novelty: not new against the literature of 13 December 2026. Lu and Ding (Hexagon 2612.01599v1) state the same inequality with $561/162500\approx1/290$ in place of $1/3000$, for every $n\ge1$, conditional on the same OpenAI preprint (through its correlation theorem); their proof was not read here.

A card that settles [[S41800]] needs two independent referees, and this one settles it only given [[S47901]].

## Evidence

`attacks/auto-S41800-projector-chain/projector-paper.tex`, second theorem and the subsection "Fixed error without a rounding loss". The parameter identities and the two numerical inequalities ($14.2613>13.2275$ and $130\cdot0.0582/22356=0.00033843>1/3000$) are checked in `attacks/auto-S41800-projector-chain/verify_projector.py` (log: `attacks/auto-S41800-projector-chain/verify_projector.log`).

## History

- 2026-12-13 carded from the projector version.
- 2026-12-13 refereed twice by fresh-context referees, both Correct (`attacks/auto-S41800-projector-chain/referees.md#05-referee-s47911`, `attacks/auto-S41800-projector-chain/referees.md#06-referee-s47911`), as the rule for a card that concludes [[S41800]] requires, with [[S47906]] and [[S47909]] taken as stated. Both confirmed the limit argument (fixed $m$ and $v$, $u=16^i\to\infty$, the error sequence extended by $0$ off $k=130\cdot16^i$), that the bound holds for every $m\ge1$ and is strict (the proof gives about $2^{m/2955}$), and the conclusions [[S41800]] and [[S43620]] literally. The implication is refereed. Its effective status stays below refereed while the literature card [[S47909]] is unrefereed, and the hypothesis [[S47901]] is open. The manuscript's abstract says "sufficiently large $m$" where the theorem holds for every $m$.
