---
id: S34460
aliases: [S34460]
kind: proposition
title: robust rank toolkit - transfer through stabilizer-preserving maps, robust peel chi^(A)(W_b) >= chi^(A)(W_{b-2})+1, subadditivity, and the excess form of the slope
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S0004, S0030, S0031, S33862]
related: [S33863, S33592, S33002]
proofs: [attacks/round52-first-rungs/59-robust-rank-W.md]
referees: [attacks/round52-first-rungs/67-referee-59.md]
superseded_by:
tags: [W-state, robust-rank, lower-bound, structure]
lean:
statement_sha: 7d7745be4dc60ef3
---

## Statement

Let $\chi^{(A)}$ be the $A$-robust rank of [[S33862]], $B=\lceil b/2\rceil$, $D(b)=\chi^{(2)}(W_b)-B$.
- (a) If $\Phi$ is linear, maps stabilizer states to stabilizer states or $0$, and $\Phi\psi=c\psi'$ with $c\ne0$, then the nonzero images of an $A$-admissible family for $\psi$ form an $A$-admissible family for $\psi'$; so a family of size $N$ of which $\Phi$ kills $k$ members has $N-k\ge\chi^{(A)}(\psi')$.
- (b) $\chi^{(A)}(W_b)\ge\chi^{(A)}(W_{b-1})$; for $b\ge3$, every Pauli projector $\Pi_{\pm\sigma_q}$ with nonzero $X$-part kills at most $N-\chi^{(A)}(W_{b-2})$ members of an $A$-admissible family of size $N$; and $\chi^{(A)}(W_b)\ge\min(Ab,\chi^{(A)}(W_{b-2})+1)$.
- (c) $\chi^{(A)}(W_{b_1+b_2})\le\chi^{(A)}(W_{b_1})+\chi^{(A)}(W_{b_2})$, so $\lambda^{(A)}=\lim_b\chi^{(A)}(W_b)/b$ exists.
- (d) $D(b)\ge D(b-2)$ ($b\ge3$), $D+1$ is subadditive, and $\lambda^{(2)}=\frac12+\inf_b\frac{D(b)+1}b$. In particular $\lambda^{(2)}>\frac12$ iff $D(b)\ge cb-1$ for some $c>0$ and all $b$; and $\lambda^{(2)}\le\frac12+\frac{D(b)}b$ for every even $b$.

## Description

Line 59, Section 1.1 (Lemma 1, Corollaries 2, 3) and Corollary 5. (a) is the functional criterion of [[S33862]] (a) pulled back. (b) is the peel of [[S0031]]/`main.tex` Lemma `xsparse` run on $W_b$ itself, in all three branches ($\bar a=0$ goes to $g_{b-2}$, which has the robust rank of $W_{b-1}$). (c) places admissible families on disjoint blocks. (d): the peel only keeps the excess constant; any growth of $D$ needs peel steps that kill two members (see [[S34466]]).

## Evidence

`attacks/round52-first-rungs/59-robust-rank-W.md`, Sections 1.1, 1.2 (Corollary 5).

## History

- 2026-11-22 created in round 52 by line 59; unrefereed.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/67-referee-59.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
