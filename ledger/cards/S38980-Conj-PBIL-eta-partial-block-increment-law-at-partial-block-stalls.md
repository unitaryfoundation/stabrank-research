---
id: S38980
aliases: [S38980]
kind: conjecture
title: Conj PBIL_eta - PBIL with hypothesis f(c) < (1+eta) chi(W_m^j) in place of f(c) <= 2 chi(W_m^j); weaker than PBIL (S38761), still implies TG' (S38981), and every stage where it is used is a partial-block stall
status: stated
priority: parked
date: 2026-11-23
round: attacks/round59-bk-star
uses: [S0001, S0004]
assumes: []
concludes: []
related: [S38761, S38762, S38763, S38981, S38982, S38983, S38190, S38609, S38683]
proofs: []
referees: []
superseded_by:
tags: [W-tower, partial-block, increment-law, conjecture, stall-form]
lean:
statement_sha: 98bdb1cdb47fe67f
---

## Statement

There are $c_0>0$, $\eta\in(0,1]$, $\epsilon\in(0,1]$ and $m_0$ such that for all integers $m\ge m_0$ and $j\ge1$ with $\chi(W_m^{\otimes(j+1)})<m^{2+\epsilon}$, writing $\Psi=W_m^{\otimes j}$, $g=\chi(\Psi)$ and $f(c)=\chi(\Psi\otimes W_c)$, the following holds: for every integer $c$ with $\frac m2+1\le c\le m$ and $f(c)<(1+\eta)g$ there is an integer $r$ with $1\le r\le c-1$ and $f(c)-f(c-r)\ge c_0\,r\,g/m$.

## Description

The restart telescoping of S38763(a) invokes PBIL (S38761) only at partial blocks $b$ with $f(b)\le f(m)<(1+\delta)g$. So the hypothesis $f(c)\le2g$ may be strengthened to $f(c)<(1+\eta)g$ for a fixed $\eta$, which makes the conjecture weaker. PBIL implies it for every $\eta\in(0,1]$, and it still implies TG$'$ with $\delta=\min\{\eta,c_0/4\}$ (S38981).

What it buys: each stage where it is invoked is a *partial-block stall*, $\Delta_c=f(c)-g<\eta g$. So the stall rigidity S38609 and the profile S38683 hold at that stage with $\kappa_0=\Delta_c$, for a fresh optimal span of $\Psi\otimes W_c$ (their proofs use only $\langle e_i|_C(\Psi\otimes W_c)=\Psi$). Every move then has kernel at most $\Delta_c$, while the demand $c_0rg/m$ sits a factor about $m$ lower: a fine-scale statement.

Restatement checks.
1. Not TG$'$ in disguise: it constrains $f$ below every partially stalled block, and TG$'$ does not mention $f(c)$ for $c<m$.
2. Vacuous at steps with $f(\lceil m/2\rceil+1)\ge(1+\eta)g$. So it lies between TG$'$ and half-block $(1+\eta)$-growth, and below PBIL.
3. A rank statement, not a collapse witness. At a TG$'$ stall it must fail at some stage of every chain, which is how it gives TG$'$; this is the per-stage format the round accepted for PBIL.
4. The $T$-analogue is not asked (no partial-block vanishing structure).

## Evidence

`attacks/round59-bk-star/10-shared-moves.md` §1.1, §2.1.

## Attempts

- 2026-11-25 `attacks/round62-dicke-beyond-32-25/09-tdac-dense-clusters-and-tower-window.md` **partial**: [[S40727]](a.1),(b.2) proves PBIL_eta with r = 2 at every partial-block stall satisfying either D_C^avg(T) <= 3 m / (128 c_0) (non-NORM-BASED, all K) or D_C^*(T) <= c^2 K^(-1/2-o(1)) (NORM-BASED, K <= c^(2-o(1))), leaving only high-directional-diversity stalls.
- 2026-11-25 `attacks/round62-dicke-beyond-32-25/15-attacking-BJ4-SC-and-directional-diversity.md` **partial**: [[S41042]](d.2) strictly strengthens [[S40727]](a.1) non-NORM-BASED at all ranks K to f(c) - f(c-2) >= g / (96 kappa_bar_C^(0),avg(T; M_c)) for all c >= 8 using exact symplectic zero-intersection transversality and Kruskal-covering cancellation, leaving only high-component-count / high-diversity stalls.
- 2026-11-25 `attacks/round62-dicke-beyond-32-25/19-non-mst-common-pauli-and-exact-pruning.md` **partial**: [[S41123]](b.2) lifts [[S41042]](d.2) non-NORM-BASED at all ranks K to true common-Pauli covering f(c) - f(c-2) >= g / (96 C_bar_cp^(0),avg(T; floor(c/2) - 2)) for all c >= 6, killing common-Pauli-clustered partial-block stalls while leaving high-covering-number stalls open.
- 2026-11-25 `attacks/round62-dicke-beyond-32-25/25-bounded-distance-connectivity-and-shell-pruning.md` **partial**: [[S41362]](c.2) uses non-NORM-BASED code-projector R5 to prove uniform directional ball-size caps |B_{d_C}(u, s-1)| < 2 eta g (and < 12 s eta g / c at an averaged stage c') around every fat term at all ranks K, forcing multi-scale independent packings E[alpha(G_{s-1})] > max(3/(20 eta), c/(40 s eta)) for 1 <= s <= floor(c/8).

## History

- 2026-11-23 created in round 59 (wave 2) by line 10.
- 2026-11-23 adopted into the ledger from round 59 (`attacks/round59-bk-star/`).
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction. Priority was high.
