---
id: S4243
aliases: [S4243]
kind: theorem
title: Exact real Smith ceiling s_R(8) = 10, real single-flat bound for M <= 8, and cell-closure bound 8 at mu = 8
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round36-referee
uses: [S0420, S0425, S2100, S2101, S2103, S2162, S2163]
assumes: []
concludes: []
related: [S2221, S0131, S1908, S2107, S2109]
proofs: [attacks/round30-structure/28-referee25-general-mu-cells.md, attacks/round36-referee/referee-N48.md, attacks/round36-referee/referee-N32.md]
referees: [attacks/round36-referee/referee-N115.md]
superseded_by:
tags: [single-flat, cell-closure, real-stabilizer, smith-normal-form, m8, mu-8, affine-phase-cell, successor]
lean:
statement_sha: 7c7c2e7c0fe71ca3
---

## Statement

1. **(Exact real Smith ceiling at rank $M=8$.)** The universal maximum $\varpi$-valuation of the $M$-th invariant factor of an $N\times M$ $\{\pm1\}$-matrix of full column rank $M=8$ over $\mathbb Q$ is $s_{\mathbb R}(8)=10$.
2. **(Real single-flat bound for $M\le8$.)** For every single-flat real stabilizer family $V\subseteq\mathbb Q^N$ of dimension $M\le8$ in any $n$,
   $$a_{\max}(V)\le2\lceil\log_2M\rceil\le6,$$
   and at $M=8$ moreover $\varpi^6L_V\subseteq L_{\rm char}(V)\subseteq L_S(V)$, with $L_{\rm char}$ as in [[S2162]].
3. **(Cell-closure bounds for $\mu\le8$.)** Put $g(\mu)=2\lceil\log_2\mu\rceil$ for $\mu\le7$ and $g(8)=8$.
   - For every real stabilizer basis $B_S=\{\psi_1,\dots,\psi_m\}\subset\mathbb Q(i)^{2^n}$ of overlap multiplicity $\mu(B_S)\le8$ and $V=\mathrm{span}_{\mathbb Q(i)}(B_S)$, $r(V,V^{\rm cell})\le g(\mu(B_S))$.
   - For every general $\mu_4$ stabilizer basis $B_S\subset\mathbb Q(i)^{2^n}$ of overlap multiplicity $\mu(B_S)\le8$, the affine-phase-cell closure $V^{\rm acell}$ ([[S2103]]) satisfies $r(V,V^{\rm acell})\le g(\mu(B_S))$.

## Description

Corrected form of [[S2221]], verdict Overclaimed (`attacks/round36-referee/referee-N48.md`).

What was wrong. Clause 3 read $r\le2\lceil\log_2\mu\rceil\le8$ for $\mu\le8$. The proof treats $s_{\mathbb R}(7)=8$ as $2\lceil\log_28\rceil$, which is $6$. So at $\mu=8$ only $8$ is proved. No basis with $r>6$ is known; non-flat cells do reach $8$ ([[S4244]]), but there $r=0$. Whether $6$ holds at $\mu=8$ is open.

What changed. The bound at $\mu=8$ is $8$. Clause 1 keeps its value with a repaired proof. Clause 2 gains the form $\varpi^6L_V\subseteq L_{\rm char}(V)$, which the proof gives and which [[S2902]] and [[S3882]] use; N32 asked for it to be sealed. The `uses` drop [[S2109]]: the "single-ray character factoring" cited under that id is not there. [[S0425]], [[S0420]] are added for $M\le5$. "S2160(3)" does not exist, and no card is needed for that step.

Proof. (1) It suffices to take $N$ square and nonsingular, since $d_8$ of a tall matrix divides $d_8$ of a nonsingular $8\times8$ submatrix. Normalise so that $N\sim\mathrm{diag}(1,-2C)$ with $C$ a $7\times7$ $\{0,1\}$ matrix, $|\det C|\le32$ (Williamson). If $|\det C|=32$ then $N$ is Hadamard and $d_8\mid8$. Otherwise $v_2(d_8)\le1+4=5$. The route's "$4\mid d_j$ for $j\ge3$" is false and not needed. Attained: $z=(1,2,3,4,5,6,7,4)$ and the rows all-ones and $1-2\mathbf 1_S$ for $S=\{3,6,7\},\{4,5,7\},\{1,3,5,7\},\{1,4,5,6\},\{2,3,5,6\},\{1,2,6,7\},\{2,3,4,7\}$, each of $z$-sum $16$. Then $Nz=32e_0$, and the rank is $8$ since the matrix $C$ of these seven sets on columns $1,\dots,7$ has $|\det C|=16$.

(2) $M\le5$: [[S0425]], [[S0420]]. $M=6,7$: [[S2162]](3). $M=8$: the dual enumeration of [[S2162]] over sorted $z\in(\mathbb Z/2^{k-1})^7$, in `scripts/r30_28_real_M8.py`. Output quoted, not re-run. The route's prose (cosets of linear images, "$2{,}667$ orbits") does not describe the script and should be disregarded; the counts $294$ at $k=5$ and $454$ at $k=4$ are the script's. All these sets have $\epsilon_{\rm char}=4$. A vector of depth at least $8$ then has $\varpi^4c\in L_{\rm char}(P_z)\subseteq L_{\rm char}(P)$ by [[S2162]](2), and depth at most $6$ gives $\varpi^6c\in R^M$.

(3) $\mu\le7$: [[S2162]](3), [[S2163]](3). $\mu=8$: by [[S2101]](ii) and [[S2163]](2), non-flat cells have $|T|\le7$ with exponent at most $s_{\mathbb R}(7)=8$ ([[S2162]](1)), and flat cells have exponent at most $6$ by clause 2.

## Evidence

- `attacks/round30-structure/28-referee25-general-mu-cells.md`, Section 2.2.
- `scripts/r30_28_real_M8.py`.
- `attacks/round36-referee/referee-N48.md`, notes on S2221; `attacks/round36-referee/referee-N32.md`, S3882 notes 4 and 5.

## History

- 2026-10-31 created in round 36 by agent Y8 as corrected form of S2221.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N115.md`): Minor. Clause 1 re-derived, witness and $\lvert\det C\rvert=16$ checked by hand. Clause 2 needs one line from rational $c$ to the $K$-span. $M=8$ output quoted, not re-run. |
- 2026-10-31 Coordinator reran `scripts/r30_28_real_M8.py`: 294 sets at $k=5$ and 454 at $k=4$, all with $\epsilon_{\mathrm{char}}=4$. Results are in `attacks/round36-referee/README.md`.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
