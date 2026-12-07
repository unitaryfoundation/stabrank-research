---
id: S47062
aliases: [S47062]
kind: lemma
title: Defect criterion - a signed Pauli that meets both eigenspaces of a span W and cuts few dimensions (defect c = d - p - q) is a syndrome-split certificate of SYN_C whenever (d-1)^C + (c+1)^C <= d^C
status: refereed
priority: normal
date: 2026-12-07
round: attacks/auto-S44060-ill-conditioned-spans
uses: [S44060]
assumes: []
concludes: []
related: [S44061, S47061, S47063, S47064]
proofs: [attacks/auto-S44060-ill-conditioned-spans/README.md#01-agent-syn]
referees: [attacks/auto-S44060-ill-conditioned-spans/referees.md#03-referee-s47062]
superseded_by:
tags: [conditioning, capture, stabilizer-geometry, syndrome-split]
lean:
statement_sha: 5824d9bdef30b60b
---

## Statement

Let $W$ be a $d$-dimensional subspace of $(\mathbb C^2)^{\otimes n}$, $g$ a signed Pauli with $g\ne\pm I$, $p=\dim(W\cap V_+(g))$, $q=\dim(W\cap V_-(g))$ and $c=d-p-q$. Then $\dim\frac12(I+g)W=d-q$ and $\dim\frac12(I-g)W=d-p$. If $p,q\ge1$, $C\ge1$ and $(d-1)^C+(c+1)^C\le d^C$, then $\langle g\rangle$ is a certificate of type (c) of [[S44060]] with degree $C$. The inequality holds if $c+1\le C^{1/C}(d-1)^{1-1/C}$. It holds for every $C\ge1$ when $c=0$, and for every $C\ge2$ when $c\le1$ and $d\ge3$.

## Description

What it says. A syndrome split by one Pauli is cheap exactly when the span nearly decomposes along its eigenspaces: the pieces have dimensions $d-q$ and $d-p$, whose sum is $d+c$. For $C=16$ the sufficient condition reads roughly $c\le1.19\,d^{15/16}$ (the exact condition $(d-1)^C+(c+1)^C\le d^C$ is slightly weaker). A Pauli that leaves $W$ invariant and meets both eigenspaces has defect $0$. "Degree $C$" means that $A$ satisfies certificate (c) of [[S44060]] with the exponent $16$ replaced by $C$. The lemma holds for any subspace $W$; it certifies SYN_C when $W$ is spanned by stabilizer states. Since $p,q\ge1$, $g$ has both eigenvalues $\pm1$, so it is Hermitian and $\langle g\rangle=\{I,g\}$ does not contain $-I$.

Proof sketch. The kernel of $\frac12(I+g)$ on $W$ is $W\cap V_-(g)$, so $\dim\frac12(I+g)W=d-q$, and likewise for the other sign. Since $p,q\ge1$ both pieces have dimension below $d$. With $x=d-q$, $y=d-p$, $x+y=d+c$ and $x,y\le d-1$, the convex function $x^C+y^C$ is largest at the end point $(d-1,c+1)$. The sufficient condition follows from $(d-1)^C+(c+1)^C\le d^C\iff(c+1)^C\le d^C-(d-1)^C$ and $d^C-(d-1)^C\ge C(d-1)^{C-1}$.

## Evidence

`attacks/auto-S44060-ill-conditioned-spans/README.md#01-agent-syn`, Section 0 (Lemma 0) and Section 2 (Lemma 2).

## History

- 2026-12-07 created by agent B (claim PR 207) from the round's agent file 01.
- 2026-12-07 refereed Correct with minor remarks by a fresh referee (`03-referee-S47062.md`): every claim checked, hand tests at $d=3,4$; both conditions of the last sentence are needed ($d=2,c=1$ and $d=4,c=1,C=1.5$ fail). Remarks applied in the Description: meaning of "degree $C$", the Hermitian form of $g$, any subspace $W$ versus stabilizer spans, sufficient versus exact condition.
