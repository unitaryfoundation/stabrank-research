---
id: S42740
aliases: [S42740]
kind: lemma
title: Code plus one stabilizer state - projection size 2^{-(D'-m)} and the capture of T powers by C + span(s)
status: refereed
priority: normal
date: 2026-12-02
round: attacks/auto-S41673-dim-two-spans
uses: [S0001, S42042]
related: [S41673, S4550, S42040]
proofs: [attacks/auto-S41673-dim-two-spans/README.md#02-dim-three]
referees: [attacks/auto-S41673-dim-two-spans/referees.md#03-referee-s42740-s42742]
superseded_by:
tags: [T-state, capture, approximate-rank, sparsification]
lean:
statement_sha: 3a476c4465491b04
---

## Statement

Let $C$ be the code of a signed Pauli stabilizer group $G_C$ of rank $n-m$, let $s\notin C$ be an $n$-qubit stabilizer state, and let $2^{D'}$ be the dimension of the code of the signed intersection $G_C\cap G(s)$. Then $\|P_Cs\|^2\in\{0,2^{-(D'-m)}\}$. Moreover, writing $P_Cs=\mu s'$ with $\mu\ge0$ and $s'$ a stabilizer state of $C$, every subspace $W\subseteq C+\mathrm{span}(s)$ has
$$\mathrm{cap}_W(T^{\otimes n})\ \le\ \mathrm{cap}_C(T^{\otimes n})+\frac{\big(|\langle s|T^{\otimes n}\rangle|+\mu\,|\langle s'|T^{\otimes n}\rangle|\big)^2}{1-\mu^2}.$$

## Description

The projection size is a character sum over $G_C$: only the $g$ with $\pm g\in G(s)$ contribute, they form a subgroup on which the sign is a character, and the sum is $0$ or $|G_C\cap G(s)|/|G_C|$. The capture bound writes $W\subseteq C\oplus\mathrm{span}(r)$ with $r=(I-P_C)s/\sqrt{1-\mu^2}$. That $P_Cs$ is a multiple of a stabilizer state of $C$ is Lemma B of the proof file of [[S42042]]. With $\mathrm{cap}_C\le F^{n-m}$ ([[S4550]]) this is the tool behind [[S42741]]. Proof: `attacks/auto-S41673-dim-two-spans/README.md#02-dim-three`, Section 2, Lemmas 1 and 2.

## Evidence

Proof file, Section 2.

## History

- 2026-12-02 created by agent D (claim PR #77, ids S42740-S42779).
- 2026-12-02 refereed Correct (`attacks/auto-S41673-dim-two-spans/referees.md#03-referee-s42740-s42742`); the referee reproved Lemma B of the [[S42042]] proof file and noted that $s\notin C$ forces $\mu^2\le\frac12$.
