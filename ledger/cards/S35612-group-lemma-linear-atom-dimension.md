---
id: S35612
aliases: [S35612]
kind: lemma
title: group lemma with linear atom dimension - in a cancelling group of K odd states every atom holding a nonzero triple has flat dimension at most K + 2|S| + 2; N(2) <= 177, N(3) <= 814
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round53-pg
uses: [S0001, S34131, S34550]
assumes: []
concludes: []
related: [S34730, S35611, S35223, S34731]
proofs: [attacks/round53-pg/12-uncertainty-giant-webs.md]
referees: [attacks/round53-pg/15-referee-12.md]
superseded_by:
tags: [Dicke, third-layer, junk, cancellation, group-lemma]
lean:
statement_sha: 798f34f8053e5f51
---

## Statement

Let $G$ be a set of $K$ stabilizer states supported in the odd-weight strings of $\mathbb F_2^n$, with nonzero coefficients $c_t$, such that $f=\sum_{t\in G}c_tt$ vanishes on $E=\{x:|x|\equiv3\ (4),\ |x|\ge7\}$. If $y$ is a weight-3 string with $f(y)\ne0$ and $S=\{t\in G:y\in\operatorname{supp}t\}$, then $\dim\bigcap_{t\in S}\operatorname{supp}t\le K+2|S|+2$. Consequently $f$ is nonzero on at most $\sum_{j=1}^K\binom Kj\beta(K+2j+2)\le(2^K-1)\beta(3K+2)$ weight-3 strings, $\beta(D)=\sum_{i\le3}\binom Di$; this is $26,177,814,3094$ for $K=1,2,3,4$.

## Description

The group lemma [[S34730]] with its gap argument replaced by killing hyperplanes ([[S35611]](b), degree form): each term not through $y$ that meets the atom face is removed at the cost of one dimension instead of being multiplied into the test function at the cost of its codimension, so no nested scales $\theta_{i+1}=K\theta_i+a_K$ are needed and $R_K+3\le6K^K$ becomes $3K+2$. Face dimension ([[S34131]]) adds 3. Sum over the at most $2^K-1$ atoms.

It changes no exponent: the cubic bound $N(K)\le\frac{2048}3K^3$ ([[S35223]], round 53 line 01) is better for $K\ge9$. It improves the small constants ($N(2)\le177$ instead of $2502$), which enter class bounds such as [[S34731]]. Not NORM-BASED.

## Evidence

`attacks/round53-pg/12-uncertainty-giant-webs.md`, Section 2.3 (Corollary 2.3).

## History

- 2026-11-22 created in round 53 by line 12.
- 2026-11-23 adopted into the ledger from round 53 (`attacks/round53-pg/`); refereed by attacks/round53-pg/15-referee-12.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
