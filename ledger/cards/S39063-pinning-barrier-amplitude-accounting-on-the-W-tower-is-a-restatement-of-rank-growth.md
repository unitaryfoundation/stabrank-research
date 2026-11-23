---
id: S39063
aliases: [S39063]
kind: theorem
title: pinning barrier - on the W tower lambda_min of every decomposition is at most |T| (9/4m)^j, rank ratio = (4m/9) times theta ratio exactly, amplitude certificates are TG' at stall steps
status: refereed
priority: high
date: 2026-11-23
round: attacks/round59-bk-star
uses: [S0001, S0004, S39060]
assumes: []
concludes: []
related: [S38190, S38297, S38299, S38721, S38761, S38608, S39064, S39065]
proofs: [attacks/round59-bk-star/12-large-m-scalars.md]
referees: [attacks/round59-bk-star/15-referee-12.md]
superseded_by:
tags: [barrier, amplitude-accounting, conditioning, fidelity, extent, W-tower, norm-based]
lean:
statement_sha: daf8a70940e62e45
---

## Statement

Let $m\ge3$, $\chi_j=\chi(W_m^{\otimes j})$, $F_j=(\frac9{4m})^j$, and $\theta(\varphi)=1/(F(\varphi)\chi(\varphi))$ (notation of S39060).

(a) If $T$ is a linearly independent set of normalized stabilizer states and $\hat\varphi\in\mathrm{span}\,T$ is a unit vector with Gram matrix $G$, then $|T|\ge\lambda_{\min}(G)/F(\varphi)$ and $|T|\ge\lambda_{\min}(G)\,\xi(\varphi)$. In particular every such $T$ spanning $W_m^{\otimes j}$ has $\lambda_{\min}(G)\le|T|\,F_j$.

(b) For every $\Psi\ne0$ and $\ell\ge1$:
$$\frac{\chi(W_m^{\otimes\ell}\otimes\Psi)}{\chi(\Psi)}=\Big(\frac{4m}9\Big)^\ell\,\frac{\theta(\Psi)}{\theta(W_m^{\otimes\ell}\otimes\Psi)} .$$

(c) If some optimal decomposition $T$ of $W_m^{\otimes(j+1)}$ has $\lambda_{\min}(G_T)\ge(1+\delta)\chi_jF_{j+1}$, then $\chi_{j+1}\ge(1+\delta)\chi_j$. If $\chi_{j+1}<(1+\delta)\chi_j$, no optimal decomposition of $W_m^{\otimes(j+1)}$ has this property.

(d) Let $\Lambda_j$ be the largest $\lambda_{\min}(G_T)$ over optimal decompositions $T$ of $W_m^{\otimes j}$, and $\tau_j=\Lambda_j/(\chi_jF_j)$. Then $\tau_j\in(0,1]$ and
$$\frac{\chi_{j+1}}{\chi_j}=\frac{4m}9\cdot\frac{\Lambda_{j+1}}{\Lambda_j}\cdot\frac{\tau_j}{\tau_{j+1}} .$$

## Description

NORM-BASED barrier for line 12 of round 59 (large-$m$ scalars).

(a) is the frame bound: $\sum_t|\langle\hat t|\hat\varphi\rangle|^2\ge\lambda_{\min}(G)$ for $\hat\varphi$ in the range, and $\le|T|F(\varphi)$. It is the amplitude accounting $\chi\ge\lambda_{\min}\xi$.

(b) is exact because fidelity is exactly multiplicative under $\otimes W_m$ (S39060). So TG$'$ (S38190), TG$''$ (S38297) and PG$_\theta$ (S38299) are each equivalent, with the same constants, to a bound on the growth of $\theta$. A "relative amplitude law" in fidelity form is a restatement; with extent it is the same up to $(\frac{9(m+1)}{8m})^\ell$.

(c) An amplitude certificate at a stall step is TG$'$ itself, the pattern of S38721. Asking for certificates at every step is TG$'$ plus amplitude tightness at growth steps.

(d) A relative conditioning law $\Lambda_{j+1}\ge\kappa\Lambda_j$ gives only $\chi_{j+1}\ge\frac{4m\kappa}9\tau_j\chi_j$. So it needs both $\kappa>\frac{9(1+\delta)}{4m}$ and a lower bound on $\tau_j$, i.e. a certificate at height $j$.

Consequences:
- While $\chi_j<m^{2+\epsilon}$, every optimal tower decomposition has $\lambda_{\min}\le m^{2+\epsilon}(\frac9{4m})^j$, which is $m^{-\Omega(\log m)}$ at $j\asymp\log m$.
- The W-input of every amplitude argument is a fixed factor per block, and what remains is the rank ratio.
- The statement does not depend on the span, so near-magic skeleton spans are not distinguished. On $\mathrm{span}\{TT,ZT\,ZT\}$ (S38608) $\lambda_{\min}=1$ and $\tau\approx0.69$, with no growth.

## Evidence

`attacks/round59-bk-star/12-large-m-scalars.md` §1.4 (frame lemma, Theorem P) and §1.6 (calibration).

## History

- 2026-11-23 created in round 59 (wave 2, line 12).
- 2026-11-23 adopted into the ledger from round 59 (`attacks/round59-bk-star/`); refereed by attacks/round59-bk-star/15-referee-12.md (fixes listed there).
