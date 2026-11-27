---
id: S1345
aliases: [S1345]
kind: proposition
title: the closure bound is maximised by Dicke layers up to 2 j^(2j), and is void for supports of size > 2^(n - 3)
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round29-depth
uses: [S1344]
related: [S0620, S1120, S0060, S1346]
proofs: [attacks/round29-depth/37-orthogonal-targets.md]
referees: [attacks/round29-depth/40-referee-37.md]
superseded_by:
tags: [closure, targets, obstruction, round29]
lean:
statement_sha: 892d2810cf1240e0
---

## Statement

In the notation of [[S1344]], let $c=\lceil\frac j2(3+e)\rceil-1$ for an integer $e\ge0$ and $B_{j,e}(S)=\mathrm{rk}_j(S)/D_j(\lceil\log_2|S|\rceil+c)$, the lower bound on $M$ that S1344 gives when every $\delta_l\le e$. (1) If $|S|>2^{n-\lceil3j/2\rceil}$ then $D_j(\min(n,a-1+\lceil3j/2\rceil))=D_j(n)\ge\mathrm{rk}_j(S)$, so S1344 is satisfied by a single piece of dimension $n$ and coefficient valuation $0$. (2) If $n\ge4j$, $2\log_2n\ge j$ and $\mathrm{rk}_j(S)\ge n^2$, then $B_{j,e}(S)\le2j^{2j}\,B_{j,e}(\Lambda_j)$.

## Description

(1) $a\ge n-\lceil3j/2\rceil+1$. (2) $|S|\ge\mathrm{rk}_j(S)\ge n^2$ gives a denominator $\ge D_j(y)$, $y=\lceil2\log_2n\rceil+c\ge j$, so $D_j(y)\ge(y/j)^j$; $\mathrm{rk}_j(S)\le D_j(n)\le\frac32\binom nj$ for $n\ge4j$; and $B_{j,e}(\Lambda_j)=\binom nj/D_j(x')$ with $x'\le x=j\log_2n+1+c$, $D_j(x)\le(x+1)^j$, $(x+1)/y\le j$. Reading: no target of any T-count gets more than a factor depending only on $j$ out of the 2-adic closure method than the layer $\Lambda_j$ at the same degree and depth; a different target can help only through the depth its decompositions are forced to or allowed to have, and full-support targets (phase states, cubic zero sets, weight classes mod $q$, majority) get nothing from closure. The other tool that sees full-support targets is level counting ([[S1346]]).

## Evidence

`attacks/round29-depth/37-orthogonal-targets.md` section 2, Proposition 2.2 and Corollary 2.3 (the card's constants supersede the approximate ones written there).

## History

- 2026-10-10 created in round 29 by route 37.
- 2026-10-10 refereed Correct by round 29 route 40 (`attacks/round29-depth/40-referee-37.md` section S1345): (1) $a\ge n-\lceil3j/2\rceil+1$, and $\lceil3j/2\rceil\ge3$ makes the title's $2^{n-3}$ threshold valid for every $j\ge2$; (2) every estimate checked ($D_j(n)\le\frac32\binom nj$ for $n\ge4j$, $D_j(y)\ge(y/j)^j$, $D_j(m)\le(m+1)^j$, $x+1\le jy$), giving the constant $\frac32j^{2j}\le2j^{2j}$. Status set to refereed.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
