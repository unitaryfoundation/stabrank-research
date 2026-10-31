---
id: S4031
aliases: [S4031]
kind: theorem
title: Arbitrary-mu0 downward induction on flat-closed cells with corrected closed form
status: refereed
priority: normal
date: 2026-10-30
round: attacks/round35-repair
uses: [S0041, S2621]
assumes: []
concludes: []
related: [S2622, S2946, S3843, S4030]
proofs: [attacks/round31-argon/17-s2422-zero-vanishing-lowdim-cells.md#thm-31, attacks/round35-repair/referee-X4.md]
referees: [attacks/round36-referee/referee-N17.md]
superseded_by:
tags: [downward-induction, arbitrary-mu0, successor]
lean:
statement_sha: d02abc45c51e25c7
---

## Statement

In the setting of [[S2621]], let $\mu_0\ge1$ be an integer and define, from $m=\mu_0+1$ down to $m=1$,
$$d_{\mathrm{cut}}(\mu_0+1):=T_*,\qquad d_{\mathrm{cut}}(m):=d_{\mathrm{cut}}(m+1)+3(m-1)+\lceil\log_2M\rceil+2\quad(1\le m\le\mu_0).$$

1. For $1\le m\le\mu_0+1$,
$$d_{\mathrm{cut}}(m)=T_*+\tfrac32(\mu_0-m+1)(\mu_0+m-2)+(\mu_0-m+1)\big(\lceil\log_2M\rceil+2\big).$$
2. Assume $2^{T_*-2}>D_k(d_{\mathrm{cut}}(1)+1)$. Let $T\subseteq H$ be flat-closed, $T=\{l\in H:A_l\supseteq A_T\}$, with $1\le|T|\le\mu_0$, and suppose every proper flat-closed superset $T'\supsetneq T$ meeting $A_T\setminus U_{\le T_*}$ has $\dim A_{T'}\le d_{\mathrm{cut}}(|T|+1)$. If $\dim A_T>d_{\mathrm{cut}}(|T|)$, then $g_T^H\equiv0$ on $A_T$ and $(C_T^H\setminus U_{\le T_*})\cap\Lambda_k=\emptyset$.
3. Under the assumption of (2), if $T\subseteq H$ is flat-closed with $|T|=\mu_0$, then $U_T^H=A_T\cap\mathrm{Ov}_{\mu_0+1}(H)$, and if moreover $|(A_T\cap\mathrm{Ov}_{\mu_0+1}(H))\setminus U_{\le T_*}|\le(M-|L|)2^{T_*}$ and $\dim A_T>d_{\mathrm{cut}}(\mu_0)$, the conclusion of (2) holds.

## Description

Clause 2 of S2622 with the closed form corrected. The sealed form has $\frac32(\mu_0-m)(\mu_0+m-1)$ for $\sum_{j=m}^{\mu_0}3(j-1)$, and is smaller than the recursion by $3(m-1)$. It agrees only at $m=1$. At $\mu_0=m=2$ the recursion gives $T_*+\lceil\log_2M\rceil+5$ against the sealed $T_*+\lceil\log_2M\rceil+2$ (referee X4). The recursion was right, and the proof uses only the recursion, so the induction stands. Clause 1 here is the arithmetic sum.

Proof of (2) (route 17, Theorem 3.1, part 2, with X4's check of the size step). Let $m=|T|$, $d=\dim A_T>d_{\mathrm{cut}}(m)$, $b:=d-3(m-1)$, so $b\ge d_{\mathrm{cut}}(m+1)+\lceil\log_2M\rceil+3$. If $d\le d_{\mathrm{cut}}(1)+1$, then $D_k(d)<2^{T_*-2}<2^{b-2}$. If $d>d_{\mathrm{cut}}(1)+1$, then $D_k(d+1)\le2D_k(d)$ and $d_{\mathrm{cut}}(1)-T_*\ge3(m-1)$ give $D_k(d)<2^{d-d_{\mathrm{cut}}(1)+T_*-3}\le2^{b-3}$. Each $l\in H\setminus T$ with $(A_T\cap A_l)\setminus U_{\le T_*}\ne\emptyset$ gives a proper flat-closed superset, of dimension at most $d_{\mathrm{cut}}(m+1)$ by hypothesis. So the union of $A_T\cap U_{\le T_*}$ and $U_T^H$ has at most $M2^{d_{\mathrm{cut}}(m+1)}\le2^{b-3}$ points. The converse in S2621(2), in its support form, forces $g_T^H\equiv0$. Then S2621(1) gives the emptiness of the cell in the layer.

For (3), a point of $U_T^H$ lies in $T$'s $\mu_0$ flats and one more, and conversely. The count in (2) then has $(M-|L|)2^{T_*}+|L|2^{T_*}=M2^{T_*}\le2^{b-3}$ in place of the union bound.

The closed form of S2946 had the same slip, corrected in S3843. Cards that print $d_{\mathrm{cut}}$ of S2622(2) in sealed text mean this recursion.

## Evidence

`attacks/round31-argon/17-s2422-zero-vanishing-lowdim-cells.md`, Theorem 3.1 part 2, whose printed closed form is the false one. `attacks/round35-repair/referee-X4.md`, section S2622. The same size calculation is written out in `attacks/round35-repair/W2-J-note.md#sec-5`.

## History

- 2026-10-30 created in round 35 by agent W3-A as successor of clause 2 of S2622.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N17.md`): Minor. Closed form and both size cases check. Two repairs: $\mathrm{Ov}_{\mu_0+1}(H)$ is undefined in the setting (read "at least"), and the support form needs S2420(1), absent from `uses`. |
