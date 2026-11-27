---
id: S1365
aliases: [S1365]
kind: proposition
title: the exponent profile does not control lambda_min of the Gram matrix - shallow lattice-maximal bases with lambda_min = M^(-1.77), deep ones with lambda_min near 1
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round29-depth
uses: [S0100, S1360, S4181]
assumes: []
concludes: []
related: [S0123, S0124, S0125, S0340, S0726]
proofs: [attacks/round29-depth/38-hybrid-archimedean.md]
referees: [attacks/round29-depth/39-referee-38.md]
superseded_by:
tags: [archimedean, gram, 2-adic, counterexample, round29]
lean:
statement_sha: 341963e8dd39e672
---

## Statement

(i) For every $n$, the basis $B_1^{\otimes n}$ of $\mathbb Q(i)^{2^n}$, $B_1=\{\mathbf e_0,\mathbf e_0+\mathbf e_1\}$, is lattice-maximal with all elementary divisors $0$, and its normalised Gram matrix has $\lambda_{\min}(\hat G)=(1-2^{-1/2})^n=M^{\log_2(1-2^{-1/2})}$, $M=2^n$, $\log_2(1-2^{-1/2})=-1.771\ldots$. (ii) For every even $d\ge4$ and every flat $E$ of dimension $d$ with a bent quadratic $q$ on $E$, the basis $\{\mathbf 1_E,(-1)^q\mathbf 1_E\}$ of its span $V$ has $a_{\max}(V)=2$ and $\lambda_{\min}(\hat G)=1-2^{-d/2}$. Hence no inequality $\lambda_{\min}(\hat G)\ge f(\text{profile},M)$ with $f$ polynomial in $M$ of exponent $>-1.77$ holds for lattice-maximal bases with profile $0$, and positive lattice depth does not force small $\lambda_{\min}$.

## Description

(i) $S=\begin{pmatrix}1&1\\0&1\end{pmatrix}^{\otimes n}$ is unimodular, so $L_B=\mathbb Z[i]_{(1+i)}^{2^n}=L_V$; $\hat G_1$ has eigenvalues $1\pm2^{-1/2}$ and eigenvalues multiply under $\otimes$. (ii) $\langle\mathbf 1_E,(-1)^q\mathbf 1_E\rangle=\pm2^{d/2}$ for bent $q$, so $\hat G$ has off-diagonal $\pm2^{-d/2}$; $a_{\max}=2$ is the same-flat real sign pair of [[S0110]] (the sieve pair of [[S0726]], profile $[0,2]$). The only link between Smith exponents and conditioning is the determinant ([[S1360]]): $\lambda_{\min}(\hat G)\ge\det\hat G\,M^{1-M}\ge2^{\ell(B)-\sum d_l}M^{1-M}$. So the Gram-conditioning criterion of [[S0340]] (Proposition 5: $\lambda_{\min}\ge cr^{-\beta}$, $\beta<\frac12$, for some minimal decomposition) cannot be supplied by $2$-adic depth information. Also the Pauli-$Z$ basis of $\mathbb Q(i)^{2^n}$ has $\hat G=I$ and $\ell(B)=n2^n$ (not lattice-maximal; $V$ itself has profile $0$). In (ii), $d\ge4$ is needed: a bent $q$ on a $2$-flat is a product of two affine functions up to a constant, one level set is a point, and $a_{\max}=0$ ([[S0110]](iii); exact: three rays, exponents $[0,0]$). Depth at the log scale with good conditioning: by [[S0123]], [[S0124]] the $m$-th tensor power of a pair in (ii) is a basis with $a_{\max}=2m=2\log_2M$ (as for the sieve tower [[S0125]]) and $\lambda_{\min}(\hat G)=(1-2^{-d/2})^m=M^{\log_2(1-2^{-d/2})}$, which is $\ge M^{-\eta}$ for any $\eta>0$ once $d$ is large; exact at $d=4$, $m=2$ ($a_{\max}=4$, $\lambda_{\min}=\frac9{16}$, `scripts/r29_39_gram.py`).

## Evidence

`attacks/round29-depth/38-hybrid-archimedean.md` 2.2.

## History

- 2026-10-10 created in round 29 by route 38.
- 2026-10-10 refereed Correct after fixes by round 29 route 39 (`attacks/round29-depth/39-referee-38.md` §S1365; exact checks `uv run --with numpy python scripts/r29_39_gram.py 6`: $\lambda_{\min}=(1-2^{-1/2})^n$ and $\ell(B)=0$ for $n\le6$; sieve pairs at $d=2,4,6$). Fixes before first build. Statement (ii): "for every even $d\ge2$" made "for every even $d\ge4$", because at $d=2$ the claim $a_{\max}(V)=2$ is false ($a_{\max}=0$). Last clause: "large lattice depth does not force small $\lambda_{\min}$" made "positive lattice depth ...", since only $a_{\max}=2$ is proved. Description: the $d=2$ exception and the tensor-power remark added; S0123, S0124, S0125 added to `related`. Status set to refereed.
- 2026-10-30 Edge S0110 re-pointed to S4181: clause (iii) at bent $q$, $d\ge4$, where neither $q$ nor $q+1$ is a product; see attacks/round36-referee/Y2-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
