---
id: S38413
aliases: [S38413]
kind: theorem
title: block-restricted rank of the W tower grows geometrically - decompositions of W_m^(x)k whose terms have Schmidt rank at most 2^r across every block cut need at least chi(W_m) rho^(k-1) terms, rho = 1/(1 - 2^(-r)/7 + 3/(7(m-1)))
status: proved
priority: archived
date: 2026-11-23
round: attacks/round58-tower-growth
uses: [S0001, S0004, S38250, S38252]
assumes: []
concludes: []
related: [S38251, S38190, S38015, S38253]
proofs: [attacks/round58-tower-growth/05-referee-01.md]
referees: []
superseded_by:
tags: [W-state, tower, entanglement, restricted-model, increment-law]
lean:
statement_sha: 552329ce4590752e
---

## Statement

Let $m\ge3$, $r\ge0$, $k\ge1$, and let $B_1,\dots,B_{k+1}$ be disjoint blocks of $m$ qubits. For a vector $\Phi$ on $B_1\cup\dots\cup B_h$ let $\chi_r(\Phi)$ be the least number of stabilizer states, each of Schmidt rank at most $2^r$ across every cut $B_l\,\big|\,\bigcup_{l'\le h,\,l'\ne l}B_{l'}$ ($1\le l\le h$), whose span contains $\Phi$. With $\rho_{r,m}=\big(1-\frac{2^{-r}}7+\frac3{7(m-1)}\big)^{-1}$,
$$\chi_r\big(W_m^{\otimes(k+1)}\big)\ \ge\ \rho_{r,m}\,\chi_r\big(W_m^{\otimes k}\big),\qquad\text{hence}\qquad \chi_r\big(W_m^{\otimes k}\big)\ \ge\ \chi(W_m)\,\rho_{r,m}^{\,k-1}.$$

## Description

The gain law S38252 iterates once the entanglement restriction is imposed across every block cut. Proof: let $T$ be $\chi_r$-optimal for $W_m\otimes\Psi$, $\Psi=W_m^{\otimes k}$ on $R=B_1\cup\dots\cup B_k$, $C=B_{k+1}$. The maps used in S38252 are $F=\langle\phi|_C\otimes I_R$ with $\phi=|e_i\rangle$ or $|e_i\rangle+\bar\alpha|x\rangle$ ($|x|=3$, $\alpha^4=1$); $Ft$ is a stabilizer state or $0$ (S38250), and its Schmidt rank across $B_l|R\setminus B_l$ is at most that of $t$ across $B_l|(C\cup R\setminus B_l)$, since $F$ acts on the second factor only. So the nonzero $Ft$ are $\chi_r$-admissible and span $\Psi$, and $|\mathrm{Kill}(F)|\le|T|-\chi_r(\Psi)$. The rest of the proof of S38252 uses only these kill bounds and the term data $n_t,\kappa_t,r_t$, with $r_t\le r$ since $C|R$ is one of the cuts: $|T|-\chi_r(\Psi)\ge\frac{|T|}72^{-r}-\frac{3|T|}{7(m-1)}$. Base: for one block there is no nontrivial cut, $\chi_r(W_m)=\chi(W_m)$ ($=\lceil m/2\rceil$).

Meaning. Nontrivial iff $2^r<\frac{m-1}3$ (so $m\ge5$ for $r=0$); factor $\to\frac76$ for products across blocks as $m\to\infty$. For $k-1\ge C\log_2m$ with $C\log_2\rho_{r,m}>1+\epsilon$ and $m$ large, every decomposition of $W_m^{\otimes k}$ with fewer than $m^{2+\epsilon}$ terms contains a term of Schmidt rank $>2^r$ across some block cut. It gives nothing for $\chi$ itself or for $T^{\otimes N}$: the transfers $\chi(W_m^{\otimes k})\le\chi(T^{\otimes(4km-4)})$ produce terms of unbounded block entanglement. Consistent with all known tower decompositions (products: $r=0$, $(m/2)^k$ terms; junk codes live at $m=3$, where $\rho\le1$). Answers the referee check that the restriction in S38252 is real: S38252 itself does not iterate (its right side is the unrestricted $\chi(\Psi)$), this card is what does. Novelty checked only against rounds 57-58 files read by the referee.

## Evidence

`attacks/round58-tower-growth/05-referee-01.md`, §1.2 and §1.6.

## History

- 2026-11-23 created in round 58 by the referee of line 01 (file 05).
- 2026-11-23 adopted into the ledger from round 58 (`attacks/round58-tower-growth/`); proved; no independent referee yet.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
