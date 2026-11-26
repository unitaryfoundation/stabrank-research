---
id: S2300
aliases: [S2300]
kind: lemma
title: stabilizer code merging and the state clustering dichotomy at threshold (2K)^(-1)
status: refereed
priority: high
date: 2026-10-22
round: attacks/round31-argon
uses: [S0001]
assumes: []
concludes: []
related: [S1702, S1703, S1710, S0059]
proofs: [attacks/round31-argon/01-sinha-lovitz-mod3-lit.md, "literature: Sinha and Lovitz, arXiv:2610.06819 (2026)", attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
referees: [attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
superseded_by:
tags: [extent, code-merging, clustering, Sinha-Lovitz, round31]
lean:
statement_sha: 966cdc500ef3f70c
---

## Statement

Let $\mathcal C_1,\mathcal C_2\subseteq(\mathbb C^2)^{\otimes n}$ be stabilizer codes of dimensions $d_1,d_2$ with orthogonal projectors $P_1,P_2$. (1) Every $|v\rangle\in\mathcal C_1$ satisfies $\xi(|v\rangle)=\Lambda_S(|v\rangle)^2\le d_1\||v\rangle\|^2$. (2) If $\|P_1P_2\|_{\mathrm{op}}=\eta>0$, then the common $+1$ eigenspace $\mathcal C$ of $H_1\cap H_2$ ($H_i$ the canonical signed stabilizer group of $\mathcal C_i$) is a stabilizer code containing $\mathcal C_1\cup\mathcal C_2$ with $\dim\mathcal C=d_1d_2/\mathrm{Tr}(P_1P_2)\le d_1d_2/\eta^2$. (3) Consequently, for every $K\ge2$, integer $2\le r\le K$, $D=(2K)^{4r}$, and every linear combination $|v\rangle=\sum_{i=1}^t c_i|s_i\rangle$ of $t\le K$ normalized stabilizer states, either there exists a stabilizer code $\mathcal C$ of dimension at most $(2K)^{4r-6}\le D$ containing at least $r$ of the states $|s_i\rangle$, or $\xi(|v\rangle)=\Lambda_S(|v\rangle)^2\le 2K(2K)^{2(r-2)}\||v\rangle\|^2\le D\||v\rangle\|^2$.

## Description

Sinha and Lovitz (`arXiv:2610.06819v1`, Lemmas 3.1, 3.2, and 3.3). (1) Extend the code stabilizer group $H_{\mathcal C_1}$ to a maximal commuting Pauli group to obtain an orthonormal basis of $d_1$ stabilizer states for $\mathcal C_1$, and apply Cauchy-Schwarz. (2) Since $\|P_1P_2\|_{\mathrm{op}}=\eta>0$, $H_1$ and $H_2$ cannot contain opposite signed Paulis $\pm g$; thus $\mathrm{Tr}(P_1P_2)=2^n|H_1\cap H_2|/(|H_1||H_2|)=d_1d_2/\dim\mathcal C$, while $\mathrm{Tr}(P_1P_2)=\|P_1P_2\|_F^2\ge\|P_1P_2\|_{\mathrm{op}}^2=\eta^2$. (3) Initialize singleton clusters $I_i=\{i\}$ with 1-dimensional codes $\mathbb C|s_i\rangle$, and greedily merge any two clusters whose code projectors satisfy $\|P_iP_j\|_{\mathrm{op}}\ge(2K)^{-1}$; a cluster of $q$ indices has code dimension at most $(2K)^{2(q-1)}$. Stop if a cluster first reaches size $\ge r$ (size $\le 2r-2$, dimension $\le(2K)^{4r-6}\le D$). Otherwise the terminal clusters $I_1,\dots,I_h$ ($h\le K$) have $d_j\le(2K)^{2(r-2)}$ and pairwise projector overlap $<(2K)^{-1}$, so $\||v\rangle\|^2\ge\frac12\sum_j\||v_j\rangle\|^2$, and expanding each $|v_j\rangle\in\mathcal C_j$ in its orthonormal stabilizer basis gives $\Lambda_S(|v\rangle)^2\le(\sum_j d_j)(\sum_j\||v_j\rangle\|^2)\le 2K(2K)^{2(r-2)}\||v\rangle\|^2\le D\||v\rangle\|^2$. This is the clustering engine behind [[S2301]] and [[S2302]].

## Evidence

arXiv:2610.06819 Section 3.1–3.2 (Lemmas 3.1, 3.2, 3.3); self-contained proof in `attacks/round31-argon/01-sinha-lovitz-mod3-lit.md` Section 1 (Lemmas 1.1, 1.2, 1.3).

## History

- 2026-10-22 created in round 31 by agent 01.
- 2026-11-26 the pointer to the local PDF of Sinha and Lovitz is now the citation arXiv:2610.06819 (`literature/` is no longer in the repository)
