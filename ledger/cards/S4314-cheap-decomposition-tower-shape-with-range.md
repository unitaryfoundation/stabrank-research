---
id: S4314
aliases: [S4314]
kind: theorem
title: tower shape of a cheap rank-attaining decomposition on the full cube, for epsilon < 3, epsilon' > epsilon/5 and n large
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round37-referee
uses: [S0001, S0041, S0100, S0101, S0164, S0169, S4180, S4212, S4234]
assumes: []
concludes: []
related: [S0480, S0174, S0173, S0162, S0106, S0056, S0426, S4214]
proofs: [attacks/round28-amax/05-referee-r25-04.md, attacks/round37-referee/referee-R25.md]
referees: [attacks/round37-referee/referee-R37.md]
superseded_by:
tags: [exact, 2-adic, exchange, lattice, tower, successor, round37]
lean:
statement_sha: 435f82b316a3e3cc
---

## Statement

Let $0\le\epsilon<3$, $\epsilon'>\epsilon/5$ and $n\ge n_0(\epsilon,\epsilon')$. Let $\mathbf 1_{\Lambda_5}=\sum_{l\le M}b_ls_l$ be a rank-attaining decomposition with $M\le n^{2+\epsilon}$ whose pieces form a lattice-maximal basis $B$ of their span $V$ ([[S0101]]; such a basis exists and is again rank-attaining), with full-cube depth $e=e^{\min}(V,\mathbf 1_{\Lambda_5})$, classes $J_j$, $W_j$, carries $c_j$ ([[S0164]]). A level is an integer $0\le j<e$; let $\kappa$ be the number of levels with $J_j\ne\emptyset$ and, for such $j$, let $r_j$ be the number of consecutive levels after $j$ with empty class. Then $e\ge1$, and for every real $0\le T\le n^{3/5-\epsilon'}$, with $\beta=\frac25(T+1-a_N)-3$: (i) $e\ge e^*_T>\beta$; (ii) $e\le\sum_{J_j\ne\emptyset}(1+r_j)\le\kappa\,(1+\max_jr_j)$; (iii) for every level $j$ with $J_j\ne\emptyset$: $a_{\max}(V_{W_j})\ge j+1+r_j$, $\chi(c_j)=|W_j|$, $c_j$ is not a stabilizer state when $|W_j|\ge2$, and $\bar c_{j-1}=\sum_{J_j}\mathbf 1_{A_h}$ over $\mathbb F_2$; (iv) if $a_{\max}(V_W)\le C\log_2|W|$ for every sub-web $W\subseteq B$ then $\kappa\ge e/(C\log_2M)>\beta/(C\log_2M)$; (v) $|W_{e-1}|\log_2|W_{e-1}|>\beta$.

## Description

Corrected form of [[S0480]], Overclaimed in `attacks/round37-referee/referee-R25.md`.

What was wrong. S0480 sealed no relation between $\epsilon$ and $\epsilon'$ and no large $n$, while (i), (v) and the last inequality of (iv) rest on [[S4234]](4). If $\epsilon'\le\epsilon/5$ the count gives nothing, and at $\epsilon\ge3$ the hypothesis on $M$ is empty, so (i) would be an unconditional depth bound. No counterexample is known: $\beta\ge0$ needs $n$ in the hundreds, where no rank-attaining decomposition is known.

What changed. The three conditions of [[S4234]](4) are added to the first sentence. "Level" and "free run" are written with the range R25 reads them in: $0\le j<e$, since [[S0164]] defines $c_j$ only there, and at $j=e$ the shadow clause would be false by [[S4212]](1). $T$ is real and nonnegative as in S4234. $e\ge1$ is now stated. For every $n$, with $e\ge1$ and no relation on $\epsilon,\epsilon'$, these still hold: $e\ge e^*_T$, (ii), (iii), (iv) up to $\kappa\ge e/(C\log_2M)$, and $|W_{e-1}|\log_2|W_{e-1}|\ge e$.

Proof. $e\ge1$: pick $\epsilon''\in(\epsilon/5,3/5)$, which exists as $\epsilon<3$; at $T=n^{3/5-\epsilon''}$ the threshold is $\ge0$ for large $n$, so [[S4234]](4) gives $e>0$. (i): $e=e(B,\mathbf 1_{\Lambda_5})$ by [[S0101]], $b|_H$ solves the off-$U$ system, so $e\ge e_H(T)\ge e^*_T$ by S4234(1), and $e^*_T>\beta$ by S4234(4). (ii): every level is nonempty or lies in the run of a nonempty level. (iii): [[S0169]] at $j+r_j<e$, with $W_{j+r_j}=W_j$, and [[S4212]]. (iv): $1+r_j\le a_{\max}(V_{W_j})-j\le C\log_2M$. Here $C>0$ and $M\ge2$ are forced, as $a_{\max}(V_{W_{e-1}})\ge e\ge1$. (v): [[S4180]] for $V_{W_{e-1}}$, of dimension $|W_{e-1}|$, with $a_{\max}(V_{W_{e-1}})\ge e>\beta$.

## Evidence

- `attacks/round28-amax/05-referee-r25-04.md`, Section 12.
- `attacks/round37-referee/referee-R25.md`, clauses that stand and the note on S0480.

## History

- 2026-10-31 created in round 37 by agent Y15 as the corrected form of S0480.
- 2026-10-31 Created as corrected form of S0480: the three range conditions of S4234(4) added, levels written out; attacks/round37-referee/Y15-report.md.
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R37.md`): Minor. $e\ge1$ and (i)-(v) rederived from S4234(1),(4), S0101, S0169, S4212, S4180. The sealed text leaves $a_N$, $e^*_T$, its $U$ and $c_{-1}$ undefined; one line imports them. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
