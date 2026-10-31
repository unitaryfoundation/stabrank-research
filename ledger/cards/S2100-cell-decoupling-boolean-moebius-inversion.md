---
id: S2100
aliases: [S2100]
kind: theorem
title: cell decoupling - the exponent of L_V over the cell-closure basis equals the maximum local Smith exponent on exact regions
status: refereed
priority: high
date: 2026-10-14
round: attacks/round30-structure
uses: [S0100, S0420, S0425, S0544, S0710, S0562, S0662]
related: [S1908, S1909, S1920, S0663, S0562, S1902, S1905, S2161, S2162, S2163, S2260]
proofs: [attacks/round30-structure/22-cell-closure.md]
referees: [attacks/round30-structure/30-referee22-acell-pipeline.md, attacks/round36-referee/referee-N38.md]
superseded_by:
tags: [lattice, cells, multiplicity, smith, enlargement, round30]
statement_sha: 151b3e1d00b050c1
---

## Statement

Let $B=\{s_l=\tau_l\mathbf 1_{A_l}\}_{l\le M}$ be a finite family of unit-entry stabilizer states spanning $V\subseteq\mathbb Q(i)^{2^n}$ of multiplicity $\mu=\max_x|T(x)|$, where $T(x)=\{l:x\in A_l\}$. For $\emptyset\ne T\subseteq[M]$ let $A_T=\bigcap_{l\in T}A_l$, $\Omega_T=\{x:T(x)=T\}$, $B^{\rm cell}=\{\tau_l\mathbf 1_{A_T}:A_T\ne\emptyset,\ l\in T\}$ and $V^{\rm cell}=\mathrm{span}B^{\rm cell}$. For each realised $T$ ($\Omega_T\ne\emptyset$) let $N_T=(\tau_l(x))_{x\in\Omega_T,l\in T}$, $\rho_T=\mathrm{rank}N_T\le|T|\le\mu$, $\Lambda_T=N_TR^T$, $\epsilon_T=v_\varpi(d_{\rho_T}(N_T))$ the exponent of $\mathrm{tors}(R^{\Omega_T}/\Lambda_T)$, and $\epsilon_T(V)=\min\{e\ge0:\varpi^et|_{\Omega_T}\in\Lambda_T\ \forall t\in L_V\}\le\epsilon_T$. Then:
(i) $e(B^{\rm cell}):=\min\{e\ge0:\varpi^eL_V\subseteq L_{B^{\rm cell}}\}=\max_{T\ \rm realised}\epsilon_T(V)\le\max_{T\ \rm realised}\epsilon_T$; hence $r(V,V^{\rm cell})\le\max_{T\ \rm realised}\epsilon_T$.
(ii) $\epsilon_T\le s(\rho_T)\le\lfloor\rho_T\log_2\rho_T\rfloor-(\rho_T-2)$ ($\rho_T\ge2$, $s(1)=0$), with $s(2)=2$, $s(3)\le3$, $s(4)=5$; if all ratios $\tau_l/\tau_{l'}$ on $\Omega_T$ are real, $\epsilon_T\le s_{\mathbb R}(\rho_T)\le2\lfloor\frac{\rho_T}2\log_2\rho_T\rfloor-2(\rho_T-2)$, with $s_{\mathbb R}(2)=s_{\mathbb R}(3)=2$, $s_{\mathbb R}(4)=s_{\mathbb R}(5)=4$, $s_{\mathbb R}(6)=6$.
(iii) Consequently $\varpi^3L_V\subseteq L_{B^{\rm cell}}$ for every $B$ with $\mu\le3$, and $\varpi^{2\lceil\log_2\mu\rceil}L_V\subseteq L_{B^{\rm cell}}$ for every $B$ with real phase ratios and $\mu\le6$ (in particular $\varpi^2L_V\subseteq L_{B^{\rm cell}}$ for every real multiplicity-$3$ span, including all two-strand chains [[S0663]] of any length $L\ge1$).

## Description

Boolean Moebius inversion on the intervals $[\{l\},T]$ inside $\mathcal I(B)=\{T\ne\emptyset:A_T\ne\emptyset\}$: given $\varpi^et|_{\Omega_T}=\sum_{l\in T}f_l(T)\tau_l|_{\Omega_T}$ with $f_l(T)\in R$, setting $d_{l,T}=\sum_{l\in T'\subseteq T}(-1)^{|T\setminus T'|}f_l(T')\in R$ satisfies $\sum_{l\in T\subseteq T(x)}d_{l,T}=f_l(T(x))$ at every point $x$ in the support, so $\varpi^et=\sum_{T,l\in T}d_{l,T}\tau_l\mathbf 1_{A_T}\in L_{B^{\rm cell}}$. The reverse inequality follows by restricting any $L_{B^{\rm cell}}$ representation to $\Omega_U$.

Reading: in the cell closure all multi-flat carry propagation across cells ([[S0562]], [[S0663]]) is eliminated; the global quotient $L_V/(L_V\cap L_{B^{\rm cell}})$ decouples completely into single-cell quotients on $\Omega_T$. Part (ii) localises [[S0420]] and [[S0425]] to exact regions. Part (iii) proves [[S1908]] in the strong form with $L_{B^{\rm cell}}$ for $\mu\le3$ general and $\mu\le6$ real, and proves why [[S1909]](a) found $e(B^{\rm cell})=2$ on two-strand chains of every length $L$. At $\mu=4$ general, $e(B^{\rm cell})=5>4$ occurs on the $48$ single-flat pattern sets of [[S0425]] (where $B^{\rm cell}=B$ and $a_{\max}(V)=0$), so [[S1908]] at $\mu\ge4$ must use $L_S(V^{\rm cell})$ ([[S2101]]).

## Evidence

`attacks/round30-structure/22-cell-closure.md` Section 1.2 (Theorem 1.2) and Section 1.3 (Lemma 1.4, Corollary 1.5).

## History

- 2026-10-14 created in round 30 by route 22.
- 2026-10-14 refereed Correct by round 30 route 30 (attacks/round30-structure/30-referee22-acell-pipeline.md Section 1.1): Boolean Moebius inversion on I(B), pointwise evaluation on Omega_T, nonsingular submatrix reduction, and Smith/Hadamard bounds verified. Status set to refereed.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N38.md`): Correct. Moebius inversion both ways, Smith and Hadamard bounds, small values and (iii) all check; two-strand chains are real with $\mu\le3$ by S0562. |
- 2026-10-30 Referee N38: clause (iii) needs chains real of multiplicity at most 3. attacks/round36-referee/Y3-report.md.
