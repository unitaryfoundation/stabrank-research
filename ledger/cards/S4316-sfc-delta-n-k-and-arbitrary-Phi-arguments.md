---
id: S4316
aliases: [S4316]
kind: theorem
title: sfc(delta_{n,k}) = O_k(log n), so a bound valid for arbitrary Phi certifies at most O_k(log n)
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round37-referee
uses: [S0001, S0004]
assumes: []
concludes: []
related: [S0340, S0023, S4317, S4318]
proofs: [writeup/series/08_obstructions.tex, attacks/round37-referee/referee-R23.md]
referees: [attacks/round37-referee/referee-R37.md]
superseded_by:
tags: [Dicke, obstruction, closed-route, successor, round37]
lean:
statement_sha: f2ae240dfeccd693
---

## Statement

Let $\mathrm{sfc}(\delta_{n,k})$ be the least $r$ for which there are stabilizer states $s_1,\dots,s_r$ and a function $\Phi$ with $\delta_{n,k}(x)=\Phi(s_1(x),\dots,s_r(x))$ for every $x$. For $n\ge2$ and $1\le k\le n$, $\mathrm{sfc}(\delta_{n,k})\le m$ for every integer $m>e(k+2)((k+2)\ln n+\ln2)$. Consequently, if every representation $\delta_{n,k}=\Phi(s_1,\dots,s_r)$ with arbitrary $\Phi$ has $r\ge f(n,k)$, then $f(n,k)=O_k(\log n)$.

## Description

Corrected form of [[S0340]], Overclaimed in `attacks/round37-referee/referee-R23.md`.

What was wrong. Sentence 2 of S0340 was proved only for arguments valid for arbitrary $\Phi$, yet it wrote the input as the linear $\delta_{n,k}(x)=c\cdot\xi(x)$. That is the whole decomposition, and the linear bound $\chi(D^n_k)\ge\lceil(n-k+1)/2\rceil$ of S0311 starts from it and exceeds $O_k(\log n)$. "Argument" is not a formal object, so this is an overclaim, not a counterexample. It also dropped the "at most" of Note 8 Cor 4, and "certifies $\Omega(n)$" has no proof at $\delta_{n,k}$: Peleg, Shpilka, Volk Lemma 3.1 gives $y,z$ with $|y|\ne|z|$ and equal term values, which contradicts $H^{\otimes n}$ but not $\delta_{n,k}$, which vanishes on every other layer.

What changed. Sentence 1 is unchanged. The consequence is written as a statement about bounds valid for every $\Phi$. The Peleg, Shpilka, Volk clause leaves the Statement. What stands of it, for their own targets $H^{\otimes n}$, $R^{\otimes n}$ only (R23, from their Section 1.5, Lemma 3.1, Claims 3.3 and 3.4): the argument needs only that the target is a function of the term values, and it gives $\Omega(n)$ there, with threshold $r\le n/100$; $r<n/3$ is only where Claim 3.3 keeps positive dimension. The private pointers of S0340 are not needed.

Proof. Note 8, Theorem 3. Choose $m$ random coordinate subspaces $u_{S_t}$ with density $1/(k+2)$. A union bound over at most $2n^{k+2}$ pairs $(x,j)$ with $|x|\le k+1$, $j\notin\mathrm{supp}\,x$, each separated with probability $\ge1/(e(k+2))$, gives a family for which $Y(x)=\bigcap_{u_{S_t}(x)=1}S_t^c$ equals $\mathrm{supp}\,x$ when $|x|\le k+1$ and has size $\ge k+2$ otherwise. So $\delta_{n,k}(x)=1$ iff $|Y(x)|=k$, a function of the $m$ term values. The consequence: this representation has $r=m$, so $f(n,k)\le m$.

## Evidence

- `writeup/series/08_obstructions.tex`, Theorem 3 and Corollary 4.
- `attacks/round37-referee/referee-R23.md`, clauses that stand and notes on S0340. Literature: Peleg, Shpilka, Volk, arXiv 2106.03214.

## History

- 2026-10-31 created in round 37 by agent Y15 as the corrected form of S0340.
- 2026-10-31 Created as corrected form of S0340: sfc bound and a formal consequence for arbitrary $\Phi$, PSV clause moved to the Description; attacks/round37-referee/Y15-report.md.
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R37.md`): Minor. Union bound, $Y(x)$ and the consequence rechecked for every $1\le k\le n$. $\delta_{n,k}$ is defined neither in the sealed text nor in `uses`; read it as the indicator of $\Lambda_k$. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
