---
id: S0541
aliases: [S0541]
kind: lemma
title: k_0(V,s) <= 2 unless s is constant on the atoms of V; so a_max(V + Q(i)s) <= a_max(V) + 2 for atom-cutting s
status: refereed
priority: archived
date: 2026-10-06
round: attacks/round28-amax
uses: [S0100, S0540]
assumes: []
concludes: []
related: [S0128, S0500, S0125, S0426, S0542]
proofs: [attacks/round28-amax/01-adversary.md#lemma-32]
referees: [attacks/round29-depth/17-referee-r28-01.md]
superseded_by:
tags: [exchange-depth, lattice, a-max, atoms, round28]
lean:
statement_sha: aed939a68da98ccb
---

## Statement

Let $V$ be stabilizer-spanned with atoms $\mathcal A(V)$ (the level sets of the signature $x\mapsto(s_1(x),\dots,s_M(x))$ of a stabilizer basis; every element of $V$ is constant on each atom), and let $s\notin V$ be a stabilizer state. If $s$ is not constant on every atom of $V$ (as a function to $\{0\}\cup\mu_4$), then $k_0(V,s)\le2$ ([[S0540]]), hence $a_{\max}(V+\mathbb Q(i)s)\le a_{\max}(V)+2$. In particular, if $|\mathcal A(V)|=\dim V$ then $k_0(V,s)\le2$ for every stabilizer state $s\notin V$.

## Description

$s\equiv t\pmod{\varpi^3}$ with $t\in L_V$ atom-constant forces $s(x)\equiv s(y)\pmod{\varpi^3}$ on each atom, but distinct elements of $\{0\}\cup\mu_4$ differ by an element of valuation $0$, $1$ or $2$. When the atom count (zero atom included) equals the dimension the atom-constant functions are exactly $V$ (dimension count; cf. [[S0500]](a), the corrected [[S0128]]). Reading: adding a state that cuts the atoms of $V$ (new support, new phase pattern) raises $a_{\max}$ by at most $2$; a larger jump needs $s$ inside the atom algebra of $V$ but outside $V$, which is exactly how the sieve tower square grows ($s=(-1)^{e_2(x)+e_2(y)}\equiv-\mathbf 1+(-1)^{e_2(x)}+(-1)^{e_2(y)}\pmod4$, $k_0=4$, $a_{\max}$ from $2$ to $4$). Since $a_{\max}$ is not monotone under adjoining, this does not give $A(M+1)\le A(M)+2$; the lemma locates the growth mechanism, not a recursion.

## Evidence

- Proof: `attacks/round28-amax/01-adversary.md`, Lemma 3.2.

## History

- 2026-10-06 created in round 28 by route 01 (adversary).
- 2026-10-10 refereed Correct by round 29 route 17 (`attacks/round29-depth/17-referee-r28-01.md` Section 2): $v(i^a-i^b)\in\{1,2\}$ and $v(0-i^k)=0$, so a congruence mod $\varpi^3$ forces atom-constancy. Convention note: the atoms include the zero atom (level set of the zero signature), so $|\mathcal A(V)|=\dim V$ forces the supports to cover everything and $V$ to be all atom-constant functions (the Description's pointer to the deprecated [[S0128]] is not needed; [[S0500]] is its corrected form). With the other convention an atom-constant $s\notin V$ has a unit entry where $L_V$ vanishes, so $k_0=0$ and the conclusion still holds. Status set to refereed.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
