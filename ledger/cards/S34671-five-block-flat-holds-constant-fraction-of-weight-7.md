---
id: S34671
aliases: [S34671]
kind: proposition
title: five-block parity flats - an odd flat avoiding weights 1 and 3 can contain a constant fraction (about 5.4 percent) of all weight-7 points
status: proved
priority: archived
date: 2026-11-22
round: attacks/round52-first-rungs
uses: []
assumes: []
concludes: []
related: [S34557, S34550, S34552, S34131]
proofs: [attacks/round52-first-rungs/66-referee-62.md]
referees: []
superseded_by:
tags: [Dicke, third-layer, junk, flats, example]
lean:
statement_sha: 1a1c041aef675a8d
---

## Statement

Let $n\ge5$, let $[n]=B_1\sqcup\dots\sqcup B_5$ with all $B_j\ne\emptyset$, and let $F=\{x\in\mathbb F_2^n:\sum_{i\in B_j}x_i=1\text{ for }j=1,\dots,5\}$. Then $F$ is an affine subspace of codimension $5$, every $x\in F$ has odd weight $|x|\ge5$, and $|F\cap\{x:|x|=7\}|=\sum_{j=1}^5\binom{|B_j|}3\prod_{k\ne j}|B_k|$. With $|B_j|\in\{\lfloor n/5\rfloor,\lceil n/5\rceil\}$ this is $\big(\frac{4200}{78125}+o(1)\big)\binom n7$.

## Description

Answers line 62's uncarded sub-question ("how many points of $\Lambda_7$ can a flat of odd vectors contain if it avoids $\Lambda_3$?"): $\Theta(n^7)$, a constant fraction of $\Lambda_7$. The flats $\{x_S=\mathbf 1_S\}$, $|S|=4$, which line 62 offered, hold only $\binom{n-4}3$.

So the hoped-for $O(n^4)$ bound is false. The counting route that line 62 sketched for its E-simple construction (the term $\mathbf 1_{\rm odd}$ with its essential junk removed by $\Lambda_3$-avoiding partners, needing $\Omega(n^3)$ partners) gives nothing. Whether that construction can be carried out with $o(n^3)$ terms is open: the $E$-parts of the partners must partition $E$, and their other junk must be cancelled by terms whose supports avoid $E$. See [[S34557]].

Proof.
- The five equations have disjoint supports, so they are independent.
- Each block carries an odd number of ones, so $|x|\ge5$ and $|x|\equiv5\equiv1\pmod2$.
- Weight $7$ with five odd block counts forces the counts $(3,1,1,1,1)$ in some order, which gives the count.
- Asymptotically, $5\binom b3b^4\sim\frac56b^7$ with $b=\frac n5$, and $\binom n7\sim\frac{n^7}{5040}$. The ratio is $\frac{5\cdot5040}{6\cdot5^7}=\frac{4200}{78125}\approx0.0538$.

## Evidence

`attacks/round52-first-rungs/66-referee-62.md`, Section 1.5.

## History

- 2026-11-22 created in round 52 by referee line 66.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). proved by a round-52 referee line; no independent referee yet.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
