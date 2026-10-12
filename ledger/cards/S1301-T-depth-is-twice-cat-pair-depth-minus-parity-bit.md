---
id: S1301
aliases: [S1301]
kind: proposition
title: T-state depth = twice the varpi-depth of the cat pair (cat_n, C_1 cat_n) minus a parity bit; pi-adic Smith exponents are twice the R-exponents
status: refereed
priority: normal
date: 2026-10-10
round: attacks/round29-depth
uses: [S0002, S0100, S0101, S1300]
assumes: []
concludes: []
related: [S0221, S0763, S0016]
proofs: [attacks/round29-depth/35-tstate-depth.md]
referees: [attacks/round29-depth/48-referee-35.md]
superseded_by:
tags: [exact, 2-adic, T-state, cat, exchange]
lean:
statement_sha: f9367ff9156c9265
---

## Statement

With the notation of [[S1300]] and $C_1=X_1S_1^\dagger$: (a) $t^-_n=C_1t^+_n$. (b) For a stabilizer-spanned $\mathbb Q(i)$-space $V$, $t_n\in V\otimes K$ iff $t^+_n\in V$ and $t^-_n\in V$. (c) For a stabilizer basis $B$ of such $V$ write $c_s(t_n)=a_s+\omega b_s$ with $a_s=c_s(t^+_n)$, $b_s=c_s(t^-_n)\in\mathbb Q(i)$; then $v_\pi(c_s)=2\min(v_\varpi(a_s),v_\varpi(b_s))+[v_\varpi(a_s)=v_\varpi(b_s)]$, hence $d_\pi(B)=2e-\delta$ with $e=\max(e(B,t^+_n),e(B,t^-_n))$ and $\delta\in\{0,1\}$, $\delta=1$ iff $e>0$ and every $s$ with $\min(v_\varpi(a_s),v_\varpi(b_s))=-e$ has $v_\varpi(a_s)=v_\varpi(b_s)$. (d) $(L_V\otimes\mathcal O_{(\pi)})/(L_S(V)\otimes\mathcal O_{(\pi)})\cong\bigoplus_i\mathcal O_{(\pi)}/\pi^{2a_i(V)}$ and $e^{\min}_\pi(V,t_n)=\min\{d\ge0:\pi^dt_n\in L_S(V)\otimes\mathcal O_{(\pi)}\}$.

## Description

The $T$ state is the pair of cat states $\mathrm{cat}_n$, $C_1\mathrm{cat}_n$ glued by $\omega$, and its depth is their simultaneous $\varpi$-depth doubled, minus one exactly when the two cat parts have equal valuation at every deepest coefficient (then $a'+\omega b'=(a'+b')+(\omega-1)b'$ has valuation exactly $1$). Proofs: (a) $C T=\omega^{-1}T$ for $C=XS^\dagger$ and $C_1$ anticommutes with $Z^{\otimes n}$; (b) $\{1,\omega\}$ is a $\mathbb Q(i)$-basis of $K$; (d) $\mathcal O_{(\pi)}=R\oplus R\omega$ is free over $R$, so saturation and Smith forms base-change, $\varpi=\pi^2\cdot$unit, and [[S0101]] holds over the DVR $\mathcal O_{(\pi)}$. So all lattice computations for $T$-state spans are over $\mathbb Z[i]$; nothing new is needed over $\mathbb Z[\zeta_8]$. Every rank-attaining span of $T^{\otimes n}$ contains $\mathrm{cat}_n$ and $C_1\mathrm{cat}_n$ (immediate from (b)). Cat-adapted decompositions (each piece supported in one weight-parity class) have $\delta=0$. Observed: $\delta=1$ at $n=3$ (all 16 optimal decompositions), on the $16$ product spans $T^{\otimes3}\otimes T^{\otimes2}$ at $n=5$ ($d_\pi=3$) and on the rank-9 spans of $T^{\otimes7}$ (SA and recursion, $d_\pi=5$); $\delta=0$ on the depth-$2$ bases of the $18$- and $10$-ray spans at $n=5$ (the non-lattice-maximal bases of depth $3$ and $5$ in the $18$-ray span have $\delta=1$), at $n=6$, and on every decomposition at $n=4$ (S1304, S1305). Corollary of (c), (d) with a lattice-maximal basis $B$: $e^{\min}_\pi(V,t_n)=2\max(e^{\min}(V,t^+_n),e^{\min}(V,t^-_n))-\delta_B$.

## Evidence

Route file Lemma 1.1, Proposition 1.2; formula (c) cross-checked against $v_2(N_{K/\mathbb Q})$ on $\mathbb Z[\zeta_8]$ 4-vectors (3000 random pairs and every coefficient of every presented decomposition in the route), `scripts/r29_35_small.py`, `scripts/r29_35_lib.py`.

## History

- 2026-10-10 created in round 29 by route 35.
- 2026-10-10 refereed Correct by round 29 route 48 (`attacks/round29-depth/48-referee-35.md` S1301): (a)-(d) re-derived ($C_1t=\omega^{-1}t$, anticommutation with $Z^{\otimes n}$, $K=\mathbb Q(i)\oplus\omega\mathbb Q(i)$, $a'+\omega b'$ of valuation $1$, base change to the DVR $\mathcal O_{(\pi)}=R\oplus R\omega$); parity formula asserted against the norm valuation on every coefficient of own $n=3,4,6,7$ runs. Description's list of observed parity bits corrected ($\delta=1$ also on the $n=5$ product spans and the $T^{\otimes7}$ recursion spans). Status set to refereed.
