---
id: S37702
aliases: [S37702]
kind: lemma
title: slice service - in a decomposition of Psi tensor W_c the terms serve at least c chi(Psi) slices in total, the single-coordinate Pascal increment counts only terms pinned to one, and zero restrictions of r coordinates never kill a term serving more than r slices
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round57-layer-three
uses: [S0001, S0004]
assumes: []
concludes: []
related: [S33286, S33298, S33292, S33421, S36372, S37700, S37703]
proofs: [attacks/round57-layer-three/02-increment-law.md]
referees: [attacks/round57-layer-three/05-referee-02a.md, attacks/round57-layer-three/06-referee-02b.md]
superseded_by:
tags: [W-state, product, slice, straddle, increment-law, restriction, barrier, third-layer]
lean:
statement_sha: e0147369ed9ad711
---

## Statement

Let $\Psi\ne0$ be a vector on qubits $R$, $C$ a disjoint block of $c$ qubits, $\phi_c=\Psi\otimes W_c$, and $T$ a finite set of stabilizer states with $\phi_c\in\operatorname{span}T$. For $t\in T$ with support $A_t=a_t+V_t$ let $\sigma_t=|\{j\in C:e_j\in\pi_C(A_t)\}|$.
(a) $\sum_{t\in T}\sigma_t\ge c\,\chi(\Psi)$, and $\sigma_t\le\dim\pi_C(V_t)+1$.
(b) For $j\in C$: $|T|\ge\chi(\Psi\otimes W_{c-1})+|\{t\in T:x_j=1\text{ on }A_t\}|$, and every $t$ with $x_j=1$ on $A_t$ has $\sigma_t\le1$.
(c) For $S\subseteq C$, the contraction $\langle0_S|$ maps $\phi_c$ to $\Psi\otimes W_{c-|S|}$, and $\langle0_S|t\ne0$ whenever $\sigma_t\ge|S|+1$. If $\sigma_t=2$ with served slices $j\ne j'$ and $\langle00|_{il}t=0$ for some $i\ne l$ in $C$, then $\{i,l\}=\{j,j'\}$ and $x_j+x_{j'}=1$ on $A_t$.

## Description

The slice-service count is the block reach of S36372 with $\Psi$ in place of $W_b$ (contract $C$ with $e_j$; unit vectors are affinely independent). (b) is the exact product form of the Pascal split of S33286: a term either survives $\langle0|_j$ or is pinned to one at $j$, and a pinned term's $C$-projection lies in $\{y_j=1\}$, which contains no other unit vector. (c): among $|S|+1$ served unit vectors one avoids $S$; for two served slices the constant-one functional among $y_i,y_l,y_i+y_l$ must equal $1$ at both unit vectors. Reading: coordinate restrictions, hence the straddle and increment laws S33298, S33292 in product form, see only terms serving at most two slices of the block; block reach forces total service $\ge c\chi(\Psi)$, so either the average service is bounded (and $|T|\gtrsim c\chi(\Psi)$, the product form of IIL3, outright) or restrictions kill nothing and only Pauli moves act. Single-coordinate increments can vanish ($\chi(W_c)=\chi(W_{c-1})$ at even $c$; in the pair decomposition no term is pinned), so only two-coordinate or integrated laws can hold. This is the barrier part of the obstruction in the line file (the high-service profile).

## Evidence

`attacks/round57-layer-three/02-increment-law.md`, Section 1.3 (Lemma R) and Lemma D0(iii) in 1.1.

## History

- 2026-11-23 created in round 57 by line 02 (increment law).
- 2026-11-23 adopted into the ledger from round 57 (`attacks/round57-layer-three/`); refereed by attacks/round57-layer-three/05-referee-02a.md, attacks/round57-layer-three/06-referee-02b.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
