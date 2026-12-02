---
id: S42120
aliases: [S42120]
kind: question
title: Q - is the optimal rank-extent function polynomial, S_opt(k) <= A k^C
status: stated
priority: high
date: 2026-12-02
round: attacks/auto-S39565-dual-witness
uses: [S0001, S2301]
related: [S39565, S41811, S42122]
proofs: []
referees: []
superseded_by:
tags: [extent, rank-extent, sinha-lovitz, question, open]
lean:
statement_sha: f1300f6939683a33
---

## Statement

Let $\mathcal S_{\rm opt}(k)=\sup\{\xi(|v\rangle)/\||v\rangle\|^2:\ n\ge1,\ |v\rangle\in(\mathbb C^2)^{\otimes n}\setminus0,\ \chi(|v\rangle)\le k\}$, with $\xi$ the stabilizer extent of [[S2301]]. Are there constants $A\ge1$ and $C>0$ with $\mathcal S_{\rm opt}(k)\le Ak^C$ for all $k\ge1$?

## Description

The polynomial form of the rank-extent question. It is posed in the literature: the note arXiv:2610.03658 proves $\xi\le2^{O(k)}$ and asks whether the extent is polynomial in the rank, and Sinha arXiv:2610.06819 proves $2^{O(\sqrt{k\log k})}$ ([[S2301]]) and lists the polynomial question as open. Known lower bound: $\mathcal S_{\rm opt}(k)\ge k^{0.576}/O(1)$ from $T^{\otimes n}$ and [[S0006]] (Description of [[S39565]]).

Why it matters: a positive answer gives [[S39565]] for every $\gamma>0$ and an exponential lower bound on $\chi_\delta(T^{\otimes n})$ at every error, hence [[S41800]] and [[S41583]] ([[S42121]]); with exponent $C\le16$ it also settles [[S41810]] ([[S42122]], [[S42123]]). So the rank-extent question alone, with no reference to $T$, would settle both goals.

## Evidence

`attacks/auto-S39565-dual-witness/01-polynomial-rank-extent.md`, section "The question".

## History

- 2026-12-02 stated by agent C (claim S39565, ids S42120 to S42159).
