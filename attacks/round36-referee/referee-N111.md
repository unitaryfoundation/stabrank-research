# Referee batch N111

Cards: S0337, S0363, S0364, S0367. Date 2026-10-31.

Proof pointers, as `lists/N111.md` names them: `referee-N57.md` for S0337, `referee-N106.md` for the other three. The private pointers were not opened. The verdicts judge those public proofs against the sealed Statements. No History of a batch card was read before the verdicts below were written. No computation was run; the checks are by hand.

## Table

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S0337 | Correct | yes | N57's proof closes: $(\Pi\psi)|_F=\frac12\psi_{a-2,b}$ gives $\gamma(a,b)\ge cb+\gamma(a-2,b)$, symmetrically on the right, and $cb+f(a-2,b)=f(a,b)+ca_0$ closes the induction. Base case and last clause rechecked. |
| S0363 | Correct | yes | N106's proof closes: $\langle00|_{ij}Q\psi_{a,b}=0$ for any $u_R$ and phase, so $\psi_{a-2,b}$ lies in a span of dimension at most $d$ of scalar stabilizer states. Checked at $(3,3)$: bound $1$ attained. |
| S0364 | Correct | yes | N106's proof closes: S0316 parity; all $u_R=0$ forces $|T|\ge b\lceil a/2\rceil>\lceil a/2\rceil\lceil b/2\rceil\ge\gamma(a,b)$ (S0030, S0318); the opposite sign annihilates the term, so the drop is at least $1$. |
| S0367 | Correct | yes | N106's proof closes with the sealed constants: row count, $12$ classes times $2$ signs through $Z_Ls=-s$, S0363 at $a=3$, giving exactly $51\lceil b/2\rceil\le49|T|+2|T_E|$. |

## Clauses that stand

Every verdict is Correct, so no list is needed. All clauses of all four cards stand.

## `uses` corrections

- S0337: S0316 is listed but N57's proof never invokes it. Nothing is missing. The private proof was not judged, so this applies only if N57 is the pointer.
- S0363: none. S0337 supplies only the definition of the drop.
- S0364: none. All seven listed cards are invoked; S0337 only for the definition of the drop.
- S0367: none. S0326 supplies only the definition of $\mathcal D(3,b)$, S0337 only the drop. S0318 need not be added, since $\gamma(1,b)=\chi(W_b)$ follows from S0030 by restriction to $\langle1|$.

## Notes

Two standard facts carry all four proofs and have no card in these `uses`. (F1) $\Pi s$ is $0$ or a scalar multiple of a stabilizer state: if $Q\in\pm G$ for the stabilizer group $G$ of $s$, then $\Pi s\in\{s,0\}$; otherwise $Q$ anticommutes with some $g\in G$, and $\Pi s$ is stabilized by $\epsilon Q$ and the part of $G$ commuting with $Q$, a group of order $2^n$. (F2) $\langle0|_is$ is $0$ or a scalar multiple of a stabilizer state: F1 with $Q=Z_i$. I treat these as background, not as gaps. Neither is a Minor repair of a proof step.

**S0337.**
1. For $x\in F=\{x_i=x_j=0\}$ with $i,j\in\mathrm{supp}\,u_L$, the string $x+u$ has left weight at least $2$, whatever $|u_L|$ and $u_R$ are. So $(Q\psi)|_F=0$.
2. N57 leaves $\chi(\Pi\psi)\ge\gamma(a-2,b)$ implicit. It is restriction of a decomposition to $F$, by F2. For $a=2$ the restriction is $0$ and the bound is empty.
3. Let $f(a,b)=\frac c2ab-\frac{ca_0}2(a+b)$. If $a<a_0$ then $f=\frac c2(b(a-a_0)-a_0a)\le0$, and $f$ is symmetric. This covers the cells with a zero index.
4. In the step, $|u_L|\ge2$ forces $a\ge2$, so the recursion stays in $a,b\ge0$. The same holds on the right. $f(a-2,b)=f(a,b)-cb+ca_0$ checks.
5. At $a_0=1$ the hypothesis is false, since $\psi_{1,1}$ admits no triple with $|u_L|\ge2$ or $|u_R|\ge2$. The implication is then vacuous, so no clause is affected.
6. The proof uses one optimal decomposition per cell, so it proves slightly more than the sealed text.

**S0363.**
1. Step 2 needs only $x_i=x_j=0\Rightarrow(x+u)_i=(x+u)_j=1$. Neither $u_R$ nor the phase of $Q$ enters. $\Pi$ is linear, so $\Pi\psi=\sum c_s\Pi s$ for any decomposition; optimality and linear independence are not used.
2. $\langle00|_{ij}$ cannot raise dimension, so the images span dimension at most $d$. A spanning subset of scalar stabilizer states (F1, F2) gives $\gamma(a-2,b)\le d$.
3. Check on $T=\{u\otimes u,v\otimes v,|111\rangle|111\rangle\}$ at $(3,3)$ with $\Pi=(1-X_1X_2)/2$. It kills $u\otimes u$. It sends $v\otimes v$ to $(|001\rangle-|111\rangle)\otimes v$ and the third term to a multiple of $(|111\rangle-|001\rangle)\otimes|111\rangle$, which are independent. So $d=2$ and the drop is $1=3-\gamma(1,3)$.

**S0364.**
1. $Z_R\psi_{a,b}=-\psi_{a,b}$, so S0316 gives $Z_R$-eigenvectors. Then $Z_R$ lies in $\pm G$, every Lagrangian element commutes with it, and $|u_R|$ is even.
2. The support of $s$ is a coset of the $X$-parts of its Lagrangian, so all $u_R=0$ gives $s=t\otimes|y_s\rangle$ with $t$ a stabilizer state.
3. $\langle f_j|_R\psi_{a,b}=W_a$ and $\langle f_j|_Rs$ vanishes unless $y_s=f_j$. S0030 then gives at least $\lceil a/2\rceil$ terms for each $j$, on disjoint sets.
4. $\lceil b/2\rceil<b$ holds exactly for $b\ge2$, and $\lceil a/2\rceil\ge1$ for $a\ge1$, so the contradiction covers the sealed range. The only clause of S0318 used is the product upper bound, which is $\chi$ submultiplicative plus S0030.
5. Second clause: $Q_{u,v}s=\sigma s$ with $\sigma=\pm1$; take $\epsilon=-\sigma$. One zero image gives $d\le|T|-1$. Smallest case $(1,2)$ checks, with $XX$ on $R$.

**S0367.**
1. The $L$-support lies in $\{e_1,e_2,e_3,111\}$. Each row $e_i$ needs at least $\lceil b/2\rceil$ terms, since $\langle e_i|_L\psi_{3,b}=W_b$. $T_1$, $T_X$, $T_E$ partition $T$, so $3\lceil b/2\rceil\le|T_1|+3|T_X|+3|T_E|=|T|+2|T_X|+2|T_E|$.
2. In $T_X$, the element has $u_L\ne0$ of even weight in $\mathbb F_2^3$, so $|u_L|=2$: $3$ choices of $u_L$, $8$ of $v_L$. $Z_L$ commutes with $Q$ and $(0,1_L)$ lies in every Lagrangian here, so $Q\in$ Lagrangian iff $QZ_L\in$ Lagrangian.
3. Fix a representative $Q_c$ of each of the $12$ classes. Each $s\in T_X$ gets a class and the sign $\sigma$ with $Q_cs=\sigma s$. So $24$ pairs suffice, and some $(Q_c,\sigma)$ occurs on at least $|T_X|/24$ terms, which $\Pi=(1-\sigma Q_c)/2$ annihilates.
4. S0363 applies to non-optimal $T$, with $a=3$, $|u_L|=2$, so $|T_X|\le24(|T|-\lceil b/2\rceil)$. With $T_X$ empty this reads $|T|\ge\lceil b/2\rceil$, which holds.
5. $3\lceil b/2\rceil\le49|T|-48\lceil b/2\rceil+2|T_E|$ is the sealed inequality. $Z_Rs=-s$ is not used. Check at $(3,3)$: $T_E$ is empty and $147\ge102$.

## Flags outside the batch

- All four cards still have a private pointer only. To make `refereed` meaningful, add `attacks/round36-referee/referee-N57.md` (S0337) or `referee-N106.md` (the others) to `proofs`, and this file to `referees`.
- S0363 Description (not sealed): at $\psi_{3,6}$ "largest $c$ at most $1/3$" holds on the $L$ side only. The $R$ side gives $\gamma(3,6)-\gamma(3,4)=2$, so only $c\le2/3$ with the values $5$ and $3$.
- Sealed notation has no card: $Q_{u,v}$ and $u_L,u_R$ come from `writeup/series/06i_w_products_exact_cells.tex` lines 205-215, and "Lagrangian" is undefined. If S0316 leaves S0337's `uses`, no card there fixes $L$, $R$. The standard reading was used.
- S0364 rests on S0318 and S0367 on S0326, both `proved` and unrefereed. S0326 is used for its definition only; the S0318 clause used was rechecked above.
- F1 is stated for unit-entry states in S3781 (round 35). A short card for F1 and F2 would give the several cards that use them a citation.
- Process: I read `referee-N57.md` lines 1-45 as one range, so I saw its rows on S0350, S0374, S0378, S0421, S0422, S0563, S0580, more than `lists/N111.md` allows. None of it bears on these four verdicts.
