---
id: S38251
aliases: [S38251]
kind: theorem
title: forced structure of a small gain - in a decomposition of W_m (x) Psi with Delta = |T| - chi(Psi) excess, terms are near-full on the new block, untwisted unit-slice pairs are rare, and no Pauli realizes the twist between two slices on more than 5 Delta terms
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round58-tower-growth
uses: [S0001, S0004, S38016, S38250]
assumes: []
concludes: []
related: [S38017, S38190, S38252, S38255, S37700]
proofs: [attacks/round58-tower-growth/01-near-full-rigidity.md]
referees: [attacks/round58-tower-growth/05-referee-01.md]
superseded_by:
tags: [W-state, slice, twist, near-full, tower, incoherence, dimension-free]
lean:
statement_sha: 1242679422fc6305
---

## Statement

In the setting of S38250 ($m\ge3$), let $S_t=\{i\in C:e_i\in P_t\}$, $n_t=|S_t|$, $T^{(i)}=\{t:i\in S_t\}$, write $j\sim_tk$ for $j,k\in S_t$ with $t_{e_j}\parallel t_{e_k}$, $\kappa_t=|\{(j,k):j\ne k\in S_t,\ j\sim_tk\}|$, and let $2^{r_t}$ be the Schmidt rank of $t$ across $C|R$. Then:
(a) $\sum_{t\in T}(m-n_t)\le m\Delta$;
(b) $|T^{(i)}\cap T^{(j)}|\ge\chi(\Psi)-\Delta$ for all $i,j\in C$;
(c) $|\{t:\ i,j,k\in S_t,\ j\sim_tk\}|\le4\Delta$ for distinct $i,j,k\in C$, hence $\sum_t(n_t-2)\kappa_t\le4\Delta\,m(m-1)(m-2)$;
(d) for distinct $j,k\in C$ and every Pauli $Q$ on $R$: $|\{t:\ j,k\in S_t,\ t_{e_k}\parallel Q\,t_{e_j}\}|\le5\Delta$;
(e) for $0<\eta\le\frac12$ and $m\ge8$, all but at most $17\Delta/\eta$ terms have $n_t\ge(1-\eta)m$ and $\kappa_t\le\eta m^2$, and each of these has $2^{r_t}\ge(1-\eta)^2/(\eta+\frac1m)$.

## Description

Proof: (a) slice count $|T^{(i)}|\ge\chi(\Psi)$ summed over $i$. (b) $|T^{(i)}\cup T^{(j)}|\le|T|$. (c) S38250(iii) with $Q=I$ and $x=e_i+e_j+e_k$: $x\in P_t$ when $i,j,k\in S_t$, and the twist class map $\tau_t$ (slices of one frame related by Paulis, S38016(a)) is affine, so $\tau_t(x)+\tau_t(e_i)=\tau_t(e_j)+\tau_t(e_k)$. (d) same with general $Q$, plus $\mathrm{Kill}(\langle e_i|)$ for a third index $i$. (e) Markov from (a) and (c); class sizes $a_c$ of $j\mapsto\tau_t(e_j)$ satisfy $\sum a_c^2=\kappa_t+n_t$ and there are at most $2^{r_t}$ classes.

Reading at $\chi(W_m\otimes\Psi)<(1+\delta)\chi(\Psi)$ (optimal $T$, $\Delta<\delta\chi(\Psi)$): all but $17\sqrt\delta\chi(\Psi)$ terms are near-full on the new block and twisted; every slice decomposition of $\Psi$ is near-optimal and a termwise Pauli re-signing (same frames and coefficients, different sign characters) of every other; the re-signing is incoherent. This inverts the twist-coherence picture of S38016: coherence is not merely what lifted moves need, it is directly a lower bound on the gain ($\Delta\ge\frac15\times$ coherent count). Valid for every $\Psi\ne0$; for the tower $W_m^{\otimes(j+1)}$ it holds for every block by symmetry.

## Evidence

`attacks/round58-tower-growth/01-near-full-rigidity.md`, §1.2 (Theorem F).

## History

- 2026-11-23 created in round 58 by line 01 (near-full rigidity).
- 2026-11-23 adopted into the ledger from round 58 (`attacks/round58-tower-growth/`); refereed by attacks/round58-tower-growth/05-referee-01.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
