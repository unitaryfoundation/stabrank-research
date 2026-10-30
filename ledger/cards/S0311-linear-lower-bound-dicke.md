---
id: S0311
aliases: [S0311]
kind: theorem
title: chi(D^n_k) >= ceil((n - k + 1)/2), also for every nowhere-zero weighting of the layer
status: refereed
date: 2026-10-02
round: attacks/dicke-program
uses: [S0001, S0004, S0030, S0317]
related: [S0317, S0062, S0349]
proofs: [writeup/series/03_linear_lower_bound.tex]
referees: [attacks/round35-repair/referee-R01.md]
superseded_by:
tags: [Dicke, lower-bound, W-state]
lean: partial: Dicke.W.Lower.dicke_linear_lower, Dicke.W.Lower.w_weighted_lower (the unweighted bound chi(D^n_k) >= ceil((n - k + 1)/2) for every n >= k >= 1, and the weighted bound at k = 1; the weighted bound for k >= 2 is not formalized)
statement_sha: 7deb386c00c21f8e
---

## Statement

For every $n\ge k\ge1$, $\chi(D^n_k)\ge\lceil(n-k+1)/2\rceil$, and the same bound holds for $\sum_{|x|=k}\alpha_x|x\rangle$ with all $\alpha_x\ne0$.

## Description

Note 3, Theorem 3: restrict $k-1$ coordinates to $1$, which leaves a nowhere-zero weighting of the $W$ state on $n-k+1$ qubits, and apply the weighted $W$ theorem. Note 3 cites the $W$ theorem as a black box ([[S0030]], Farrokh's $\chi(W_n)=\lceil n/2\rceil$); Note 6e reproves its weighted form inside the series ([[S0317]], $k=1$), so the dependence on [[S0030]] can be replaced by [[S0317]]. Theorem 5 of Note 3 explains why projection separation stops here: a stabilizer map that loses $L$ terms per $q$ qubits certifies only $\Omega(n)$, and no map is known that loses more than a bounded number of terms of an arbitrary decomposition of $D^n_2$ per qubit. Equality cases are classified in [[S0349]].

## Evidence

`writeup/series/03_linear_lower_bound.tex` (Theorem 3, Theorem 5, Propositions 8 and 9).

Lean (2026-10-05): `Dicke.W.Lower.dicke_linear_lower` proves `(n - k + 2) / 2 <= stabRankP 2 (dickeVec n k)` for `1 <= k <= n` by induction on `k` from `w_lower` and slice monotonicity (`stabRankP_dickeVec_le_succ_right`); `Dicke.W.Lower.w_weighted_lower` proves `(m + 1) / 2 <= stabRankP 2 psi` for every `psi = zeta |0^m> + sum_i alpha_i |e_i>` with all `alpha_i != 0` (the class `WLike`); axioms audited in `lean/Dicke/W/Audit.lean` (propext, Classical.choice, Quot.sound only).

## History

- 2026-10-02 card created from Note 3 of the Dicke series.
- 2026-10-05 `lean:` field added (partial).
- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R01.md`): Correct. Restriction to a weighted W state with S0030 and S0317 ($k=1$) proves both clauses for all $n\ge k\ge1$. |
