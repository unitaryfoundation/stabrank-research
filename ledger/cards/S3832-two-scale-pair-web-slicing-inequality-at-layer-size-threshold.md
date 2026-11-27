---
id: S3832
aliases: [S3832]
kind: theorem
title: Two-scale pair-web slicing inequality with the layer-size threshold a_N = ceil(log_2 C(n,k))
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S0047, S2243, S4170]
assumes: []
concludes: []
related: [S2707, S2565, S2244, S0740, S3833]
proofs: [attacks/round35-repair/W2-C-note.md#s3832]
referees: [attacks/round36-referee/referee-N88.md]
superseded_by:
tags: [Dicke, two-scale-slicing, pair-web, successor]
lean:
statement_sha: 9b28722a9b0b3e67
---

## Statement

Let $k\ge2$, $N=\binom nk$, $a_N=\lceil\log_2N\rceil$, $D_k(T)=\binom T{\le k}$, and let $h$ be the Hilbert function of [[S0047]]. Let $\mathbf 1_{\Lambda_k}=\sum_{l=1}^Mc_l\tau_l\mathbf 1_{A_l}$ with $c_l\in\mathbb Q(i)$, set $T_*=a_N+\lceil7k/2\rceil$, and let $T_1\ge T_2\ge T_*$ be integers. Put $L_{T_1}=\{l:\dim A_l\le T_1\}$, $H^{>T_1}_{\mathrm{deep}}=\{l:\dim A_l>T_1,\ v_\varpi(c_l)\le-3\}$, and
$$U^{\mathrm{pair}}_{T_1,T_2}=\bigcup_{l\in L_{T_1}}A_l\ \cup\bigcup_{P\in\binom{H^{>T_1}_{\mathrm{deep}}}2:\ A_P\ne\emptyset,\ \dim A_P\le T_2}A_P.$$
Then for every $E_{\mathrm{ov}}\subseteq\mathbb F_2^n$ containing $\mathrm{Ov}_3(H^{>T_1}_{\mathrm{deep}})\setminus U^{\mathrm{pair}}_{T_1,T_2}$,
$$\binom nk\ \le\ |L_{T_1}|\,D_k(T_1)+\binom{|H^{>T_1}_{\mathrm{deep}}|}2D_k(T_2)+h_{E_{\mathrm{ov}}}(k).$$

## Description

The inequality that clause 1 of the deprecated [[S2707]] attributes to [[S2565]]. Sealed [[S2565]] is a different statement; the inequality is route 14 Theorem 5.1, never carded. Corrections:
1. The threshold uses $a_N=\lceil\log_2\binom nk\rceil$. The route's $a_N=\lceil\log_2(M+\binom M2)\rceil$ can be below the threshold of [[S0052]], which isolates layer points, so the route's claim is unproved for small $M$.
2. [[S0052]] is named. The exception set is handled by treating $\mathbf 1_{\Lambda_k}-W$ as point pieces, whose coefficients [[S0052]] leaves free.
3. $h$ is the Hilbert function, and $E_{\mathrm{ov}}$ is a cover in $\mathbb F_2^n$, on and off the layer. A cover on $\Lambda_k$ only does not suffice.
4. The route's term $D_{k-1}(n)$ is not needed.

Clause 2 of [[S2707]] needs no card: it is [[S2702]](2), last line, at $k=3,5$.

## Evidence

Proof: `attacks/round35-repair/W2-C-note.md`, section S3832. Route 14, Theorem 5.1. Gap found by `attacks/round35-repair/referee-R05.md`.

## History

- 2026-10-30 created in round 35 by agent W2-C as successor of S2707, clause 1.
- 2026-10-30 $k\ge2$: the exception step is S4170(3); attacks/round36-referee/Y1-report.md.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N88.md`): Correct. S2243 at $T_1$, drop low pairs, S4170(3) with $e=4$, $a=a_N$, exception $E=U^{\mathrm{pair}}\cup E_{\mathrm{ov}}$, then subadditivity. The note's S0052 citation is covered by S4170. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
