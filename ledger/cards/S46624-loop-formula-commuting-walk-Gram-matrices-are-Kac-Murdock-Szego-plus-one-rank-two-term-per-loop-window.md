---
id: S46624
aliases: [S46624]
kind: theorem
title: loop formula - the Gram matrix of a commuting rotation walk is a Kac-Murdock-Szego matrix plus one trace-free rank-two term per loop window, so at most J eigenvalues lie below 3 - 2 sqrt 2, vectors with a good component of weight eta have Psi_2 >= (3-2 sqrt 2)^4 eta^4 L^(-5), and loop rank delta gives Psi_2 >= K_1(2^delta L)^(-3)/81
status: refereed
priority: normal
date: 2026-12-07
round: attacks/auto-S42226-walk-reduction
uses: [S46623, S46060, S44140, S44100, S41400]
related: [S42226, S4580, S40641, S45420]
proofs: [attacks/auto-S42226-walk-reduction/README.md#01-agent-walks]
referees: [attacks/auto-S42226-walk-reduction/referees.md#05-referee-s46624]
superseded_by:
tags: [stabilizer-renyi, rotation-walks, full-support, conditioning, NORM-BASED]
lean:
statement_sha: bde66a07d23e6f40
---

## Statement

Take the normal form of [[S46623]](1), with the phases $\omega_t$ removed, and states $g_0,\dots,g_{L-1}$ on $r$ qubits. Define:
- $\delta=L-1-r$ and $\nu_u=i^{\epsilon_u}$, $\beta_u=\frac{1+\nu_u}2$;
- the loop space $C^\perp=\{h\in\mathbb F_2^{L-1}:\sum_uh_ua_u=0\}$, of dimension $\delta$; a loop is a nonzero $h\in C^\perp$;
- for a loop $h$: $\ell_h=\min\mathrm{supp}\,h$, $\rho_h=\max\mathrm{supp}\,h+1$, and $\gamma_h=\prod_{u\in[\ell_h,\rho_h)}\frac{1+(-1)^{h_u}\nu_u}2$;
- $p_\ell(s)=\mathbf 1[s\le\ell]\prod_{u\in[s,\ell)}\beta_u$ and $q_\rho(t)=\mathbf 1[t\ge\rho]\prod_{u\in[\rho,t)}\beta_u$.

1. The Gram matrix $G_{st}=\langle g_s|g_t\rangle$ is
   $$G=K+\sum_{h\in C^\perp\setminus0}\big(\gamma_hp_{\ell_h}q_{\rho_h}^T+(\gamma_hp_{\ell_h}q_{\rho_h}^T)^*\big),$$
   with $K_{st}=\prod_{u\in[s,t)}\beta_u$ for $s\le t$ and $K_{ts}=\overline{K_{st}}$. Moreover:
   - $K$ is the Kac-Murdock-Szego matrix of [[S46060]] with parameter $2^{-1/2}$, up to a diagonal unitary, with spectrum in $[3-2\sqrt2,3+2\sqrt2]$;
   - $|\gamma_h|=2^{-(\rho_h-\ell_h)/2}$ and $\|p_\ell\|^2,\|q_\rho\|^2<2$.
2. Let $J$ be the number of pairs $(\ell,\rho)$ with $\sum_{h:\ell_h=\ell,\rho_h=\rho}\gamma_h\ne0$. Then $J\le\min(2^\delta-1,\binom L2)$, and at most $J$ eigenvalues of $G$ lie below $3-2\sqrt2$.
3. Let $V_{\rm good}$ be the image under $c\mapsto\sum_tc_tg_t$ of the eigenvectors of $G$ with eigenvalue at least $3-2\sqrt2$. Every unit $f$ in the span with $\|P_{V_{\rm good}}f\|^2\ge\eta$ has $\Psi_2(f)\ge(3-2\sqrt2)^4\eta^4L^{-5}$.
4. Every unit $f$ in the span has $\Psi_2(f)\ge\frac1{81}K_1(2^\delta L)^{-3}$, with $K_1(k)=2^{24\log_2(2k)\log_2(6k\log_2(2k))}$ the frame size of [[S44100]] for product states. Also $\Psi_2(f)\ge2^{-r}$.

## Description

**What it shows.** In a commuting walk, every ill-conditioned direction comes from a loop, a linear dependence among the steps. A vector with super-polynomially small $\Psi_2$ must lie almost entirely in a subspace of dimension at most $J$.

**Relation to other cards.** The bound of part 4 is not new: the frame size of [[S45420]](3) with $d=\delta$ on the staircase chain, combined with [[S44140]](1), gives the same bound. The new content is parts 1 to 3.

**Not covered.** That loop subspace is not controlled. Part 4 is quasi-polynomial only when $\delta=O(\log L)$, and its constant is about $72$, far above the threshold of S46621. With $\delta=0$, part 3 gives a polynomial bound.

**Proof** (`README.md#01-agent-walks`, Theorem C, Addenda C1 and C2, Corollary D; NORM-BASED).
- *Lift:* a CNOT-type Clifford maps $g_t\otimes|0^\delta\rangle$ to $2^{\delta/2}\Pi_C\sigma_t$, with $\sigma_t$ a staircase product list and $\Pi_C=2^{-\delta}\sum_{h\in C^\perp}Z^h$. Expanding the entries qubit by qubit gives part 1.
- *Part 2:* each window term is Hermitian, trace-free and of rank at most $2$, so it has at most one negative eigenvalue. Weyl's inequality finishes.
- *Parts 3 and 4:* the frame-Renyi inequality [[S44140]](1). Part 4 applies it to the frame of [[S44100]] for the $2^\delta L$ product states $Z^h\sigma_t$.

## Evidence

Proof file above.

## History

- 2026-12-07 proved by agent B (claim S42226, run 95, PR 196).
- 2026-12-07 refereed by a fresh-context referee (`05-referee-S46624.md`): Correct, no required fixes. The referee recomputed every constant: the lift and the entry formula, the KMS spectrum, the Weyl step of C1, the bound of C2, and part 4 with the floor $2^{-r}$.
  - Parts 1 to 3 are new against [[S46060]] and [[S44140]]. The bound of part 4 also follows from [[S45420]](3) with [[S44140]](1); noted in the Description.
  - Optional fixes applied: [[S45420]] added to `related`, and the wording of the loop space.

  Status refereed.
