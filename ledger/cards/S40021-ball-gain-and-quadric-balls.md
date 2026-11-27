---
id: S40021
aliases: [S40021]
kind: proposition
title: ball gain H(N) = ph(B_N)/Q(N-1) satisfies H/2 <= G <= 2H; quadric decompositions give H(N) = 1 for N <= 5 and ph(B_6) <= 8; G(m) <= 2 for m <= 6
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round61-gain
uses: [S0004, S4481, S4485, S4532, S39601, S39401]
assumes: []
concludes: []
related: [S40020, S40022, S39600, S4520]
proofs: [attacks/round61-gain/04-constructions.md]
referees: [attacks/round61-gain/08-referee-04.md]
superseded_by:
tags: [full-support, W-state, gain, ball, quadric, small-cases, round61]
lean:
statement_sha: e717ae33cfc9c128
---

## Statement

Let $B_N=\mathbf 1\{x\in\mathbb F_2^N:|x|\le1\}$, $\mathrm{ph}=\mathrm{fs}$ on $\mathbb F_2^N$, $Q(n)=\mathrm{fs}(|0^n\rangle)$, $H(N)=\mathrm{ph}(B_N)/Q(N-1)$, and $G(m)=\mathrm{fs}(W_m)/Q(m-1)$.
1. $\frac12H(m-1)\le G(m)\le2H(m-1)$ for $m\ge2$.
2. If $p_1,\dots,p_K\in\mathbb F_2[x_1,\dots,x_N]$ have degree $\le2$ and common zero set $Z$, then $\mathrm{ph}(\mathbf 1_Z)\le2^K$.
3. With $e_2=\sum_{i<k}x_ix_k$ and $t_{abc}=x_ax_b+x_ax_c+x_bx_c$, the common zero sets of these lists are the balls:
   - $\{x_1x_2\}$ for $B_2$; $\{e_2\}$ for $B_3$;
   - $\{e_2,x_1x_2\}$ for $B_4$; $\{e_2,t_{123}\}$ for $B_5$;
   - $\{e_2,t_{123},t_{456}\}$ for $B_6$.
4. $H(N)=1$ for $1\le N\le5$, and $\mathrm{ph}(B_6)\le8$. Hence $\mathrm{fs}(W_m)\le2Q(m-2)$ for $2\le m\le6$.
5. $G(2)=1$, $G(4)=1$, $1\le G(5)\le2$, $1\le G(6)\le8/Q(5)\le2$.

## Description

Proofs.
- (1) $\mathrm{ph}(B_{m-1})\le\mathrm{fs}(W_m)\le2\,\mathrm{ph}(B_{m-1})$ by [[S39601]](b) and restriction ([[S39401]]); and $Q(m-2)\le Q(m-1)\le2Q(m-2)$.
- (2) $\mathbf 1_Z=\prod_k\frac12(1+(-1)^{p_k})$ expands into $2^K$ real quadratic phases.
- (3) Check by weight class, and for the non-symmetric factors by which coordinates a point misses:
  - $e_2=\binom{|x|}2$ is odd exactly on weights $\equiv2,3\pmod4$;
  - on weight 4, $x_1x_2$ resp. $t_{123}$ is odd (a 4-set misses one or two vertices of a triangle);
  - on weight 5, $t_{123}=3$;
  - at $N=6$, a 4-set missing two of $\{1,2,3\}$ contains $\{4,5,6\}$, so $t_{456}=3$.
- (4) Lower bound $Q(N-1)\le\mathrm{ph}(B_N)$ from [[S39601]](b), and $Q(1..4)$ from [[S4485]].
- (5) From (4), $\mathrm{fs}(W_2)=2$, $\mathrm{fs}(W_4)=4$ ([[S4485]]), and $Q(5)\ge Q(4)=4$.

Meaning. $H$ and $G$ agree up to a factor 2, so the ball on $m-1$ bits is the right object. At small sizes there is no gain over a point on the odd coset: the ball costs exactly $Q(N-1)$ through two quadrics. The quadric route stops matching $Q$ at $N=6$: it needs 3 quadrics there ([[S40022]]), while $Q(5)\le7$ ([[S4532]]). With [[S40020]], $G(3)=2$. The upper bounds for $m=5,6$ equal those of [[S4481]](3); the new content is that they equal $2Q(m-2)$.

Open: $\mathrm{ph}(B_6)$ versus $Q(5)$, and $\mathrm{fs}(W_5)\ge5$?

## Evidence

`attacks/round61-gain/04-constructions.md` §1.1. All identities were checked by hand at every weight class.

## History

- 2026-11-23 created in round 61 by line 04.
- 2026-11-24 adopted into the ledger from round 61 (`attacks/round61-gain/`); refereed by attacks/round61-gain/08-referee-04.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
