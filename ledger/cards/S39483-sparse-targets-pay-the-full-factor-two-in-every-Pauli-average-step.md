---
id: S39483
aliases: [S39483]
kind: theorem
title: sparse targets pay the full factor 2 - every syndrome of a Pauli group H carries at most sigma_U(f)/|U| of the mass of f (U the translation part of H), so sparse residuals have rho at least 2(1 - 4 eps/3), and every certificate built from the Sinha-Lovitz identity with all leaves at depth at least L costs at least 2^(L-1) on targets with 2^(L+2) sigma D |H_Z| <= 2^n
status: refereed
priority: high
date: 2026-11-23
round: attacks/round60-skeleton-uncertainty
uses: [S0001, S2301, S2303, S39482]
assumes: []
concludes: []
related: [S2302, S3421, S4270, S4394, S4455, S4465, S39480, S39481]
proofs: [attacks/round60-skeleton-uncertainty/03-structured-elimination.md]
referees: [attacks/round60-skeleton-uncertainty/09-referee-03.md]
superseded_by:
tags: [barrier, quadratic-uncertainty-principle, block-elimination, sparsity, syndrome, NORM-BASED, round60]
lean:
statement_sha: b0862e9084b05f10
---

## Statement

Let $H$ be an abelian group of commuting Hermitian signed Paulis on $n$ qubits, not containing $-I$, acting on functions $f:\mathbb F_2^n\to\mathbb C$; write $g=\theta_gX^{u_g}Z^{w_g}$, $H_Z=\{g:u_g=0\}$, $U=\{u_g:g\in H\}$, $P$, $Q_g$, $\Pi_\chi$, $\rho$ as in S39482, and $\sigma_U(f)=\max_x|\mathrm{supp}f\cap(x+U)|$.
(a) $\|\Pi_\chi f\|^2\le\frac{\sigma_U(f)}{|U|}\|f\|^2$ for every character $\chi$ of $H$.
(b) If $\varepsilon=\sigma_U(f)/|U|\le\frac14$ and $u=(I-P)f$, then $\|Pf\|^2\le\varepsilon\|f\|^2$, $p_{\max}(u)\le\frac43\varepsilon$ and $\rho(u)\ge2(1-\frac43\varepsilon)$.
(c) $\mathrm{supp}\,Q_gf\subseteq\mathrm{supp}f\cup(\mathrm{supp}f+u_g)$; hence $\sigma_{U'}(Q_gf)\le2\sigma_{U'}(f)$ for every subspace $U'$.
(d) Consider a rooted tree with vectors $f_\nu$, $f_{\rm root}=f_0$, in which each internal node $\nu$ has a group $H_\nu$ as above and children $f_{\nu g}=Q_gf_\nu$ ($g\in H_\nu$), and values $c_\nu$ with $c_\nu\ge2\,\mathbb E_{g\in H_\nu}c_{\nu g}$ at internal nodes and $c_\nu\ge\|f_\nu\|$ at all nodes. Suppose every leaf with $f_\nu\ne0$ has depth $\ge L$ and every internal node at depth $\ell<L$ has $2^\ell\sigma_{U_\nu}(f_0)\le2^{\ell-L-2}|U_\nu|$. Then $c_{\rm root}^2\ge2^{L-1}\|f_0\|^2$.

## Description

Barrier on the step-cost lever of S39480 for the uncertainty problem. In the Clifford proof of S2303(2) for $\mathrm{diag}(g)$ every cluster code contains the diagonal group $\{Z^w\otimes Z^w\}$, so the elimination acts on diagonals as a Weyl group on functions (S4270): this card applies, with $H_Z=\{I\}$ ("graph type") for every cluster of full-support phases and on all Regime I/II runs of S4394(B). Every certificate built from the S-L identity (S2301(1), or its deficit form S2302, S4394; adaptive or not; the deficit factors only enlarge $c_\nu$) satisfies the hypotheses of (d). For a target of support $\sigma_0$ and codes of dimension $D_\nu=2^n/|H_\nu|$, the depth condition reads $L+2+\log_2\sigma_0+\log_2D_\nu+\log_2|H_{Z,\nu}|\le n$, which is the regime in which a depth-$L$ certificate can still contradict sparsity ($c^2/\|f_0\|^2$ must stay below about $2^n/\sigma_0$). There each level costs $2(1-O(2^{\ell-L}))$: residual-adaptive accounting gains at most a factor 2 over S-L's $\rho=2$, and "eliminate $r$ terms at cost $1+O(1/r)$" is impossible for these steps. A gain must come from shallow trees: large clusters with small hulls (S39486) or early near-orthogonal termination. The mechanism is the uncertainty principle on $U$ itself: a function sparse on $U$-cosets has a flat $U$-Fourier transform, i.e. spread syndromes.

Proof. (a) Each $g$ preserves functions on a coset $c=x+U$; $H_Z$ acts there by scalars ($u_g\cdot w_{g'}=0$ for $g'\in H_Z$); a joint eigenvector $\varphi$ on $c$ has $|\varphi(y+u)|=|\varphi(y)|$ for $u\in U$, so the $\chi$-eigenspace on $c$ is spanned by one $e$ with $|e|\equiv1$, and $|\langle e,f|_c\rangle|^2/|U|\le|\mathrm{supp}f\cap c|\,\|f|_c\|^2/|U|$; sum over cosets. (b) $\|(I-P)f\|^2\ge(1-\varepsilon)\|f\|^2$, $\Pi_\chi u=\Pi_\chi f$ for $\chi\ne1$, then S39482(b). (c) $(Q_gf)(y)=\frac12(f(y)-\theta(y)f(y+u_g))$. (d) By (c), $\sigma_{U_\nu}(f_\nu)\le2^\ell\sigma_{U_\nu}(f_0)$; induct $c_\nu\ge\beta_\ell\|f_\nu\|$ from $\beta_L=1$ with $\beta_\ell^2=2(1-\frac43\varepsilon_\ell)(1-\varepsilon_\ell)\beta_{\ell+1}^2$, $\varepsilon_\ell\le2^{\ell-L-2}$; $\prod_{j\ge3}(1-\frac432^{-j})(1-2^{-j})>0.54$.

Scope: steps of S-L type only; the telescoping step of S4465 and the separator bound S4452 are not covered.

## Evidence

`attacks/round60-skeleton-uncertainty/03-structured-elimination.md` §1.4 (Theorem D).

## History

- 2026-11-23 created in round 60 by line 03 (structured block elimination).
- 2026-11-24 adopted into the ledger from round 60 (`attacks/round60-skeleton-uncertainty/`); refereed by attacks/round60-skeleton-uncertainty/09-referee-03.md (fixes listed there).
