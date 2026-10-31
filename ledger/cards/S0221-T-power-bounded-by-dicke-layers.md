---
id: S0221
aliases: [S0221]
kind: proposition
title: chi(T^n) <= (n+1) max_k chi(D^n_k): Dicke layers and T-powers are exponent-equivalent
status: refereed
date: 2026-10-02
round: attacks/round25-exchange
uses: [S0001, S0004, S0302]
related: [S0043, S0220, S0042, S0023, S0045, S0304]
proofs: [attacks/round25-exchange/07-referee-S0043.md]
tags: [Dicke, transfer, T-state]
referees: [attacks/round36-referee/referee-N46.md]
statement_sha: 5c8426fdad560af8
---

## Statement

$T^{\otimes n}=2^{-n/2}\sum_{k=0}^n\omega^k\,\mathbf 1_{\Lambda_k}$ with $\omega=e^{i\pi/4}$, hence $\chi(T^{\otimes n})\le\sum_{k=0}^n\chi(D^n_k)\le(n+1)\max_k\chi(D^n_k)$. Together with [[S0220]] ($\chi(D^n_k)\le\chi(T^{\otimes m})$ for all $k$ and $m\ge28n$): $\chi(T^{\otimes n})$ is exponential in $n$ iff some Dicke layer $\chi(D^n_k)$ is exponential in $n$, and the exponents satisfy $c_T\le c_{\mathrm{sym}}\le28c_T$.

## Description

Found by referee 07 while checking the exact transfer. The first inequality is the trivial direction (expand $T^{\otimes n}$ by weight); the second is the postselected counter circuit of [[S0220]]. Consequence for the Dicke draft: Problem prob:csym reduces to the constant; the "$2^{\tilde\Omega(\sqrt m)}$" sentence of Cor. transferDicke is superseded (an exact $\chi(D^n_k)=2^{\Omega(n)}$ at any $k$ gives $\chi(T^{\otimes m})=2^{\Omega(m)}$ outright). For the project goal nothing changes: polynomial exponents transfer through [[S0043]] with loss only in the constant $m\le28n$.

## Evidence

`attacks/round25-exchange/07-referee-S0043.md` §8 (Prop 8.1); coordinator re-derived the expansion (trivial). Paper items pending: add Thm 4.1 / Prop 8.1 to the transfer section; reword Cor. transferDicke; note $c_{\mathrm{sym}}\le28c_T$.

## History

- 2026-10-02 card created by the coordinator from referee 07's Prop 8.1.
- 2026-10-03 `uses` re-pointed from [[S0220]] to [[S0302]] (S0220 deprecated): S0302 with monotonicity of $\chi(T^{\otimes m})$ in $m$ gives $\chi(D^n_k)\le\chi(T^{\otimes m})$ for all $m\ge4n-4$, in particular for $m\ge28n$, and $c_{\mathrm{sym}}\le4c_T\le28c_T$. The sharp form of the exponent sandwich is [[S0304]].
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N46.md`): Minor. Identity, sum bound, exponential equivalence follow from Thm 4.1 and Lemma 1.4. $c_T$, $c_{\mathrm{sym}}$ are undefined in the sealed text; with S0300 the sandwich holds in one line. |
