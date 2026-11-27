---
id: S32862
aliases: [S32862]
kind: lemma
title: admissible maps of delta_{n,2} - restrictions, every odd cut, every X-projection keep rank about n/2
status: refereed
priority: archived
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0001, S0004, S0030, S0301, S0311, S0317]
related: [S0320, S0363, S32861]
proofs: [attacks/round52-first-rungs/03-d2-slope.md]
referees: [attacks/round52-first-rungs/07-referee-03.md]
superseded_by:
tags: [Dicke, second-layer, lower-bound, technique]
lean:
statement_sha: 4a612a6e9e0b9820
---

## Statement

Let $n\ge5$ and $\delta=\delta_{n,2}$. (a) $\delta|_{x_i=1}=\mathbf 1_{E_{n-1}}$ has rank $\lceil\frac{n-1}2\rceil$, and $\delta|_{x_i=0}=\delta_{n-1,2}$. (b) For every $\emptyset\ne C\subsetneq[n]$, $\Pi_{-Z^C}\delta=\sum_{p\in C,\,q\notin C}|e_p+e_q\rangle$ has rank $\gamma(|C|,n-|C|)\ge\lceil\frac n2\rceil-1$, and $\Pi_{-Z^C}s=0$ for a stabilizer state $s$ iff $\mathbf 1_C\cdot x=0$ on the support of $s$. (c) For every Hermitian Pauli $\sigma_{(a,b)}$ with $a\ne0$ and every sign $\epsilon$, $\chi\big(\tfrac12(1+\epsilon\sigma_{(a,b)})\delta\big)\ge\lceil\frac{n-4}2\rceil$.

## Description

The maps of [[S32861]] for the second layer. (b) is the cut form of [[S0320]] with [[S0317]]. (c) by cases on $|a|$: $|a|=1$: restrict $x_p=0$ and project on odd weight, leaving a nowhere-zero weighted $W_{n-1}$; $2\le|a|\le n-1$: restricting two coordinates of $\operatorname{supp}a$ to $0$ leaves $\frac12(\delta_{n-2,2}+\epsilon\theta\delta_{a''})$ with $a''=a+e_p+e_{p'}$, and a restriction $x_l=1$ off $\operatorname{supp}a''$ leaves $\frac12W_{n-3}$; $|a|=n$: three restrictions to $0$ leave $\frac12\delta_{n-3,2}$. So every cut costs at most one term and every $X$-projection at most two, against the baseline $\frac n2$. The same cut argument gives $\chi(\delta_{m,2}+\eta)\ge\gamma(|C|,m-|C|)$ whenever $\eta$ is supported on points $y$ with $\mathbf 1_C\cdot y=0$.

## Evidence

`attacks/round52-first-rungs/03-d2-slope.md`, Section 1.3 (Lemma C and the junk-robustness remark).

## History

- 2026-11-21 created in round 52 by line 03.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/07-referee-03.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
