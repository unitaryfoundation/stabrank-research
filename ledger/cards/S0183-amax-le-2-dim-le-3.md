---
id: S0183
aliases: [S0183]
kind: theorem
title: a_max(V) <= 2 for every stabilizer-spanned V of dimension <= 3; e_min(t) <= 2 for chi(t) <= 3
status: refuted
priority: normal
date: 2026-10-02
round: attacks/round25-exchange
uses: [S0001, S0041, S0100, S0184, S4181]
related: [S0205, S0122, S0055, S0057, S0056, S0421, S0584]
proofs: [attacks/round25-exchange/05-small-rank-ground-truth.md]
referees: [attacks/round29-depth/24-referee-r25-05.md]
superseded_by: S4220
tags: [exact, 2-adic, exchange, rank-3, lattice]
statement_sha: a958df14a0790db2
---

## Statement

Let $V\subseteq\mathbb Q(i)^{2^n}$ be spanned by at most $3$ independent stabilizer states. Then every integral $t\in V$ satisfies $e^{\min}(V,t)\le2$, i.e. the exponent $a_{\max}(V)$ of $L_V/L_S(V)$ (route 01 Def 2.0) is at most $2$. Consequently $e^{\min}(t)\le2$ for every integral $t$ with $\chi(t)\le3$. The presented depth of an integral vector in a $3$-dimensional stabilizer basis can be $4$, and it is always reduced to $\le2$ by one pair exchange inside $V$: a $Z$-type Pauli pair $\{s,(-1)^\ell s\}$ replaced by the two halves, a pair $\{\tau s,\bar\tau s\}$ replaced by real phases, or an overlap-$1/2$ pair replaced by a piece and a twisted half.

## Description

Rank-3 ground truth for the exchange question [[S0057]]. By the configuration lemma [[S0184]] a deep web of size $3$ is same-flat, nested, a split, or a triangle of cosets; splits and triangles have multiplicity $\le2$ and presented depth $\le2$ directly; the nested case reduces to a pair after replacing $s_2$ by $\varpi^{-a}(s_2-\tau_0s_1)$ (a Clifford piece on a subflat); the same-flat case is a lattice computation in $R^2/L'$, $L'$ spanned by the difference vectors $(\tau(x)-1,\tau'(x)-1)$, showing presented depth $\ge3$ only for the triples $\{1,\tau,\bar\tau\}$ and $\{1,(-1)^\ell,i^\ell(-1)^{q'}\}$, both of which contain shallower bases. Minimality is not used: at rank $\le3$ depth is a lattice phenomenon. Example with presented depth $4$ and $\chi=3$: $\mathbf 1_{\{\ell=0\}}+\mathbf 1_{\{\ell=1,\,y_1y_2+y_3y_4=1\}}=\frac34\mathbf 1_A+\frac14(-1)^\ell\mathbf 1_A-\frac12(-1)^{q''}\mathbf 1_{\{\ell=1\}}$ on $\mathbb F_2^5$.

Presented depth $\ge3$ occurs only in (b') with the ratio $\tau=\bar\tau_1\tau_2$ constant off $A_3$ (presented $\le4$) and in (c) for the triples (T1) $\{1,\tau,\bar\tau\}$, $\tau$ with $\ge3$ values, and (T2) $\{1,(-1)^\ell,i^\ell(-1)^{q'}\}$ (presented $\le3$ per the route; exactly $3$ in all 881 sampled cases); [[S0185]] uses this finer list from the proof. **Precise list of the exchanges (referee, round 29 route 24)**, replacing the loose wording of the Statement's last sentence: (i) the Pauli pair $\{s,(-1)^\ell s\}\to\{s\vert_{\ell=0},s\vert_{\ell=1}\}$: (T2), and real (b') of codimension 1 with $q'\equiv1$ on $A_3$; (ii) $\{\tau s,\bar\tau s\}\to\{(-1)^qs,(-1)^{q+\lambda}s\}$: (T1); (iii) one member of a pair of overlap $1/2$ (or $2^{-1/2}$) replaced by another stabilizer ray of the pair's span: $\mathbb Z_4$ (b') $\{s,\tau_0i^\ell(-1)^{\ell q'}s\}\to\{s,i^{q'}s\vert_{\ell=1}\}$ (twisted half), and real (b') of codimension 2, or of codimension 1 with $q'$ non-constant on $A_3$, $\{s,(-1)^{\ell_1\ell_2}s\}\to\{s,s\vert_{\ell_1=\ell_2=1}\}$ (a quarter, not a twisted half). The overlap-$1/2$ spans have exactly three pairwise overlap-$1/2$ rays ([[S0122]]), so (iii) is one pair exchange inside the pair's span in every case.

## Evidence

`attacks/round25-exchange/05-small-rank-ground-truth.md` Theorem 2.1, Example 2.2, Theorem 6.1.

Referee: `attacks/round29-depth/24-referee-r25-05.md` (section S0183). Random check `uv run --with numpy python -u scripts/run_capped.py --gib 4 --floor 6 scripts/r29_24_rank3.py 6000 7` (log `attacks/round29-depth/logs/r29_24_rank3.log`): 3922 independent 3-dim stabilizer spans on 3 to 5 qubits, biased to the four shapes of [[S0184]], all with $a_{\max}\le2$; presented depth up to $4$ (only in (b')); all 892 spans with presented depth $\ge3$ are (T1), (T2) or (b') with ratio constant off $A_3$. Example 2.2 exactly: $L_V/L_B$ exponents $[0,0,4]$, $L_V/L_S$ exponents $[0,0,2]$, $7$ rays (`scripts/r29_24_rank2.py`).

Refuted in round 36: the counterexample is in `attacks/round36-referee/referee-N59.md`, under this card.

## History

- 2026-10-02 created in round 25 by agent 05.
- 2026-10-10 refereed Correct after fixes by round 29 route 24 (`attacks/round29-depth/24-referee-r25-05.md`): every case of the route's Theorem 2.1 re-derived ((H), ($\Delta$) by Cramer, (b') codimension analysis, (c) lattice computation mod $2$); the bound $a_{\max}\le2$ and "one pair exchange suffices" are correct. Fix: the Statement's list of exchange kinds is descriptive and does not literally cover the real (b') cases of codimension 2 (quarter instead of twisted half); the exact list is in the Description. Statement unchanged. Status set to refereed.
- 2026-10-30 Edge S0110 re-pointed to S4181: only depth at most 2 in the pair is used, in every same-flat case; see attacks/round36-referee/Y2-report.md.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N59.md`): Wrong. Depth bounds hold, but the sealed exchange list fails: an explicit 4-qubit $V$ has presented depth 4 and exactly five rays, with no Pauli pair, no $\{\tau s,\bar\tau s\}$ pair and no half of any kind. |
- 2026-10-31 Exchange list false: attacks/round36-referee/referee-N59.md has a 4-qubit span needing a quarter. Bounds stand in S4220; see attacks/round36-referee/Y6-report.md.
