---
id: S37104
aliases: [S37104]
kind: proposition
title: switching - every five-term padding whose petals surround a 2-flat and whose twelve petal points form a circuit has an unpadded decomposition of the same profile
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round55-beyond-linear
uses: [S0001, S37100, S37101]
assumes: []
concludes: []
related: [S37105, S37106, S36863, S36476, S36822]
proofs: [attacks/round55-beyond-linear/19-LNP0-adversary.md]
referees: [attacks/round55-beyond-linear/21-referee-19.md]
superseded_by:
tags: [padding, local, switching, W-state, second-layer]
lean:
statement_sha: 2ec4dc86f6e79af4
---

## Statement

Let $\Pi_0=\{p_1,\dots,p_4\}$ be a 2-flat, $T_1,\dots,T_4$ disjoint 3-sets outside $\Pi_0$ with each $\{p_j\}\cup T_j$ a 2-flat and $Q=T_1\cup\dots\cup T_4$ satisfying the hypothesis of S37100. Let $t$ be a stabilizer state on $\Pi_0$ and $u_j$ stabilizer states on $\{p_j\}\cup T_j$, with nonzero coefficients such that $h=c_tt+\sum_jc_ju_j$ vanishes on $\Pi_0$. Then $h$ has a decomposition into five stabilizer states, each supported on a 2-flat, none of whose supports lies in the zero set of $h$. For $h=\mathbf 1_C$ of S37101 one such decomposition is $R_{\{1,2\},\{1',2'\}}+R_{\{3,4\},\{2',3'\}}+R_{\{4,5\},\{4',5'\}}+(|e_6\rangle-|e_4\rangle)\otimes\omega_{\{5',6'\}}+\omega_{\{1,4\}}\otimes(|e_{6'}\rangle-|e_{2'}\rangle)$.

## Description

Keep $u_1,u_2,u_3$; with $T_4=\{a,b,c\}$ and $z=a+b+p_3$, the sets $\{a,b,p_3,z\}$ and $\{c,p_1,p_2,z\}$ are 2-flats (their sums vanish because $\sum_jp_j=0$ and $p_4=a+b+c$; distinctness uses the circuit hypothesis). Put on them the values of $h$ at $a,b,c$, minus the kept petals' values at $p_1,p_2,p_3$, and $\pm\beta$ at $z$. A $\mu_4$-valued function on a 2-flat is a stabilizer function iff the product of its four values is real; one choice of $\beta$ makes both products real, because the petal on $\{p_4\}\cup T_4$ and $t$ each have real product. So the padding type of S37101 is never forced: some profile-minimal optimal decomposition of the same vector has no top term in its zero set. Natural additive invariants (dimensions, block projections, support sizes, intersection pattern) agree on the padded and the switched decomposition, so a tie-break that removes paddings must be non-additive. Evidence for the existence form S37105.

## Evidence

`attacks/round55-beyond-linear/19-LNP0-adversary.md`, Sections 1.2 (Proposition 2) and 1.5 (Proposition 2').

## History

- 2026-11-23 created in round 55 by line 19 (LNP0 adversary).
- 2026-11-23 adopted into the ledger from round 55 (`attacks/round55-beyond-linear/`); refereed by attacks/round55-beyond-linear/21-referee-19.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
