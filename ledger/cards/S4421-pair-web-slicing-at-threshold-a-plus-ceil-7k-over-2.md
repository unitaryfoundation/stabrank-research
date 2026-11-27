---
id: S4421
aliases: [S4421]
kind: theorem
title: Pair-web slicing at threshold a + ceil(7k/2) for every a >= min(k, a_N), and the k = 2, 3 bounds
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round38-prove
uses: [S0041, S0047, S2243, S3621]
assumes: []
concludes: []
related: [S2544, S3832, S4064, S4170, S2880, S3631, S0351, S0338, S1125]
proofs: [attacks/round38-prove/P11-note.md#s2544]
referees: [attacks/round38-prove/referee-Q20.md]
superseded_by:
tags: [Dicke, pair-web, slicing, second-layer, third-layer, successor, round38]
lean:
statement_sha: 58e3b44cafeff949
---

## Statement

Let $k\ge2$, $n\ge k$, $N=\binom nk$, $a_N=\lceil\log_2N\rceil$, let $a$ be an integer with $a\ge\min(k,a_N)$, and $T_a=a+\lceil7k/2\rceil$. Let $D_k$ be as in [[S0041]] and $h$ the Hilbert function of [[S0047]]. Let $\mathbf 1_{\Lambda_k}=\sum_{l=1}^Mc_l\tau_l\mathbf 1_{A_l}$ with $c_l\in\mathbb Q(i)$ and $\mu_4$-valued Clifford phases $\tau_l$. For $T_1\ge T_2\ge T_a$ put $L_{T_1}=\{l:\dim A_l\le T_1\}$, $H=\{l:\dim A_l>T_1,\ v_\varpi(c_l)\le-3\}$ and
$$U^{\mathrm{pair}}=\bigcup_{l\in L_{T_1}}A_l\ \cup\bigcup_{P\in\binom H2:\ A_P\ne\emptyset,\ \dim A_P\le T_2}A_P.$$

1. For every $E\subseteq\mathbb F_2^n$ containing $\mathrm{Ov}_3(H)\setminus U^{\mathrm{pair}}$,
$$\binom nk\le|L_{T_1}|D_k(T_1)+\binom{|H|}2D_k(T_2)+h_E(k).$$
2. If $T_1=T_2=T$ and $h_E(k)\le(1-\eta)N$ with $\eta\in(0,1]$, then $M\ge(\eta N/D_k(T))^{1/2}$; and if moreover $\binom{|H|}2D_k(T)\le\eta N/2$, then $M\ge\eta N/(2D_k(T))$.
3. If in addition to the first hypothesis of clause 2, $k=2$, $n\ge3$ and $|H|\le\sqrt\eta\,n/(T+2)$, then $M\ge\eta N/(4D_2(T))$.

## Description

Successor of [[S2544]], and [[S3832]] with $a_N$ replaced by any $a\ge\min(k,a_N)$. Deep means valuation $\le-3$, as in [[S2243]], and low means ambient dimension.

S2544 had $H_{\mathrm{deep}}$ defined by hull dimension and an undefined $\delta_l(\cdot)$, and its capacity for shallow high pieces rested on refuted [[S2543]]. Those steps have no replacement, so this card uses ambient dimension. The other objection to S2544, that $a_N\approx\log_2n$ lies below the closure threshold, was not a real obstacle: [[S3621]] isolates a layer point with the subcube above it, so $a$ may be $k$. Hence S2544's thresholds $a_N+11$ ($k=3$), $a_N+8$ ($k=2$) are legal here, and so are the constants $14$, $9$, at which $D_3(14)=470$, $D_2(9)=46$ and the logarithms in S2544's rates disappear. The term $D_{k-1}(n)$ is not needed.

Proof: [[S2243]] at $T_1$ gives a web of depth $\le4$ equal to the layer off $U_{\le T_1}\cup\mathrm{Ov}_3(H)$. Drop the low pairs, and apply [[S3621]](1) with exceptional set $U^{\mathrm{pair}}\cup E$. If $\Lambda_k$ lies in that set, count directly. Clause 2 uses $|L_{T_1}|+\binom{|H|}2\le\binom{M+1}2$. Clause 3 uses $D_2(T)\le\frac12(T+2)^2$.

## Evidence

`attacks/round38-prove/P11-note.md`, section S2544. Route 13, `attacks/round31-argon/13-dicke-k2-k3-outside-protrusion.md`, Theorem 4.2. Template: `attacks/round35-repair/W2-C-note.md`, section S3832.

## History

- 2026-10-31 created in round 38 by agent P11 as successor of S2544.
- 2026-10-31 round 38 referee (`attacks/round38-prove/referee-Q20.md`): Correct. S2243 at $T_1\ge k$; pair pieces lie on $A_P$; S3621(1) at $X=U^{\mathrm{pair}}\cup E$ with $a\ge\min(k,\lceil\log_2\lvert P\rvert\rceil)$; direct count if $\Lambda_k\subseteq X$. Clauses 2, 3 are arithmetic, rechecked. 
- 2026-10-31 Created in round 38 as successor of S2544: S3832 with $a_N$ replaced by any $a\ge\min(k,a_N)$, via S3621; see attacks/round38-prove/P11-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
