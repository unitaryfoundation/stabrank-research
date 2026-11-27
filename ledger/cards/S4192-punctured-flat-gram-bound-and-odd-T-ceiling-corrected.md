---
id: S4192
aliases: [S4192]
kind: theorem
title: Punctured-flat Gram identity and bound and odd-|T| ceiling on non-flat cells, without the claims on k and r = 1
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round36-referee
uses: [S0100, S0423, S0424, S2100, S4241]
assumes: []
concludes: []
related: [S2165, S1908, S2108, S2160, S2162, S2163, S2220, S2221]
proofs: [attacks/round30-structure/25-single-flat-thin-cells.md, attacks/round36-referee/referee-N41.md, attacks/round36-referee/Y3-note.md#n3]
referees: [attacks/round36-referee/referee-N43.md]
superseded_by:
tags: [non-flat-cell, punctured-flat, Gram-matrix, smith-normal-form, S1908, round36]
lean:
statement_sha: e1b4b40cba7fb70b
---

## Statement

Let $\Omega_T=A_T\setminus\bigcup_{j=1}^rH_j$ be a realised non-flat cell of rank $\rho_T\le|T|\le\mu-1$, where the $H_j\subsetneq A_T$ are proper affine subflats of $A_T\cong\mathbb F_2^d$, and let $\overline\Lambda_T$ be the saturation of $\Lambda_T$ in $R^{\Omega_T}$.

1. **(Subset restriction.)** If $S\subseteq\Omega_T$ is any subset with $\mathrm{rank}(N_T|_S)=\rho_T$, then $\epsilon_T(V)\le\epsilon_T\le\epsilon(N_T|_S):=v_\varpi(d_{\rho_T}(N_T|_S))$. If $r=1$ and $H_1$ is a hyperplane of $A_T$, then $S=\Omega_T$ is an affine flat. If $S$ is an affine subflat and $|T|=5$ (arbitrary $\mu_4$ phases), then $\epsilon_T\le6$. If $S$ is an affine subflat on which all ratios $\tau_l/\tau_{l'}$ are $\mu_4$ constants times $\pm1$-valued affine characters, then $\epsilon_T\le2\lceil\log_2\rho_T\rceil\le2\lceil\log_2(\mu-1)\rceil$.
2. **(Gram identity and bound.)** Let $F\subseteq A_T$, $|F|=2^k$, be an affine subflat with $\sum_{x\in F}\overline{\tau_{l_0}(x)}\tau_l(x)=2^k\delta_{l,l_0}$ for all $l,l_0\in T$, and suppose $S=F\setminus\Omega_T=\{x_1,\dots,x_s\}\subsetneq F$, $s\ge1$. Let $G_S\in R^{s\times s}$ have entries $(G_S)_{i,j}=\sum_{l\in T}\tau_l(x_i)\overline{\tau_l(x_j)}$. For $y=\sum_{l\in T}c_l\tau_l|_{\Omega_T}\in\overline\Lambda_T$ put $\widehat y(x)=\sum_{l\in T}c_l\tau_l(x)$ and $r_{l}=\sum_{x\in F\setminus S}\overline{\tau_{l}(x)}y(x)\in R$. Then
$$2^kc_{l_0}=r_{l_0}+\sum_{j=1}^s\overline{\tau_{l_0}(x_j)}\,\widehat y(x_j),\qquad (2^kI_s-G_S)\,\widehat y_S=\Big(\sum_{l\in T}r_l\tau_l(x_i)\Big)_{i\le s}\in R^s,$$
and if $\det(2^kI_s-G_S)\ne0$, then
$$\epsilon_T(V)\le\epsilon_T\le2k+v_\varpi\big(d_s(2^kI_s-G_S)\big)\le2k+v_\varpi\big(\det(2^kI_s-G_S)\big).$$
3. **(Single-point puncture.)** In (2) let $F\setminus\Omega_T=\{x_*\}$. If $2^k\ne|T|$, then $\epsilon_T\le2k+2v_2(2^k-|T|)$. If $|T|$ is odd and $k\ge1$, then $\widehat y(x_*)\in R$ and $\epsilon_T(V)\le\epsilon_T\le2k$; in particular $\epsilon_T\le2\lceil\log_2|T|\rceil$ when $k=\lceil\log_2|T|\rceil$. If $k>\lceil\log_2|T|\rceil$ and all ratios $\tau_l/\tau_{l'}$ on $F$ are $\mu_4$ constants times $\pm1$-valued affine characters, then $\epsilon_T\le2\lceil\log_2|T|\rceil$.

## Description

Successor of [[S2165]], refuted by referee N41. Dropped:

- The parenthetical "whenever $r=1$ and $\mathrm{rank}(N_T|_{A_T\setminus H_1})=\rho_T$" in clause 1. Example: $n=3$, $A=\{x_3=0\}$, $\tau=(1,(-1)^{x_1},(-1)^{x_2})$, $s_4=\mathbf 1_{\{x_1=x_2=0\}}$: $\Omega_T$ has three points and rank $3$, and no flat in it has rank $3$.
- The bound "$k\le\lceil\log_2|T|\rceil$" for pairwise orthogonal flats. [[S0423]] gives one-against-rest separation only. Example: $S=\{0,e_1,e_2,e_3,e_4,1111,e_1+e_2\}\subset\mathbb F_2^4$, $\tau_a=(-1)^{a\cdot x}$: every orthogonal flat has $k=4$, so "$\epsilon_T\le2k\le2\lceil\log_2|T|\rceil$" fails in its last step.

Added: clause 1 for any subset, not only flats, which is what route 25 Proposition 3.1(a) proves and what [[S2485]] uses; the exact identity in clause 2, which is what [[S2220]] and [[S2482]] cite as "S2164(2)", though [[S2164]] as sealed has no such clause; and the end bound for true characters at large $k$. The isotropic clause is now stated by its meaning, characters up to constants.

Proof. (1) Row restriction: $\ker(N_T|_S)=\ker N_T$ by the rank hypothesis, so $\varpi^{\epsilon(N_T|_S)}y\in\Lambda_T$. For $|T|=5$: [[S2161]] if $\rho_T=5$, [[S2100]](ii) with $s(4)=5$ otherwise. Characters: [[S0424]], [[S0423]]. (2) Split $2^kc_{l_0}=\sum_{x\in F}\overline{\tau_{l_0}(x)}\widehat y(x)$ over $F=(F\setminus S)\sqcup S$, multiply by $\tau_{l_0}(x_i)$ and sum over $l_0$. (3) $G_S=(|T|)$; for the last claim see `attacks/round36-referee/Y3-note.md`, N3.

## Evidence

- `attacks/round30-structure/25-single-flat-thin-cells.md`, Proposition 3.1, Theorem 3.2.
- `attacks/round36-referee/referee-N41.md`, S2165: examples and clauses that stand.
- `attacks/round36-referee/Y3-note.md`, N3.

## History

- 2026-10-30 created in round 36 by agent Y3 as the successor of S2165.
- 2026-10-30 Created by Y3 as the successor of S2165. attacks/round36-referee/Y3-report.md.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N43.md`): Correct. Row restriction, the Gram split, the $s=1$ case and the coset argument for $k>\lceil\log_2|T|\rceil$ all check; $|T|=5$ rests on S2161 and S2100(ii). |
- 2026-10-31 Clause 1 at $|T|=5$ uses the first display on an affine subflat, kept in S4241; attacks/round36-referee/Y8-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
