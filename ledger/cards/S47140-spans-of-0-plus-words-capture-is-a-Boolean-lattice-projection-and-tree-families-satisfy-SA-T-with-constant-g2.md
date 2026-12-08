---
id: S47140
aliases: [S47140]
kind: theorem
title: Spans of {0,+} product words - capture of T^n equals F^n times the squared projection of l(S)=(i tau)^|S| onto the span of principal-ideal indicators of the Boolean lattice; Fourier bound, exact on down-sets; tree families capture at most F^n(1+g(2)(R-1)), tight
status: refereed
priority: normal
date: 2026-12-08
round: attacks/auto-S41673-subcube-spans
uses: []
assumes: []
concludes: []
related: [S41673, S42044, S42940, S46340, S47064]
proofs: [attacks/auto-S41673-subcube-spans/README.md#06-proof-of-s47140-the-lattice-form-and-tree-families]
referees: [attacks/auto-S41673-subcube-spans/referees.md#01-referee-s47140]
superseded_by:
tags: [capture, T-state, product-spans, subcube]
lean:
statement_sha: c6757a3a43e80109
---

## Statement

- Setup. Let $|T\rangle=(|0\rangle+e^{i\pi/4}|1\rangle)/\sqrt2$ and $F=\cos^2(\pi/8)$. For $G\subseteq[n]$ let $\psi_G=|0\rangle^{\otimes G}\otimes|{+}\rangle^{\otimes([n]\setminus G)}$. Let $\mathcal F=\{F_1,\dots,F_R\}$ be distinct subsets of $[n]$, $f_i=|F_i|$, and $W=\mathrm{span}\{\psi_{F_1},\dots,\psi_{F_R}\}$. Put $\tau=\sqrt2-1$, $\kappa=\tau^2$, $\theta=2-\sqrt2$, $z=1+i\tau$ and $g(d)=|z^d-1|^2/(2^d-1)$. In $\ell^2(2^{[n]})$ let $\ell(S)=(i\tau)^{|S|}$ and $V=\mathrm{span}\{\mathbf 1_{2^{F_i}}:i\le R\}$, where $2^{F_i}$ is the set of all subsets of $F_i$.
- 1. $\dim W=R$ and $\|P_W|T\rangle^{\otimes n}\|^2=F^n\|P_V\ell\|^2=F^n\min\{\sum_{S\subseteq[n]}|x_S|^2:\ \sum_{S\subseteq F_i}x_S=z^{f_i}\text{ for all }i\}$.
- 2. $\|P_W|T\rangle^{\otimes n}\|^2\le F^n\sum_{S\in\downarrow\mathcal F}\kappa^{|S|}$, where $\downarrow\mathcal F$ is the down-closure of $\mathcal F$. Equality holds when $\mathcal F$ is down-closed.
- 3. Suppose the sets can be ordered so that for every $k\ge2$ there is $j(k)<k$ with $F_{j(k)}\subseteq F_k$ and $F_k\cap F_i\subseteq F_{j(k)}$ for all $i<k$. Then
$$\|P_W|T\rangle^{\otimes n}\|^2=F^n\Big(\theta^{f_1}+\sum_{k=2}^R\theta^{f_{j(k)}}\,g\big(f_k-f_{j(k)}\big)\Big)\le F^n\big(1+g(2)(R-1)\big),\qquad g(2)=\tfrac{29-20\sqrt2}3\approx0.2386 .$$
In particular such spans satisfy $\|P_W|T\rangle^{\otimes n}\|^2\le F^n\dim W$.
- 4. The bound in 3 is attained by $F_1=\emptyset$ together with $R-1$ pairwise disjoint $2$-element sets ($n\ge2R-2$).

## Description

What it says. For spans of product words over the letters $0$ and $+$ (word $i$ is $0$ exactly on $F_i$), the Gram matrix and the overlaps with $T^{\otimes n}$ factor so that capture becomes a projection problem on the Boolean lattice: project the product function $\ell(S)=(i\tau)^{|S|}$ onto the span of the indicators of the principal ideals $2^{F_i}$. The all-$X$ frame bound (the "Fourier bound") is the feasible point $x=\ell$ on the down-closure, and it is exact on down-sets. When the ideals can be added one at a time so that each new ideal meets the old ones in a single old ideal (chains, and $\emptyset$ with pairwise disjoint sets, are examples), the new parts are disjoint and give an orthogonal basis. Each set after the first then costs at most $g(2)\approx0.24$, so SA_T of [[S41673]] holds on these spans with a factor of about four to spare.

What it does not say. It does not prove SA_T for all $\{0,+\}$ spans. The letter pair $\{0,+\}$ is not one of the certified pairs of [[S42044]], and general families (for example, ones in which a set contains two incomparable earlier sets) are not covered by item 3. Numerically the affine bound of item 3 holds for every family tested (pointer, section 05, Conjecture AFF), but that is not proved. The letters $0,1,+$ together, the full subcube spans of [[S46340]] and [[S47064]], are not covered.

Proof sketch. The overlaps are $\langle\psi_{F_i},\psi_{F_j}\rangle=2^{-(f_i+f_j)/2}2^{|F_i\cap F_j|}$, and $\langle\psi_{F_i},T^{\otimes n}\rangle=((1+\omega)/2)^n\,2^{-f_i/2}\,\bar z^{f_i}$, using $2/(1+\omega)=\bar z$. After rescaling, capture is $F^n\,y^*M^{-1}y$ with $M_{ij}=2^{|F_i\cap F_j|}=(AA^{\mathsf T})_{ij}$, $A_{iS}=1[S\subseteq F_i]$, and $y=A\ell$. For item 3, $2^{F_k}\cap\bigcup_{i<k}2^{F_i}=2^{F_{j(k)}}$, so the differences $2^{F_k}\setminus\bigcup_{i<k}2^{F_i}$ have disjoint supports. The maximum of $g$ is at $d=2$, using $z^2=2\tau(1+i)$, $z^4=8i\kappa$, and a ratio bound for $d\ge5$.

## Evidence

`attacks/auto-S41673-subcube-spans/README.md#06-proof-of-s47140-the-lattice-form-and-tree-families` (Steps 1 to 7). Numerical checks of the formula and of the bound are in sections 04 and 05 of the same file.

## History

- 2026-12-08 created by agent E (claim PR 210, run 104) from sections 04 to 06 of the claim directory.
- 2026-12-08 refereed "Correct with minor remarks" by a fresh referee (`01-referee-S47140.md`). Every step was checked by hand, with the small cases $\{\{1\}\}$, $\{\emptyset\}$, $\{\emptyset,\{1\}\}$ and $\{\emptyset,\{1,2\}\}$ at $n=2$ done directly. Remarks applied in the proof, none changing a claim:
  - why $1_{D_k}\ne0$ ($F_k\in D_k$, by distinctness);
  - $j(k)$ is unique, and the orders in Steps 1 and 5 may differ;
  - an exact proof that $g(3)<g(2)$, via $g(3)=(177-124\sqrt2)/7$;
  - why $y^*M^{-1}y$ is real.
