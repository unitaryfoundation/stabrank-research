---
id: S40440
aliases: [S40440]
kind: lemma
title: top-layer equivalence - S_k(K) <= T_k(K) <= (k^k / k!) S_k(K) for every k >= 1 and K >= 1
status: refereed
priority: archived
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S35340]
assumes: []
concludes: []
related: [S35341, S35342, S3796]
proofs: [attacks/round62-dicke-beyond-32-25/02-direct-dicke-pg-and-layer2.md]
referees: [attacks/round62-dicke-beyond-32-25/04-referee-02.md]
superseded_by:
tags: [Dicke, support-rank, ladder, Pauli-projection, general-k]
lean:
statement_sha: 31270ec8ed58bdb3
---

## Statement

For every integer $k\ge1$ and every integer $K\ge1$, with $S_k(K)$ and $T_k(K)$ as in [[S35340]]:
$$S_k(K)\ \le\ T_k(K)\ \le\ \frac{k^k}{k!}\,S_k(K).$$

## Description

Closes the comparison between $T_k(K)$ (top-layer support of vectors supported on $\Lambda_{\le k}$) and $S_k(K)$ (support of vectors supported purely on $\Lambda_k$) for all $k\ge4$, which was left open in [[S35341]] because the mod-$4$ sieve only separates weights $\le3$. Proof: given $h$ supported on $\Lambda_{\le k}$ with $\chi(h)\le K$ and top-layer hypergraph $H=\{\mathrm{supp}\,x:x\in\mathrm{supp}\,h\cap\Lambda_k\}$, a uniform random $k$-colouring $[n]=B_1\sqcup\dots\sqcup B_k$ makes at least $\frac{k!}{k^k}|H|$ edges of $H$ rainbow. Applying the commuting Pauli projector $P=\prod_{r=1}^k\frac12(I-Z^{B_r})$ does not increase $\chi$, and on $\{|x|\le k\}$ keeps a string $x$ iff $|x_{B_r}|$ is odd ($\ge1$) for every $r\in[k]$, which forces $|x|=k$ and $|x_{B_r}|=1$ for every $r$. Thus $Ph$ is supported purely in $\Lambda_k$ with support size $\ge\frac{k!}{k^k}|H|$. Combined with [[S35341]] this also gives $N_k^+(K)\le T_k(2K)\le\frac{k^k}{k!}S_k(2K)$ for all $k\ge1$. Non-NORM-BASED.

## Evidence

`attacks/round62-dicke-beyond-32-25/02-direct-dicke-pg-and-layer2.md`, Section 1.1 (Lemma 1.1).

## History

- 2026-11-25 created in round 62 by line 02.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
