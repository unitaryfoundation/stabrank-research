---
id: S4392
aliases: [S4392]
kind: theorem
title: Dicke stabilizer rank lower bounds from the octant extent with constant 16, corrected rates and four hand-checked finite values
status: refereed
priority: high
date: 2026-10-31
round: attacks/round38-prove
uses: [S2442, S3420, S4301, S4390, S4391]
assumes: []
concludes: []
related: [S3425, S3427, S2603, S0001, S0004, S0040]
proofs: [attacks/round38-prove/P08-note.md]
referees: [attacks/round38-prove/referee-Q15.md]
superseded_by:
tags: [Dicke, stabilizer-rank, extent, lower-bound, round38, successor]
lean:
statement_sha: 28c35de06f776d22
---

## Statement

Let $n\ge2$, $1\le k\le n-1$, $k_*=\min(k,n-k)$, $r=\chi(|D^n_k\rangle)$, $q=q_{\pi/4}$ and $\beta$, $p_M$ as in S4390.

1. $r\ge\lceil(n-k_*+1)/2\rceil$, and
$$2\sqrt2\sqrt{r\log_2(2r)}\ge\log_2\mathcal S_{\mathrm{DP}}(r)\ge\log_2\xi(|D^n_k\rangle)\ge\max_{p\in(0,1/2]}\log_2\frac{\binom nkp^{k_*}(1-p)^{n-k_*}}{q(p)^n}.$$
2. $\beta(c)>0$ on $(0,\frac12]$, and for fixed $c$,
$$\chi(|D^n_{\lfloor cn\rfloor}\rangle)\ge\frac{\beta(c)^2}{16+o(1)}\cdot\frac{n^2}{\log_2n}.$$
For $c\in[\sin^2(\pi/8),\frac12]$, $\log_2(4-2\sqrt2)\le\beta(c)\le\log_2(3-\sqrt3)$.
3. $\beta(\frac15)=0.34193$, $\beta(\frac17)=0.32025$, $\beta(\frac13)=0.28650$, each rounded to five places.
4. $\chi(|D^{66}_{13}\rangle)\ge28$, $\chi(|D^{79}_{26}\rangle)\ge28$, $\chi(|D^{91}_{13}\rangle)\ge41$, $\chi(|D^{94}_{47}\rangle)\ge25$. Each strictly exceeds the linear bound of clause 1.

## Description

Successor of S3425. What was wrong with the root: Part 2 gives false rates, $\beta(\frac15)\approx0.341963$, $\beta(\frac13)\approx0.291009$, $\beta(\frac17)\approx0.320832$, and the lower end $0.228447$ of Part 1's range exceeds $\beta(\frac12)=0.2284467$ in the last digit. Part 1's chain and constant $32$ are true, and contained here: S4391 replaces $4$ by $2\sqrt2$, so $32$ becomes $16$. The chain of S3420 through $\mathcal S_*$ stands unchanged.

What is dropped: the claims that $n=66,79,91,94$ are first crossings, and the four crossings of $n$ at $n=426,695,504,1246$. They need $\mathcal S_{\mathrm{DP}}$ to $t=1246$ and every smaller $n$, and remain script-only in S3427. Also dropped: the comparison with "all asymptotic rank constants of S2442", which has only an unnamed $c_0$.

Clause 4 uses only upper bounds on $\mathcal S_{\mathrm{DP}}$ from $(2t)^2+2\mathcal S_{\mathrm{DP}}(t-2)$, and exact binomials; each is a finite check, written out in the note.

## Evidence

`attacks/round38-prove/P08-note.md`, section S3425.

## History

- 2026-10-31 created in round 38 by agent P08 as the successor of S3425.
- 2026-10-31 round 38 referee (`attacks/round38-prove/referee-Q15.md`): Minor. All four clauses hold; all binomials and both chains recomputed. Note's intermediates for $\beta(\frac13)$ are wrong from the fifth decimal; true value $0.2864998$ still rounds to $0.28650$. |
- 2026-10-31 Created in round 38 as the successor of S3425, with constant 16 from S4391, corrected rates and four finite bounds; see attacks/round38-prove/P08-report.md.
