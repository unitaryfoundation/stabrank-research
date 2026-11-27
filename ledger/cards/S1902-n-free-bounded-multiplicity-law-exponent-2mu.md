---
id: S1902
aliases: [S1902]
kind: proposition
title: n-free bounded-multiplicity law - multiplicity mu gives relative exponent 2 mu at dimension 5^mu N, independent of the number of qubits
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round30-structure
uses: [S0100, S0825, S1722]
related: [S1723, S0824, S1901, S1903, S1726]
proofs: [attacks/round30-structure/15-multiplicity-form.md]
referees: [attacks/round30-structure/21-referee-15.md, attacks/round36-referee/referee-N51.md]
superseded_by:
tags: [relaxed, enlargement, multiplicity, atoms, round30]
statement_sha: 6acdaa68d5a04408
---

## Statement

Let $V$ be spanned by stabilizer states $\tau_l\mathbf 1_{A_l}$ ($l\le M$) of multiplicity $\le\mu$, and $N=\#\{\emptyset\ne T\subseteq[M]:\bigcap_{l\in T}A_l\ne\emptyset\}$. Then there is a stabilizer-spanned $V''\supseteq V$ with $\dim V''\le5^\mu N\le(5(M+1))^\mu$ and $\varpi^{2\mu}L_V\subseteq L_S(V'')$.

## Description

[[S1722]] with each ladder (cost $\lfloor n/2\rfloor+1$, exponent $0$) replaced by a half-sum (cost $2$, exponent $2$): with $\tau_l=\kappa_li^{\lambda_l}(-1)^{q_l}$ and $F=A_{T'}\cap\bigcap_{l\in T}\{\lambda_l=a_l\}$, $\mathbf 1_{F\cap\bigcap_{l\in T}\{q_l=b_l\}}=2^{-|T|}\sum_{S\subseteq T}\pm(-1)^{\sum_Sq_l}\mathbf 1_F$, real stabilizer states; then atom closure [[S0825]] and S1722's inclusion-exclusion. $4^{|T|}$ states per pair $T\subseteq T'$, $\sum_{\emptyset\ne T\subseteq T'}4^{|T|}=5^{|T'|}-1$. The point is the absence of $n$: by [[S0824]] exponent $\le1$ needs a factor $n$ already for one sieve pair, while bounded exponent at $n$-free dimension composes under tensor products ([[S1901]]); this is what makes the product law [[S1903]] uniform in the number of factors. The exponent $2\mu$ is linear in $\mu$, so this is not the multiplicity form [[S1726]]. Checked on random families ($n=4,5,6$, $\mu\le6$): never violated, and the true exponent was $\le2$ in every instance (`scripts/r30_15_fam.py`).

## Evidence

`attacks/round30-structure/15-multiplicity-form.md` Proposition 2.2, Section 5; `uv run --with numpy python scripts/r30_15_fam.py rand 5 8 4 6 2`, log `attacks/round30-structure/logs/r30_15_fam.log`.

## History

- 2026-10-10 created in round 30 by route 15.
- 2026-10-10 refereed Correct by round 30 route 21 (`attacks/round30-structure/21-referee-15.md` Section 3): atom values in $R$ without independence; inclusion-exclusion over $T\subseteq T'\subseteq T(x)$; $i^{\lambda+2q}=i^{a+2b}$ forces $\lambda=a$, $q=b$, so each set is a quadric level set on the flat $F$; the half-sum identity with $2^{|T|}$ a unit times $\varpi^{2|T|}$; the count $\sum_{\emptyset\ne T\subseteq T'}4^{|T|}=5^{|T'|}-1$; $V\subseteq V''$. Random-family runs re-executed (`r30_15_fam.py rand 4 6 3 5 1`, `rand 5 8 4 6 2`, `rand 5 10 6 4 7`): identical output, half-sum exponent $\le2$. Status set to refereed.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N51.md`): Correct. Half-sum identity, the count $5^{\lvert T'\rvert}-1$, $V\subseteq V''$ and $2^{\lvert T\rvert}\mathbf 1_a\in L_S(V'')$ all check, including dependent spanning sets. |
- 2026-10-31 Per attacks/round36-referee/referee-N51.md, S0710 is never invoked, since $r$ occurs in neither the Statement nor the proof of Proposition 2.2.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
