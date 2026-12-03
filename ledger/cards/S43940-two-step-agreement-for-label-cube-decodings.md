---
id: S43940
aliases: [S43940]
kind: lemma
title: Two-step agreement - decodings of the label cubes {X,Y}^n that agree on shared labels for 3/4-coupled pairs are 4 eta-close to a section c_i(l_i), with no loss in n
status: refereed
date: 2026-12-03
round: attacks/auto-S42235-two-step-agreement
uses: []
assumes: []
concludes: []
related: [S42235, S42236, S42237]
proofs: [attacks/auto-S42235-two-step-agreement/README.md#01-agreement]
referees: [attacks/auto-S42235-two-step-agreement/referees.md#01-referee-s43940]
superseded_by:
tags: [property-testing, agreement-test, pauli-spectrum]
lean:
statement_sha: a7375a8fc27a3c53
---

## Statement

Let $\Lambda=\{X,Y\}^n$, and for $\ell,\ell'\in\Lambda$ let $\mathrm{Agr}(\ell,\ell')=\{i:\ell_i=\ell'_i\}$. Call $(\ell,\ell')$ *$\frac34$-coupled* if $\ell$ is uniform on $\Lambda$ and, independently for each $i$, $\ell'_i=\ell_i$ with probability $\frac34$ and $\ell'_i\ne\ell_i$ otherwise. Let $u:\Lambda\to\mathbb F_2^n$ be any map, and let
$$\eta=\Pr_{(\ell,\ell')\ \frac34\text{-coupled}}\big[\exists\,i\in\mathrm{Agr}(\ell,\ell'):\ u(\ell)_i\ne u(\ell')_i\big].$$
Then there are maps $c_1,\dots,c_n:\{X,Y\}\to\mathbb F_2$ with
$$\Pr_{\ell\ \text{uniform}}\big[\exists\,i:\ u(\ell)_i\ne c_i(\ell_i)\big]\le4\eta.$$

## Description

This is an agreement test with constant soundness for the views $\ell\mapsto u(\ell)$, which assign a bit to each pair $(i,\ell_i)$. The constant does not depend on $n$.

The proof has three steps:
- A two-step chain $\ell\to\ell^1\to\ell^*$ of $\frac34$-coupled pairs joins two *independent* label vectors. Here $\ell^1$ copies $\ell$ where $\ell$ and $\ell^*$ agree, and copies a fair coin's choice of the two elsewhere. This gives agreement on $\mathrm{Agr}(\ell,\ell^*)$ for independent pairs at cost $2\eta$.
- Choose a reference $m$ and its complement $\bar m$. Their agreement sets with any $\ell$ partition $[n]$.
- Reading off $c_i$ from $u(m)$ and $u(\bar m)$ gives the section.

No hypercube path or isoperimetric inequality is used. Gluing along hypercube edges, the route recorded on [[S42236]], loses a factor $n$; this does not.

It is the gluing step of the proof of [[S42235]].

## Evidence

`attacks/auto-S42235-two-step-agreement/README.md#01-agreement` (Lemma A).

## History

- 2026-12-03 proved by agent D (claim PR #126, ids S43940-S43979).
- 2026-12-03 refereed Correct by a fresh-context referee (`attacks/auto-S42235-two-step-agreement/referees.md#01-referee-s43940`).
