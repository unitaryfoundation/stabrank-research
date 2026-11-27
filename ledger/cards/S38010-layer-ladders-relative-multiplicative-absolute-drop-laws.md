---
id: S38010
aliases: [S38010]
kind: theorem
title: layer ladders - drop laws at successive layers of the W tower give chi(W_m^(x)k) >= B_k m^(beta_k) with beta_j = 1 + alpha beta_(j-1) (relative gain chi^alpha), beta + (k-k1) theta (gain m^theta), or 2 + eps (absolute gain m^(1+eps))
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round57-layer-three
uses: [S0001, S0004, S37941, S37820]
assumes: []
concludes: []
related: [S37942, S37700, S37664, S37385, S33303, S0622, S38011, S38012, S38013, S38014]
proofs: [attacks/round57-layer-three/11-layer-induction.md]
referees: [attacks/round57-layer-three/16-referee-11.md]
superseded_by:
tags: [W-state, product, sharing, move, descent, layer-induction, reduction, third-layer]
lean:
statement_sha: a92ae816dfb3a674
---

## Statement

Let $\Phi_j=W_m^{\otimes j}$ on $j$ disjoint blocks of $m$ qubits. For a function $g$ of $m$ and an integer $k\ge2$, say that the *drop law with gain $g$ holds at layer $k$* if there is $m_0\ge8$ such that for all $m\ge m_0$ and every integer $c$ with $\lceil m/2\rceil+2\le c\le m$ there are an optimal decomposition $T$ of $\Phi_{k-1}\otimes W_c$, an integer $r$ with $1\le r\le c-\lceil m/2\rceil$ and an admissible move $M$ of length $r$ at $c$ (in the sense of [[S37941]] with $\Phi=\Phi_{k-1}$) with $|T|-\dim\operatorname{span}\{Mt:t\in T\}\ge r\,g(m)$. Let $1\le k_1<k$, $B>0$, $\beta\ge1$, $c_0>0$, and suppose $\chi(\Phi_{k_1})\ge Bm^\beta$ for all $m\ge m_0$.

(a) If for each $j$ with $k_1<j\le k$ the drop law holds at layer $j$ with gain $c_0\chi(\Phi_{j-1})^\alpha$, $0<\alpha\le1$, then $\chi(\Phi_k)\ge B_km^{\beta_k}$ for all large $m$, where $\beta_{k_1}=\beta$, $B_{k_1}=B$, $\beta_j=1+\alpha\beta_{j-1}$, $B_j=\frac{c_0}4B_{j-1}^\alpha$.

(b) If for each $j$ with $k_1<j\le k$ it holds with gain $c_0m^{\theta-1}\chi(\Phi_{j-1})$, $0<\theta\le1$, then $\chi(\Phi_k)\ge(c_0/4)^{k-k_1}B\,m^{\beta+(k-k_1)\theta}$ for all large $m$.

(c) If it holds at layer $k$ with gain $c_0m^{1+\epsilon}$, $\epsilon>0$, then $\chi(\Phi_k)\ge\frac{c_0}4m^{2+\epsilon}$ for all $m\ge m_0$.

## Description

Proof: [[S37941]] at $\Phi=\Phi_{j-1}$, $a=m$ gives $\chi(\Phi_j)\ge(\lfloor m/2\rfloor-1)g\ge\frac m4g$ for $m\ge8$; insert the inductive lower bound for $\chi(\Phi_{j-1})$ ($x\mapsto x^\alpha$ is increasing). Closed form of (a) for $\alpha<1$: $\beta_k=L-\alpha^{k-k_1}(L-\beta)$, $L=\frac1{1-\alpha}$. Transfer to Dicke layers by [[S37663]]: $\chi(D^n_k)\ge\chi(\Phi_k)$ at $m=\lfloor n/k\rfloor$.

Thresholds. (a) reaches $\beta_k>2$ at some finite $k$ iff $\alpha>\frac12$ (when $\beta\le2$); at $\alpha=\frac12$, $\beta_k=2-2^{-(k-k_1)}(2-\beta)<2$ at every layer. From $\beta=1$, $k_1=1$: $\beta_k=\frac{1-\alpha^k}{1-\alpha}$. (b) reaches $>2$ at every $\theta>0$, at $k-k_1>(2-\beta)/\theta$; from the refereed second layer ([[S37385]], $\beta=\frac65^-$ at $k_1=2$) a gain $m^\theta$ at layers $3,\dots,k$ needs only $\theta>\frac4{5(k-2)}$, against $\theta>\frac45$ for MW at layer 3 ([[S33303]]).

The ladder never avoids (c): if $\beta_k>2$ in (a) then $\alpha\beta_{k-1}>1$, so the gain at the decisive layer is $\ge c\,m^{1+\epsilon}$, more terms than qubits; the same holds in (b). Moreover chaining gains $g_j\le D$ certifies at most $\frac m2+\frac{(k-1)m}2D$, so gains bounded by the block size certify $O(n^2)$ at any height. What a ladder buys is that the decisive layer needs only a relative sharing exponent $\alpha>1/\beta_{k-1}$, which tends to $\frac12$ if lower layers approach exponent 2. Line 01's consistency model (S37664(a)) is exactly the case $\alpha=\frac12$ and, iterated over layers, has exponents $2-2^{1-k}$: cluster-certified ladders stay below 2 at every fixed layer.

## Evidence

`attacks/round57-layer-three/11-layer-induction.md`, §1.0 (F1, F2) and §1.1 (Theorem A, thresholds).

## History

- 2026-11-23 created in round 57 by line 11 (layer induction).
- 2026-11-23 adopted into the ledger from round 57 (`attacks/round57-layer-three/`); refereed by attacks/round57-layer-three/16-referee-11.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
