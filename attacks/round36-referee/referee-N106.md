# Referee batch N106

Cards: S0363, S0364, S0367. Date 2026-10-30.

The only proof pointer on all three cards is `attacks/dicke-program/proofs/separability_3b/REPORT.md`, which is private and was not opened. No card names another pointer. The verdict is therefore Unverifiable, by rule 7 of `lists/PROMPT.md`.

A search of the ledger and of `writeup/series/` found no public proof. `writeup/series/06i_w_products_exact_cells.tex` lines 205-215 give only the definitions of $Q_{u,v}$, the drop and $c$-separability. "Holds as sealed" below rests on my own reconstructions in Notes, not on the pointer. No computation was run.

## Table

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S0363 | Unverifiable | yes | Only pointer is private, so unchecked. Holds by my own proof: $\langle00|_{ij}Q\psi_{a,b}=0$ for $i\ne j$ in supp $u_L$, so restricting $\Pi\psi_{a,b}$ gives $\psi_{a-2,b}/2$ in a span of dimension at most $d$. |
| S0364 | Unverifiable | yes | Only pointer is private, so unchecked. Holds by my own proof: S0316 parity; all $u_R=0$ would force $|T|\ge b\lceil a/2\rceil$, contradicting S0318; the opposite sign annihilates the term. |
| S0367 | Unverifiable | yes | Only pointer is private, so unchecked. Holds by my own proof: row count, pigeonhole over 24 pairs, and S0363 at $a=3$ give exactly $51\lceil b/2\rceil\le49|T|+2|T_E|$. |

## Clauses that stand

These stand on the reconstructions in Notes, not on the private pointer.

- S0363: the single clause, for every decomposition, not only optimal ones, for every $\epsilon$, for every $u_R$, and for $a=2$ trivially.
- S0364: both clauses, the Lagrangian element with $|u_R|\ge2$ and the triple with drop at least $1$.
- S0367: the single clause, for every $b\ge1$.

## `uses` corrections

Checked against my reconstructions only, since the report itself was not read.

- S0363: none. S0337 is invoked only for the definition of the drop.
- S0364: none. All of S0001, S0004, S0301, S0316, S0318, S0030, S0337 are invoked. S0337 is again only the definition of the drop.
- S0367: none required. $\gamma(1,b)=\lceil b/2\rceil$ follows from S0030, since $\psi_{1,b}=|1\rangle\otimes W_b$, so S0318 need not be added. S0337 is only the definition of the drop.

## Notes

**S0363.** Let $d=\dim\mathrm{span}\{\Pi s:s\in T\}$; the claim is $\gamma(a-2,b)\le d$.
1. Pick $i\ne j$ in supp $u_L$. Every string in the support of $\psi_{a,b}$ has exactly one $1$ on $L$, so none has $x_i=x_j=1$.
2. $Q_{u,v}$ flips $i$ and $j$, so $\langle00|_{ij}Q_{u,v}\psi_{a,b}=0$ whatever its phase. Hence $\langle00|_{ij}\Pi\psi_{a,b}=\frac12\langle00|_{ij}\psi_{a,b}=\frac12\psi_{a-2,b}$.
3. Each $\langle00|_{ij}\Pi s$ is zero or a scalar multiple of a stabilizer state, and these vectors span a space of dimension at most $d$ containing $\psi_{a-2,b}$. A spanning subset gives $\gamma(a-2,b)\le d$.
4. For $a=2$, the bound reads drop $\le|T|$, which is trivial.

**S0364.**
1. S0316 applies, with $P=Z_R$ and $Q$ any single $X_j$ with $j$ in $R$: each $s\in T$ is a $Z_R$-eigenvector. So every $(u,v)$ in its Lagrangian commutes with $Z_R$, and $|u_R|$ is even.
2. Suppose every term has $u_R=0$ throughout its Lagrangian. The support of $s$ is a coset of the $X$-parts of the Lagrangian, so $s=t\otimes|y_s\rangle$.
3. Applying $\langle f_j|_R$ gives $W_a=\sum_{y_s=f_j}c_st_s$, so at least $\lceil a/2\rceil$ terms have $y_s=f_j$ (S0030). These sets are disjoint for distinct $j$, so $|T|\ge b\lceil a/2\rceil$.
4. S0318 gives $|T|=\gamma(a,b)\le\lceil a/2\rceil\lceil b/2\rceil<b\lceil a/2\rceil$ for $b\ge2$, a contradiction. So some term has $u_R\ne0$, and by parity $|u_R|\ge2$. This is the first clause.
5. If $Q_{u,v}s=\sigma s$, take $\epsilon=-\sigma$. Then $\Pi s=0$, so $d\le|T|-1$. This is the second clause.
6. Smallest case: $a=1$, $b=2$, $T=\{\psi_{1,2}\}$, with $XX$ on $R$ in the Lagrangian.

**S0367.** Let $T_1$ be the terms with one-point $L$-support and $T_X=T\setminus(T_1\cup T_E)$.
1. Row count: for $i\le3$, $\langle e_i|_L$ of the decomposition is $W_b$, so at least $\lceil b/2\rceil$ terms have $e_i$ in their $L$-support (S0030). A term of $T_1$ serves at most one row and any other term at most three, so $3\lceil b/2\rceil\le|T|+2|T_X|+2|T_E|$.
2. Each $s\in T_X$ has a Lagrangian element with $u_R=v_R=0$, $u\ne0$. Since $Z_Ls=-s$, $|u_L|$ is even, so $|u_L|=2$.
3. That leaves $3\cdot8=24$ local Paulis. $Q$ and $QZ_L$ carry the same information on $\mathcal D(3,b)$, giving $12$ classes and, with sign, $24$ pairs.
4. Pigeonhole: some pair occurs on at least $|T_X|/24$ terms. The opposite sign annihilates them, so that triple has drop at least $|T_X|/24$.
5. S0363 at $a=3$: drop $\le|T|-\gamma(1,b)=|T|-\lceil b/2\rceil$. So $|T_X|\le24|T|-24\lceil b/2\rceil$.
6. Substituting in step 1: $3\lceil b/2\rceil\le49|T|-48\lceil b/2\rceil+2|T_E|$, the sealed inequality exactly.
7. The argument matches the card's Description, including both constants. Check at $(3,3)$ with the three-term decomposition of S0318: $147\ge102-2|T_E|$.

## Flags outside the batch

- S0337 is a theorem card with an unrefereed private proof, and these three cards use it only for the definition of the drop. A separate definition card, citing `writeup/series/06i_w_products_exact_cells.tex` lines 205-215, would remove that dependence.
- "Lagrangian", $L$ and $R$ are defined in no card in `uses`. $Q_{u,v}$ is defined only in `06i`. The reading here is the standard one; $L$, $R$ follow S0316.
- All three proofs are short and could have a public home. If the Notes above are used as a pointer, a different referee must check them, since I would then be the prover.
