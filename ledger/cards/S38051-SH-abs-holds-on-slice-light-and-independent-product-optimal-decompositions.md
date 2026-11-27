---
id: S38051
aliases: [S38051]
kind: proposition
title: sharing holds outright on slice-light optimal decompositions (even a) and on product decompositions with independent W-block parts
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round57-layer-three
uses: [S37661, S0030, S38050, S0001, S0004]
assumes: []
concludes: []
related: [S37911, S37665, S0321, S33590, S38054]
proofs: [attacks/round57-layer-three/12-sharing-abs.md]
referees: [attacks/round57-layer-three/15-referee-12.md]
superseded_by:
tags: [Dicke, third-layer, sharing, product, structure]
lean:
statement_sha: 16263c0e0fa74d6a
---

## Statement

Let $\Phi\ne0$ be a vector on a register $R$, $\kappa=\chi(\Phi)$, $A$ a register of $a\ge2$ qubits, and $\phi=W_a\otimes\Phi$. For a stabilizer state $t$ on $A\cup R$, let $u_t$ be the number of unit vectors $e_k$ ($k\in A$) in $\pi_A(\mathrm{supp}\,t)$.

(a) Every decomposition $T$ of $\phi$ into stabilizer states with $u_t\le2$ for all $t$ has $|T|\ge a\kappa/2$. Suppose such a $T$ has $|T|=\chi(\phi)$.
- If $a$ is even, then $\chi(\phi)=\frac a2\kappa$, and the decomposition $\{(|e_{2j-1}\rangle+|e_{2j}\rangle)\otimes s_i\}$ (with $\{s_i\}$ an optimal decomposition of $\Phi$) is optimal and has $\kappa$ terms annihilated by $\langle00|_{\{1,2\}}$.
- If $a$ is odd, then $\chi(\phi)-\chi(W_{a-2}\otimes\Phi)\ge\kappa/2$.

(b) Let $T=\{f_t\otimes s_t\}$ be a decomposition of $\phi$ into $\chi(\phi)$ products of stabilizer states on $A$ and on $R$, and suppose the distinct $A$-parts are linearly independent. Then for some $j$ there are at least $\kappa$ terms with $A$-part $f_j$, and some map $\langle00|_{kl}\frac12(I-Q)$ with $X(Q)=e_k+e_l$ annihilates all of them.

## Description

Two classes of optimal decompositions of $W_a\otimes\Phi$ in which the sharing laws ([[S37911]], S37665) hold with $\chi(\Phi)$ kills. So a counterexample at even $a$ must, in every optimal decomposition, have terms meeting at least three unit slices (hence weight-3 junk) and must not be an independent-part product.

Neither restriction is vacuous one layer down: $\gamma(3,3)=3<\chi(W_3)^2$ ([[S0321]]), and product decompositions with dependent parts beat the pair count, $\lambda_0(3)\le\frac56$ ([[S33590]]).

*Proof idea.*
- (a) Unit-slice counting as in [[S37661]](b): $\sum_tu_t\ge a\kappa$. Compare with the product upper bound $\lceil a/2\rceil\kappa$ ([[S0030]]). The pair terms lie on $\{e_1,e_2\}$ and are killed by [[S38050]](a).
- (b) Dual functionals to the independent $A$-parts show that each $R$-sum $h_j$ is $\alpha_j\Phi$. Zero-sum freeness gives $\alpha_j\ne0$, hence at least $\kappa$ terms per part, and $\sum_j\alpha_jf_j=W_a$. A part containing two units has a stabilizer element with $X$-part $e_k+e_l$, which kills the whole group. If no part has two units, there are at least $a$ parts and $a\kappa$ terms, contradicting optimality.

## Evidence

`attacks/round57-layer-three/12-sharing-abs.md`, Section 1.2 (Proposition L).

## History

- 2026-11-23 created in round 57 (wave 2) by line 12.
- 2026-11-23 adopted into the ledger from round 57 (`attacks/round57-layer-three/`); refereed by attacks/round57-layer-three/15-referee-12.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
