---
id: S1901
aliases: [S1901]
kind: lemma
title: integral lattices tensor - L of a tensor product is the tensor product of the L_V_i, relative exponents add, dimensions multiply
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round30-structure
uses: [S0100, S0710, S0821]
related: [S0743, S0124, S0704, S1903]
proofs: [attacks/round30-structure/15-multiplicity-form.md]
referees: [attacks/round30-structure/21-referee-15.md, attacks/round36-referee/referee-N51.md]
superseded_by:
tags: [lattice, tensor, enlargement, relaxed, round30]
statement_sha: 961c018702559049
---

## Statement

Let $V_i$ ($i\le j$) be stabilizer-spanned on disjoint blocks of qubits. Then $L_{V_1\otimes\cdots\otimes V_j}=L_{V_1}\otimes_R\cdots\otimes_RL_{V_j}$. If $V'_i\supseteq V_i$ are stabilizer-spanned with $\varpi^{e_i}L_{V_i}\subseteq L_S(V'_i)$, then $\varpi^{e_1+\cdots+e_j}L_{\otimes V_i}\subseteq L_S(\otimes V'_i)$, i.e. $r(\otimes V_i,\otimes V'_i)\le\sum_ir(V_i,V'_i)$, and $\dim\otimes V'_i=\prod_i\dim V'_i$. A product basis $\otimes_iB_i$ has multiplicity $\prod_i\mu_{B_i}$.

## Description

Proof: $L_{V_i}$ is saturated in $R^{N_i}$, so (over the DVR $R$) it is a direct summand, $R^{N_i}=L_{V_i}\oplus P_i$; expanding $\bigotimes(L_{V_i}\oplus P_i)$, only the summand $\otimes L_{V_i}$ meets $\otimes V_i$. Elementary tensors span, and tensor products of stabilizer states are stabilizer states ([[S0821]](iv)). This is the whole-lattice form of the vector statement in [[S0743]](1). Use: per-factor laws compose, but only if the per-factor dimension carries no factor $n$; otherwise $\prod_in_i^{O(1)}$ is superpolynomial for many small blocks ([[S1903]]).

## Evidence

`attacks/round30-structure/15-multiplicity-form.md` Lemma 2.1.

## History

- 2026-10-10 created in round 30 by route 15.
- 2026-10-10 refereed Correct by round 30 route 21 (`attacks/round30-structure/21-referee-15.md` Section 2): saturation gives a direct summand over the PID $R$, only $L_1\otimes L_2$ meets $V_1\otimes V_2$, induction on $j$; the only stabilizer-lattice fact used is the inclusion $L_S(V'_1)\otimes_RL_S(V'_2)\subseteq L_S(V'_1\otimes V'_2)$ (products of unit-entry stabilizer states), and the reverse inclusion, which can fail, is not needed. Multiplicity of a product basis and $L_{\otimes B_i}=\otimes L_{B_i}$ checked. Status set to refereed.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N51.md`): Correct. Saturation over the DVR gives direct summands, so $(V_1\otimes V_2)\cap R^{N_1N_2}=L_1\otimes L_2$; elementary tensors and $s\otimes s'$ give the exponent sum; multiplicity is pointwise $\prod_i\lvert T_i(x_i)\rvert$. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
