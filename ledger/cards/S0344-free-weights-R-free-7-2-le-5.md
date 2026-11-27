---
id: S0344
aliases: [S0344]
kind: theorem
title: free layer weights: delta_{7,2} + |e_6 + e_7> has rank <= 5, so R_free(7,2) <= 5 <= chi(D^7_2)
status: refereed
priority: archived
date: 2026-10-02
round: attacks/dicke-program
uses: [S0001, S0004, S0328]
related: [S0371, S0347]
proofs: [writeup/series/08e_free_weights_norms.tex, attacks/dicke-program/proofs/free_weights_and_filtration.tex, attacks/dicke-program/proofs/verify_free_hit.py]
referees: [attacks/round37-referee/referee-R23.md]
superseded_by:
tags: [Dicke, obstruction, exact-values]
statement_sha: 8668223aa931f94a
---

## Statement

Let $R_{\mathrm{free}}(n,k)$ be the least rank of a vector $\sum_{|x|=k}w_x|x\rangle$ with every $w_x\ne0$. With $A=\{x\in\mathbb F_2^7:x_2=0,|x|\text{ even}\}$, $u_A=\mathbf 1_A$, $v_A=i^{|x|}\mathbf 1_A$, $p=e_1+e_3+e_4+e_5+e_6+e_7$, $q=e_2+e_3+e_4+e_5$, $s_1=|e_6+e_7\rangle+|e_1+e_2\rangle+|q\rangle-|p\rangle$, $s_2=|e_2+e_3\rangle+|e_2+e_4\rangle+|e_2+e_5\rangle-|q\rangle$, $s_3=|e_2+e_6\rangle+|e_2+e_7\rangle$: all five are stabilizer states and $\delta_{7,2}+|e_6+e_7\rangle=\frac12(u_A-v_A)+s_1+s_2+s_3$. Hence $R_{\mathrm{free}}(7,2)\le5\le\chi(D^7_2)$: the vector with weight $2$ on one edge of $K_7$ and $1$ on the other twenty has rank at most $5$, and if $\chi(D^7_2)=6$ then the support of the second layer does not force the rank at $n=7$.

## Description

Note 8e, Theorem 3 (route record), with Proposition 2: $R_{\mathrm{free}}(n,k)\le\chi(D^n_k)$, symmetric in $k\leftrightarrow n-k$, monotone, $R_{\mathrm{free}}(n,1)=\lceil n/2\rceil$, $R_{\mathrm{free}}(n,k)\ge\lceil(n-k+1)/2\rceil$, fourth-root-of-unity weightings do not change $\chi$; $R_{\mathrm{free}}(6,2)=3$, $3\le R_{\mathrm{free}}(7,2)\le6$, $4\le R_{\mathrm{free}}(8,2)\le6$. The identity says that a rank-$5$ exclusion at $(7,2)$ must use the equal coefficients of the target, not just its support; the search misses recorded in the note are data, not theorems. Problem 5 there: the bounded-norm conjecture (coefficient norm $\|a\|_2^2=O(1)$ for some minimal decomposition) would give $\chi(D^n_k)=\Omega(n^k)$ through [[S0345]] and [[S0348]].

## Evidence

`writeup/series/08e_free_weights_norms.tex` (Proposition 2, Theorem 3, Problem 5); source `attacks/dicke-program/proofs/free_weights_and_filtration.tex`; hit verifier `attacks/dicke-program/proofs/verify_free_hit.py`, search logs `attacks/dicke-program/proofs/free_weights_hits.jsonl`, `attacks/dicke-program/proofs/free_weights_alt_runs.jsonl`.

## History

- 2026-10-02 card created from Note 8e of the Dicke series.
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R23.md`): Correct. Identity and all five stabilizer claims rechecked by hand; $5\le\chi(D^7_2)$ is S0328, which is in `uses`. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
