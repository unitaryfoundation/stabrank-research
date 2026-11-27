---
id: S1723
aliases: [S1723]
kind: theorem
title: the enlargement law holds with exponent 0 on spans of bounded multiplicity (dimension (nM)^(3 mu)), and only the deep web's multiplicity matters for one target
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round30-structure
uses: [S0100, S0741, S0820, S0821, S1722]
related: [S0828, S0832, S0983, S0442, S0666, S0562, S0986, S1726]
proofs: [attacks/round30-structure/06-log-enlargement.md]
referees: [attacks/round30-structure/14-referee-06.md, attacks/round36-referee/referee-N41.md]
superseded_by:
tags: [relaxed, enlargement, multiplicity, log-law, round30]
statement_sha: 5445fdeba8983e4b
---

## Statement

Let $n,M\ge2$. (a) If a stabilizer-spanned $V$ of dimension $M$ on $n$ qubits has a stabilizer spanning set of $M'$ states of multiplicity $\le\mu$, then $L_V\subseteq L_S(V')$ for a stabilizer-spanned $V'\supseteq V$ with $\dim V'\le(4\lfloor n/2\rfloor+5)^\mu\sum_{k=1}^{\mu}\binom{M'}k$; for a basis ($M'=M$) this is $\le(nM)^{3\mu}$. (b) If $t$ is integral and $t=\sum_{l\le M}b_ls_l$ with stabilizer states $s_l=\tau_l\mathbf 1_{A_l}$ such that the pieces with $v(b_l)<0$ have multiplicity $\le\mu$, then $\chi_R(t)\le M+(4\lfloor n/2\rfloor+5)^\mu\sum_{k=1}^{\mu}\binom Mk$, so $e^{(K)}(t)=0$ at that $K$. (c) Hence, for integral $t$, $\chi_R(t)\le(4\lfloor n/2\rfloor+5)^\mu\sum_{k=1}^\mu\binom{\chi(t)}k$ whenever $t$ has a rank-attaining decomposition of multiplicity $\le\mu$.

## Description

(a) is [[S1722]] with $(4\lfloor n/2\rfloor+5)(M+1)\le7nM\le(nM)^3$. (b): the pieces of non-negative valuation contribute an $R$-combination of at most $M$ states, so the deep sum $t_W$ is integral and lies in $L_{\mathrm{span}W}$; apply [[S1722]] to $\mathrm{span}W$. (c) is [[S1722]] applied directly to the span of the rank-attaining decomposition (which contains $t$, so $t\in L_V$). A spanning set of multiplicity $\le\mu$ contains a basis of multiplicity $\le\mu$, so (a) for bases covers every span with such a spanning set.

So the logarithmic enlargement law [[S0828]] holds, with exponent $0$ and $C=3\mu$, on every span with a basis of multiplicity $\le\mu$: in particular on every span of a rank-attaining decomposition of multiplicity $\le3$ (asked in round 30 for relaxed depth $O(\log M)$; exponent $0$ is stronger), on all sign chains ([[S0562]], [[S0983]]) and on the multiplicity-$3$ spans with unbounded $a_{\max}$ of [[S0666]]. With [[S0442]]: a deep web of multiplicity $\le2$ has depth $\le2$, one of multiplicity $3$ can have any depth, but either is removed at cost $O(n^3M^3)$. Likewise the depth-$0$ law [[S0832]] holds on targets with a bounded-multiplicity rank-attaining decomposition. A counterexample to S0828 with constants $C,C_0$ must have every stabilizer basis of multiplicity $>C/3$, so along any family refuting S0828 for all $C$ the least multiplicity is unbounded; tensor towers (multiplicity $M$) are the model case. Question [[S1726]] asks for the multiplicity form $e\le C_0\log_2(2\mu)$. The division lemma's exchange rate ([[S0986]]) is not needed at bounded multiplicity.

## Evidence

`attacks/round30-structure/06-log-enlargement.md` Corollary D1 and the paragraph "What is left of S0828".

## History

- 2026-10-10 created in round 30 by route 06.
- 2026-10-10 refereed Correct after fixes by round 30 route 14 (`attacks/round30-structure/14-referee-06.md`, S1723 section). The Statement was corrected before the first build: in (c), "Hence $\chi_R(t)\le\dots$ whenever $t$ has" became "Hence, for integral $t$, $\chi_R(t)\le\dots$ whenever $t$ has". Other fixes:
  - Description (c): "is (b) with every piece counted" was replaced by "S1722 applied directly to the span" ((b) would add $+M$).
  - Description: added that a multiplicity-$\le\mu$ spanning set contains a multiplicity-$\le\mu$ basis.
  - S0821 added to `uses`.

  Checked: $(2n+5)(M+1)\le7nM\le(nM)^3$ for $n,M\ge2$, $C=3\mu$, the scope (sign chains, S0666, rank-attaining decompositions of multiplicity $\le3$), and (b). Status set to refereed.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N41.md`): Correct. (a) to (c) follow from S1722, whose atoms, inclusion-exclusion, ladder and count I re-derived; $(2n+5)(M+1)\le7nM\le(nM)^3$ checked; $K\ge\chi(t)$ holds, so S0821(i) applies. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
