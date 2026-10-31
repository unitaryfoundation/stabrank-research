# Referee batch N60 (S0921, S0922, S0923)

Date 2026-10-30. Proof pointer for all three: `attacks/round29-depth/16-zero-one-chains.md`. Definitions read: S0001, S0100, S0562, S0662, S0920. No earlier referee file or History was read before these verdicts.

## 1. Table

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S0921 | Correct | yes | Blockwise count rechecked clause by clause: Lemma 2.1, cases (a), (b), (c), $M=\sum_b\mathrm{own}(b)$, the two-strand count, and all eight $0/1$ patterns at level $0$. |
| S0922 | Correct | yes | Family grouping is a partition of blocks; every $(g,z,\nu)$ pattern costs at most $2$; internal codimension-$2$ blocks have $r_b\ge2$ since $\lvert T\setminus P\rvert=3\lvert P\rvert$; the sum gives $M-\beta_0-\beta'_+$. |
| S0923 | Minor | yes | Formulas hold. The $\nu$-dependent consequences need $N_b\ne\emptyset$, which the sealed phrase "N-cell (value $\nu$)" supplies only implicitly; without it the valuation clause fails (example in the notes). |

## 2. Clauses that stand

No card here is below Minor. For S0923, the coordinate formulas and the sibling congruence hold on every block; the formulas for $x_{F_b}$ and the valuation clause hold exactly on blocks with both cells nonempty.

## 3. `uses` corrections

- S0921: none. All five listed cards are invoked (S0001 for $\chi$, S0100 for rank-attaining, S0562 and S0920 for the chain, S0662 for the two-strand clause). S0663 is only a remark and is correctly in `related`.
- S0922: none. S0921 is invoked for cases (a) and (c). Lemma 3.1 (S0923) is cited in Evidence, but the proof needs only constancy on cells, which it re-derives, so `related` is right.
- S0923: none. S0100 supplies $R$, $L_V$ and $v$.

## 4. Notes

**S0921.**
- Pieces meeting a block $b=T\times\{k\}$, $k\ge1$: only the parent $B$ (by (i) and disjoint translates), $u'_b$, and the $B_{F_j}$ with $F_j\subseteq T$ (by (iii)). So $t$ is constant on cells, and $\sum_b\mathrm{own}(b)$ matches the piece count of S0562.
- Lemma 2.1 is right: $i^{j\ell}\mathbf 1_T$ with $\ell$ an affine form is one stabilizer state for all $j$. In (a) the three subcases cover everything and each gives rank $\le r_b$; $N$ is a flat by (ii) when $H\ne\emptyset\ne N$.
- (c): $N,H\ne\emptyset$ comes from independence of $u^0_a,u'^0_a$, and no flatness of $N$ is used, so arbitrary $q_0$ is fine. Rank $\le r_b+1=\mathrm{own}(b)-1$.
- Two-strand: $\beta_0=1$, $\beta_+=2(L-1)$, $M=4L+2$. I checked independence of the $4L+2$ pieces top-down without non-degeneracy, so the hypothesis $M=\dim V$ is automatic. Eight patterns at level $0$: ranks $0,1,1,2,2,2,2,1$, so $\le2$, total $2+2(L-1)+2=2L+2$.
- Rank-attaining means $\dim V=\chi(t)$ (S0100), so $\chi(t)\le M-1$ gives the conclusion.

**S0922.**
- By (i) the level-$L$ blocks biject with the flats $F^{L-1}_j$; by (iii) each $F^{L-1}_j$ lies in one level-$(L-1)$ block. So families partition levels $L-1,L$, and $L\ge2$ keeps them off level $0$.
- Family own is $(1+r)+r$. Patterns with $g=1$: $\mathbf 1_{S_j}$, $\mathbf 1_{S_j}-\mathbf 1_{N_b}$, $\mathbf 1_{F_j}+\mathbf 1_{N_b}$, $\mathbf 1_{F_j}$. Patterns with $g=0$: $\mathbf 1_{T_b}$, $\mathbf 1_{Z_b}$ (rank $\le2$), $\mathbf 1_{N_b}$, $0$. All verified, including empty $N_b$ or $Z_b$ and $r=0$. Adding $\nu\mathbf 1_{N_p}$ gives $\le2r+1$. $N_p$, $N_b$ are flats in both $q$ types.
- Internal codimension-$2$ block: $\min(\#\{h_j=0\},\#\{h_j=1\})+1\le r_b$ for $r_b\ge2$, and $n=0$ gives $\le r_b$. A level $1..L-2$ block with $Z\cap T=\emptyset$ is necessarily affine, rank $\le1=\mathrm{own}$.

**S0923.**
- $B_{F_b}=\epsilon_b$ on $b$, $u'_b=\pm\epsilon_b$ on $Z$-cells and $N$, $B_{F'_j}=\epsilon_b$ on $F'_j$; the algebra and $v(2)=2$ (S0100) check. The sibling clause holds with $g_j\in R$.
- Repair: read "N-cell" as $N_b\ne\emptyset$ (and both cells nonempty on a final block). It is needed: $m=4$, $L=2$, $q_0=x_0x_1+x_2$, $F^0_1=\{x_0=x_2=0\}$, $F^0_2=\{x_0=1,x_2=x_1\}$, all $c=0$, all signs $+1$; $q^1_1\equiv0$ (so $N=\emptyset$) with children $T^1_1\cap\{x_3=0,1\}$; $q^1_2=x_3$; three level-$2$ blocks with $q=x_1$. This is affine same-mode with $12$ independent pieces.
- There $w=\frac12(B^1_1+B^1_2)-\frac12u'^1_1+\frac12(u'^2_1+u'^2_2)$ is $0/1$, so $w\in L_V$, with $v(x_{F'_1})=-2$ but $x_{F_b}=0$. This block has no value $\nu$, so it is outside the sealed hypothesis: not Wrong.

## 5. Flags outside the batch

- S0923 has 51 cards downstream. Any user applying its valuation or $x_{F_b}$ formulas to a block with $N_b=\emptyset$ is not covered; two-strand chains always have $N_b\ne\emptyset$, but general same-mode chains need not. Not chased.
- Route 16 Reading (1), "no cancellation is possible", carries the same unstated $N_b\ne\emptyset$.
