---
id: S47906
aliases: [S47906]
kind: theorem
title: "Quantitative planar stability gives approximate CCZ rank 2^(0.0582 k) at every error o(2^(-0.10175 k)/k)"
status: refereed
priority: normal
date: 2026-12-13
round: attacks/auto-S41800-projector-chain
uses: [S0001, S0040, S41561, S47900, S47903, S47904, S47905]
assumes: []
concludes: []
related: [S47901, S47824, S41802, S47908, S47911]
proofs: [attacks/auto-S41800-projector-chain/projector-paper.tex]
referees: [attacks/auto-S41800-projector-chain/referees.md#03-referee-s47906, attacks/auto-S41800-projector-chain/referees.md#04-referee-s47906]
superseded_by:
tags: [approximate-rank, asymptotic-spectrum, lower-bound, CCZ, planar-stability]
statement_sha: 6b8f5a44839f5a5c
---

## Statement

Assume a positive answer to [[S47901]]. Let $c_k=(CCZ|{+}{+}{+}\rangle)^{\otimes k}$ and let $\epsilon_k\ge0$ be a sequence with $\epsilon_k=o(2^{-0.10175k}/k)$. Then
$$\liminf_{k\to\infty}\frac{\log_2\chi_{\epsilon_k}(c_k)}{k}\ \ge\ 0.0582 .$$

## Description

The CCZ part of the manuscript's first theorem. Compared with [[S47824]] the rate goes from $1/64\approx0.0156$ to $0.0582$ and the error from $2^{-3k}$ to $2^{-0.10175k}/k$ up to $o(1)$; the price is the stronger input [[S47901]] in place of [[S47823]].

Proof outline (manuscript, Section 3). Target rectangle $x=0.6$. Choose $D\le\mathbb F_2^k$ of dimension $r=\lfloor0.2035k\rfloor$ with $\sum_{d\ne0}2^{-\lambda|d|}\le2^r((1+2^{-\lambda})/2)^k<1$ for $\lambda=4(1-y_u)/W_u$, $u=0.84$ (a random linear map does it in expectation). Apply [[S47905]] to an approximant $f$ of rank $R$: since $2^{r/2}(2k+1)\epsilon_k\to0$, the matrix $X=M-R_0$, $M=2^r\widehat U(\widehat U')^\dagger$, $R_0=\sum_{d\ne0}\sigma(d)S_d$, has relative Frobenius distance $o(1)$ to the identity. Two upper bounds, for every compatible planar system and every $0<\eta<1$:

- at $\eta S_u$ a swap of $|d|$ pairs has value $\eta[4k-4(1-y_u)|d|]$, so the sum inequality at width $\eta W_u$ gives $H_{u,\eta}(R_0)\le\eta[4k-4kL_x(u)-0.0001\,W_uk]$, because $1-\log_2(1+2^{-\lambda})-4L_x(u)/W_u>0.2036$;
- at the triangles of parameter $b=0.5$ each stabilizer term has value at most $\eta[2k-(1-b)(r-1)]$ ([[S47904]]), the $JR$ terms are summed at width $\eta(1+b)$, and the two factors are contracted at $O$, so $H_{b,\eta}(M)\le\eta[4k-2(1-b)(r-1)+2(1+b)\log_2(JR)]$.

By [[S47903]] both have a deficit linear in $k$ at the target as soon as $\log_2R\le0.0582k$, because $((1-b)\cdot0.2035-2L_x(b))/(1+b)>0.0582$. The sum inequality at $S_x$ then gives $\sup_HH_x(X)\le4k-\Omega(k)$, against $4k-o(1)$ from [[S47901]].

The two rectangles differ on purpose: narrowing the source triangle lowers the cost of a stabilizer term, widening the swap rectangle raises the saving per swap, and [[S47903]] compares both with the target.

## Evidence

`attacks/auto-S41800-projector-chain/projector-paper.tex`, Sections 2 and 3. The numerical inequalities are checked in `attacks/auto-S41800-projector-chain/verify_projector.py` (log: `attacks/auto-S41800-projector-chain/verify_projector.log`): $0.203646>0.2036$ and $0.058260>0.0582$.

## History

- 2026-12-13 carded from the projector version. The Statement is an implication from [[S47901]]; its conclusion has no card, so the reduction fields are empty and the fixed-error consequence is [[S47911]].
- 2026-12-13 refereed twice by fresh-context referees, both Correct (`attacks/auto-S41800-projector-chain/referees.md#03-referee-s47906`, `attacks/auto-S41800-projector-chain/referees.md#04-referee-s47906`). Both took [[S47903]], [[S47904]], [[S47905]] exactly as their cards state them and confirmed that the proof uses only binary labels, so every upper bound holds on the class of [[S47900]], and that the quantifiers are in the right order ($\eta$ fixed before $k$, the approximant and the system). Constants to $40$ digits: $0.2036459283>0.2036$ and $0.0582604307>0.0582$. Remarks: the linear deficits are about $9.6\cdot10^{-9}k$ and $4.1\cdot10^{-9}k$, so the contradiction bites only for $k$ of order $10^9$ (the Statement is asymptotic, and [[S47911]] uses it only in a limit); the sum inequality is used from the axioms of [[S41561]]. The implication is refereed; the hypothesis [[S47901]] is open, and because the reduction fields are empty the computed effective status does not show it.
