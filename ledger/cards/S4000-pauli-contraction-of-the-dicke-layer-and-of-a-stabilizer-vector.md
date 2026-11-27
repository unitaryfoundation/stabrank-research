---
id: S4000
aliases: [S4000]
kind: lemma
title: Pauli contraction of the Dicke layer and of a unit-entry stabilizer vector
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S0041]
assumes: []
concludes: []
related: [S2362, S2764, S3185]
proofs: [attacks/round35-repair/W2-K-note.md#sec-4]
referees: [attacks/round36-referee/referee-N99.md]
superseded_by:
tags: [Dicke, pauli-contraction, stabilizer, round35]
statement_sha: 7d66928a6238cc92
---

## Statement

Let $S$ be a finite set, $k \ge 0$, and $g = \varepsilon\, i^{a \cdot u} X^a Z^u$ a signed Pauli on $\mathbb{F}_2^S$ with $\varepsilon = \pm 1$, $a, u \in \mathbb{F}_2^S$, acting by $(gf)(x) = \varepsilon\, i^{a\cdot u}(-1)^{u\cdot(x+a)}f(x+a)$. Let $\emptyset \ne J \subseteq \mathrm{supp}(a)$, and define $\mathcal{E}_{g,J}f(z) := ((I-g)f)(0_J, z)$ for $z \in \mathbb{F}_2^{S\setminus J}$. Then:

1. If $|J| \ge k+1$, then $\mathcal{E}_{g,J}\mathbf{1}_{\Lambda_k(\mathbb{F}_2^S)} = \mathbf{1}_{\Lambda_k(\mathbb{F}_2^{S\setminus J})}$.
2. Let $\phi = \tau\mathbf{1}_W$ with $W \subseteq \mathbb{F}_2^S$ an affine flat and $\tau$ a Clifford phase on $W$ (a scalar multiple of a stabilizer state of modulus $1$ on its support). Then $\mathcal{E}_{g,J}\phi$ is either $0$ or $\gamma\tilde\phi$, where $\gamma \in \{1,\ 1+i,\ 1-i,\ 2\}$ and $\tilde\phi = \tilde\tau\mathbf{1}_{\tilde W}$ is of the same kind on $\mathbb{F}_2^{S\setminus J}$ with $\dim\tilde W \le \dim W$.
3. If $g\phi = \phi$ then $\mathcal{E}_{g,J}\phi = 0$.

## Description

The engine of the even-swap contractions [[S4001]], [[S4002]]. It restates the parts of [[S2362]] that those need, in a form that does not depend on the fate of that card. Clause 1 is [[S2362]](3), which referee R01 passes. Clause 2 is the true content of [[S2362]](1). That card is rated Wrong because it works over $\mathbb{Z}[\zeta_8]$ with $\varpi = 1 - \zeta_8$, where $1 + i$ has valuation 2, and because its description of the support is wrong for $g = -Z$. Here $\gamma$ is an explicit element of $\mathbb{Z}[i]$: with the ledger's usual $\varpi = 1 + i$ one has $1 - i = -i\varpi$ and $2 = -i\varpi^2$, so multiplication by $\gamma$ never lowers $v_\varpi$. The clause is silent on which half of a split flat survives.

Proof idea. Clause 1: for $x$ on $S\setminus J$, the point $(0_J,x) + a$ has ones on all of $J$, so its weight exceeds $k$ and the $g$ term vanishes. Clause 2: if $a \notin \mathrm{dir}(W)$ then $g$ is not in $\pm$ the stabilizer group of $\phi$, so $(I-g)\phi$ is a stabilizer vector with unit entries on $W \sqcup (W+a)$; its restriction to $\{x_J = 0\}$ has direction in a proper subspace of $\mathrm{dir}(W) \oplus \mathbb{F}_2 a$. If $a \in \mathrm{dir}(W)$ then $g\phi = \eta(-1)^{w\cdot x}\phi$ on $W$ with $\eta \in \mu_4$, and the four cases are elementary. No hypothesis on $k$ enters clause 2.

## Evidence

- `attacks/round35-repair/W2-K-note.md`, section 4.
- `attacks/round35-repair/referee-R01.md`, row S2362.

## History

- 2026-10-30 created in round 35 by agent W2-K, for use by the successors of S3185.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N99.md`): Correct. All cases of (2) re-derived: $a \notin \mathrm{dir}(W)$ gives a stabilizer vector on $W \sqcup (W+a)$, and $a$ leaves $\{x_J = 0\}$, so $\dim \tilde W \le \dim W$; $a \in \mathrm{dir}(W)$ splits by $\theta \in \mu_4$. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
