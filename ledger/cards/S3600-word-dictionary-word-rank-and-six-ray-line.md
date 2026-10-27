---
id: S3600
aliases: [S3600]
kind: definition
title: word dictionary, letters, word rank R_k, dictionary exponent; the six-ray line and the product-stabilizer rank W_k of T^k
status: stated
priority: normal
created: 2026-10-27
date: 2026-10-27
round: attacks/round33-xenon
uses: [S0001, S0300]
assumes: []
concludes: []
related: [S0006]
proofs: []
referees: []
superseded_by:
tags: [definition, T-state, upper-bound, word-dictionary, product-rank, round33, xenon]
statement_sha: 4eca8d36fba8b90d
---

## Statement

A *word dictionary* is a subspace $V\subseteq(\mathbb C^2)^{\otimes m}$ together with a vector $v\in V$. Its *letters* $L(V)$ are the stabilizer states (up to nonzero scalar) that lie in $V$. A *word* of length $k$ is a tensor product $\ell_1\otimes\cdots\otimes\ell_k$ of letters, a stabilizer state on $mk$ qubits. The *word rank* $R_k(V,v)$ is the least number of words whose $\mathbb C$-span contains $v^{\otimes k}$ ($+\infty$ if none does), and the *dictionary exponent* is $\gamma(V,v)=\lim_{k\to\infty}\log_2R_k(V,v)/(mk)=\inf_k\log_2R_k(V,v)/(mk)$ (the limit exists and equals the infimum by Fekete, since $R_{a+b}\le R_aR_b$); when finite it satisfies $c_v\le\gamma(V,v)$ because $\chi(v^{\otimes k})\le R_k(V,v)$.

The *six-ray line* is the dictionary $m=1$, $V=\mathbb C^2$, whose letters are the six single-qubit stabilizer states $|0\rangle,|1\rangle,|{+}\rangle,|{-}\rangle,|{+i}\rangle,|{-i}\rangle$ (slopes $0,\infty,1,-1,i,-i$ in the basis $|0\rangle,|1\rangle$), with $v=u=|0\rangle+\omega|1\rangle$, $\omega=e^{i\pi/4}$. Its word rank is written $W_k=R_k(\mathbb C^2,u)$: the least number of product stabilizer states whose span contains $T^{\otimes k}$; and $\rho=\lim_kW_k^{1/k}=\inf_kW_k^{1/k}$, so that $\gamma=\log_2\rho$ and $c_T\le\log_2\rho$.

## Description

The abstraction behind Bevins (arXiv 2610.17500, 2026): fix a small block of $m$ qubits, list the stabilizer states inside a subspace containing $\psi^{\otimes m}$, and decompose $\psi^{\otimes mk}$ into products of those letters. Every word is a stabilizer state, so $R_k$ bounds $\chi$ and $\gamma$ bounds the exponent $c_\psi$ of S0300. The six-ray line is the smallest instance for the $\pi/8$ state and $W_k$ is its *product-stabilizer rank*: the rank over the restricted dictionary of product stabilizer states. Everything a word dictionary produces is a block-plus-powers construction, so its exponent is $\ge$ the best finite block rate it exhibits; it can never certify a subexponential rank. Conventions: vectors unnormalized; the sibling repository `../stabrank` calls the $\pi/8$ state $|H\rangle$, so its $W_k$ files are named for $H$.

## Evidence

attacks/round33-xenon/01-hword-dictionaries.md, Section 1; attacks/round33-xenon/data/hword/README.md ("Definitions").

## History

- 2026-10-27 created in round 33 (xenon) by the coordinator, transcribing the sibling repository's campaign of 2026-10-15/16.
