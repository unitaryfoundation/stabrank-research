---
id: S4363
aliases: [S4363]
kind: theorem
title: M-free dimension bound for parity sub-hulls without visible pieces and the working-dimension table at k in {3, 5, 7}
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round38-prove
uses: [S0041, S3760, S3970, S4090, S4361, S4362, S3860]
assumes: []
concludes: []
related: [S3388, S3382, S3878, S3983, S3984, S3985, S4015, S4024]
proofs: [attacks/round38-prove/P05-note.md#s4363]
referees: [attacks/round38-prove/referee-Q09.md]
superseded_by:
tags: [Dicke, fixed-k, ov3, ov4, phantom-immunity, working-dimensions, successor, round38]
lean:
statement_sha: 592334f923dc564f
---

## Statement

In the setting of [[S4361]] and [[S4362]], take $E=F_*(T,a)$ (not assumed singleton-pinned), $d:=d_*(T,a)$, $n\ge k\ge1$, $a_N=\lceil\log_2\binom nk\rceil$, and let $T_*\ge a_N$ be an integer, for instance $T_*=a_N-1+\lceil5k/2\rceil$. Let $(\psi,b)$ be the certificate and the exponent of one of the cases (a)-(e) of [[S4362]], or $\psi\equiv1$, $b=0$ in case (f).

1. If $\mathcal N_\psi=\emptyset$, in particular if $\mathcal N_{\mathrm{vis}}=\emptyset$ in cases (a)-(e), then
$$d_*(T,a)\le T_*+b+\lceil\log_2(|L|+1)\rceil.$$
2. For integers $D\ge0$, $k\ge1$ put $d_0^*(D,k):=\min\{d\in\mathbb N:2^{d-D}>D_k(d)\}$. Then $2^{d-D}>D_k(d)$ for every $d\ge d_0^*(D,k)$, and

| $D$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|---|
| $d_0^*(D,3)$ | 4 | 8 | 10 | 11 | 13 | 14 | 16 | 17 |
| $d_0^*(D,5)$ | 6 | 12 | 14 | 16 | 18 | 20 | 21 | 23 |
| $d_0^*(D,7)$ | 8 | 16 | 18 | 21 | 23 | 25 | 26 | 28 |

3. For every affine flat $F$ with $x_0\in F\subseteq F_*(T,a)$ and $\dim F=d'\ge d_0^*(b+1,k)$,
$$\big|F\cap(U_{\le T_*}\cup U_\psi)\big|>2^{d'-b-1}.$$

## Description

Successor of S3388. Clause 1 is the $M$-free bound of its clauses 1, 2, in a sharper form: all five sealed displays follow once visibility is defined, since $\lceil\log_2(|L|+1)\rceil$ is at most $\lceil\log_2(2|L|+1)\rceil$. Proof: the count of S4361(2) on the whole hull, with $|E\cap\Lambda_k|\le\binom nk\le2^{T_*}$. It has the shape of S4024, with the certificate in place of a cell exponent, so invisible pieces may meet the hull.

Clause 2 is the $d_0^*$ of [[S3860]] with one new column $D=7$: every pair in the sealed table is $(d_0^*(b,k),d_0^*(b+1,k))$, and every entry is right. $d^+(b,k)$ of S4010 is $d_0^*(b+1,k)$. The note lists the two decisive comparisons for each entry.

What was wrong with S3388. $\mathrm{Ov}_4^{\mathrm{vis}}$, $\mathrm{Ov}_5^{\mathrm{vis}}$ and $d_{0,\mu_4}^{*,+}$ are undefined. The bounds cite S3386, S3387, refuted with no successor. Its elimination of size-two cores needs depth $\ge e_{\mathrm{sh}}+5$ (S3985): the example at depth 4 lifts to $k\in\{3,5,7\}$, though it is not optimal and $M=\chi(D^n_k)$ is sealed. No step used optimality, and this card does not assume it. The true first sentences of clause 1 are S3382(1) and S3878; cores of size at most 1 are S3983, S3984.

## Evidence

`attacks/round38-prove/P05-note.md`, sections S3388 and S4363.

## History

- 2026-10-31 created in round 38 by agent P05 as successor of S3388.
- 2026-10-31 round 38 referee (`attacks/round38-prove/referee-Q09.md`): Correct. Count on $E$, Pascal persistence and clause 3 rederived. All $D_k$ values and all 24 table entries recomputed independently; every entry right. |
- 2026-10-31 Created as successor of S3388; see attacks/round38-prove/P05-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
