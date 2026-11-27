---
id: S4361
aliases: [S4361]
kind: theorem
title: Certificate polynomial slicing on flats of a parity sub-hull with the visible pieces defined by the certificate
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round38-prove
uses: [S3700, S3701, S3760, S3761, S3970, S3972, S3981, S3987]
assumes: []
concludes: []
related: [S3385, S4012, S4015, S4362, S4363]
proofs: [attacks/round38-prove/P05-note.md#s4361]
referees: [attacks/round38-prove/referee-Q09.md]
superseded_by:
tags: [Dicke, phantom-immunity, unit-modulus-indicator, singleton-pinned, reed-muller, successor, round38]
lean:
statement_sha: 5d77685acbdd73db
---

## Statement

In the setting of [[S3760]], [[S3970]], [[S3987]], let $T$ be active, $\Omega_{T,a}^\circ\ne\emptyset$, $x_0\in\Omega_{T,a}^\circ$, let $E$ be an affine flat with $x_0\in E\subseteq F_*(T,a)$, and let $I=\{l_1,\dots,l_m\}\subseteq T$, $m\ge1$, and $b_{l_j}\in\mathbb C$ with $g_T^H|_E=\sum_jb_{l_j}\tau_{l_j}|_E$. Put $\hat q:=(\hat q_{12},\dots,\hat q_{1m}):E\to\mathbb F_2^{m-1}$, and for $q\in\{0,1\}^{m-1}$ put $\Sigma^\flat(q):=\sum_{j=2}^mq_jb_{l_j}\zeta_{1j}^*$,
$$\mathcal Z:=\{q:\Sigma^\flat(q)=\tfrac12\eta_0\},\qquad\mathcal N:=\{q:\Sigma^\flat(q)\in\mathcal U(\eta_0)\}.$$
A certificate is a function $\psi:\mathbb F_2^{m-1}\to\mathbb F_2$ with $\psi(0)=1$ and $\psi|_{\mathcal Z}=0$. Let $t$ be its degree as a polynomial, and put $f_\psi:=\psi\circ\hat q$ on $E$,
$$\mathcal N_\psi:=\{l'\in H\setminus T:f_\psi\not\equiv0\text{ on }(E\cap A_{l'})\setminus U_{\le T_*}\},\qquad U_\psi:=\bigcup_{l'\in\mathcal N_\psi}(E\cap A_{l'}).$$

1. $\mathbf 1_{\mathcal N}$ is a certificate of degree $\le m-1$, and $f_{\mathbf 1_{\mathcal N}}=P_T^{\in\mu_4}|_E$.
2. For every certificate $\psi$ and every affine flat $F$ with $x_0\in F\subseteq E$,
$$\big|F\cap(U_{\le T_*}\cup U_\psi)\big|\ge2^{\dim F-2t}-|F\cap\Lambda_k|.$$
3. If $E\cap\Lambda_k=\{x_0\}$, then for every such $F$, with $d'=\dim F$:
   - (a) $|F\cap(U_{\le T_*}\cup U_\psi)|\ge2^{d'-2t}-1$;
   - (b) $\sum_{l'\in\mathcal N_\psi\cup L,\ F\cap A_{l'}\ne\emptyset}2^{-\mathrm{codim}_F(F\cap A_{l'})}\ge2^{-2t}-2^{-d'}$;
   - (c) if $F\cap(U_{\le T_*}\cup U_\psi)=\emptyset$, then $f_\psi|_F=\delta_{x_0}$ and $d'\le2t$.
4. If $E\cap\Lambda_k=\{x_0\}$ and $\psi=\mathbf 1_{\mathcal N}$, then in (c) also $P_T^{\in\mu_4}|_F=\delta_{x_0}$. With $I=I_E(T)$ of [[S3972]] this gives $d'\le2(\rho_{\mathrm{eff}}(T,E)-1)$. Pieces $l'$ with $(E\cap A_{l'})\setminus U_{\le T_*}\subseteq A_{T'}$, for $T'$ of the types of [[S3981]], [[S3700]], [[S3701]], do not lie in $\mathcal N_{\mathbf 1_{\mathcal N}}$.

## Description

Successor of S3385, clauses 1, 3 and the last line of its $b^*$. It replaces the branch argument by one polynomial. A certificate is a low-degree polynomial on the hull that is $1$ at the anchor and vanishes at every unpunctured zero of $g_T^H$. A piece is visible exactly when the certificate does not vanish on it. Then the slicing, the Kraft bound and the point-indicator identity are the Reed-Muller distance applied to one polynomial.

What was wrong with S3385. $\hat q_{\mathrm{lock}}$ is undefined and Branch A depends on the slice, so $\mathcal N_{\mathrm{vis}}(T)$ is not a function of $T$. The case $P_T^{\in R^\times}|_E\equiv1$, $b^*=0$, is false read top-down: an explicit decomposition in the note has a 2-cell at $e_1=e_2=1$ and a phantom third piece of coefficient $3i$, with $g_T^H=(1,-3i)$ on a pinned line and no visible piece. Branch A at $e_1=2$ gave no punctures. The deep rows are in [[S4362]].

The choice of $\psi$ is a trade: a lower degree gives more visible pieces. $\psi=\mathbf 1_{\mathcal N}$ gives the phantom-immune set with $b=2(m-1)$; $\psi\equiv1$, allowed when $\mathcal Z=\emptyset$, gives $b=0$ with every piece visible.

## Evidence

`attacks/round38-prove/P05-note.md`, sections S3385 and S4361.

## History

- 2026-10-31 created in round 38 by agent P05 as successor of S3385.
- 2026-10-31 round 38 referee (`attacks/round38-prove/referee-Q09.md`): Minor. Clauses 1-3 and the degree bound in 4 rederived. Last sentence: "types" must mean the cases where those cards conclude $P_T^{\in\mu_4}\equiv0$ on $A_{T'}$; S3700 has a condition. Repair in notes. |
- 2026-10-31 Created as successor of S3385; see attacks/round38-prove/P05-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
