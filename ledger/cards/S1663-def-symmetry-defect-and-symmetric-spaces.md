---
id: S1663
aliases: [S1663]
kind: definition
title: symmetry defect of a stabilizer ray; Young-symmetric function spaces S_Y, S_Delta and the size sigma(Y)
status: stated
priority: normal
date: 2026-10-10
round: attacks/round30-structure
uses: [S0001]
related: [S1664, S1665, S1668, S0343]
proofs: []
referees: []
superseded_by:
tags: [definition, symmetry]
statement_sha: ed477a06762c012e
---

## Statement

$S_n$ acts on $\mathbb C^{\mathbb F_2^n}$ by $P_\pi f(x)=f(\pi^{-1}x)$. For a stabilizer state $s$, the transpositions $\tau$ with $P_\tau s\in\mathbb C s$ generate a Young subgroup $Y(s)=\prod_j\mathrm{Sym}(B_j)$; its largest block is $\Omega(s)$ and the defect of $s$ is $\delta(s)=n-|\Omega(s)|$. For $\Omega\subseteq[n]$ a function is $\Omega$-symmetric if it is $\mathrm{Sym}(\Omega)$-invariant. $V_m$ is the space of functions $F$ on $\{0,\dots,m\}$ with $F(w+4)=F(w)$ whenever $1\le w<w+4\le m-1$. For a partition $[n]=B_1\sqcup\dots\sqcup B_r$ with Young subgroup $Y$, $\mathcal S_Y$ is the space of functions $g(|x_{B_1}|,\dots,|x_{B_r}|)$ with $g\in\bigotimes_jV_{|B_j|}$, and $\sigma(Y)=\prod_j\min(|B_j|+1,6)$. For $\Delta\subseteq[n]$, $\mathcal S_\Delta=\mathcal S_Y$ for the partition into $\Omega=[n]\setminus\Delta$ and singletons (functions $g(x_\Delta,|x_\Omega|)$ with $g(a,\cdot)\in V_{|\Omega|}$; $\sigma=6\cdot2^{|\Delta|}$ when $|\Omega|\ge5$). An $\Omega$-symmetric stabilizer state is local if each slice $s(a,\cdot)$, $a\in\mathbb F_2^\Delta$, is supported in $\{0^\Omega,1^\Omega\}$, and global otherwise.

## Description

Vocabulary of round 30 route 03. $\dim V_m=\min(m+1,6)$ and $\dim\mathcal S_Y=\sigma(Y)$. The transpositions fixing a ray are closed under $(ij),(jk)\mapsto(ik)$, so they are exactly the transpositions inside the blocks of $Y(s)$. For $|\Omega|\ge3$ ray-invariance under $\mathrm{Sym}(\Omega)$ is the same as function-invariance (a sign character kills $s$). Defect $O(1)$ is the same as polynomial $S_n$-orbit ([[S1665]]).

## Evidence

`attacks/round30-structure/03-symmetry-classes.md` Definition 2.0 and Lemma 2.4.

## History

- 2026-10-10 created in round 30 by route 03.
- 2026-10-10 reviewed by round 30 route 12 (`attacks/round30-structure/12-referee-03.md` Section 3): sound; $\dim V_m=\min(m+1,6)$ and the ray/function equivalence for $|\Omega|\ge3$ checked. Note: the defect is ray-level and counts trivially fixing transpositions (coordinates equal on the support), so a point mass $\delta_y$, $|y|=k\le n/2$, has defect $k$; this is intended (local pieces). Status stays stated.
