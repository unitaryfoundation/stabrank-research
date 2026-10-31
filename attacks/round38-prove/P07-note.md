# P07 note: corank-1 classification at $M=7$

Round 38, agent P07, 2026-10-31. Proofs for S3400, S3404, S3405 and the new cards S4380-S4383. Cards cited: S0100, S2462, S3401, S3403, S3788, S3789, S3791, all `refereed` or definitions.

## 0. Conventions {#sec-0}

$R=\mathbb Z[i]_{(\varpi)}$, $\varpi=1+i$, $v=v_\varpi$. $M=7$. The states $\tau_1,\dots,\tau_7$ are linearly independent (S2462), so $\dim V=7$ and the coefficient vector $c$ of $t\in V$ is unique. $e_B(V)$ is the least $e$ with $\varpi^eL_V\subseteq L_B$, $B=\{\tau_l\}$; since $L_B\subseteq L_S(V)$, $a_{\max}(V)\le e_B(V)$.

A *profile* is the sorted vector $a=(|w_1|,\dots,|w_7|)$. Sign changes of columns and of rows do not change rank, $|\det|$ or Smith form, so these depend on $a$ and the row set only. If $w$ has profile $a$, then $\sigma=\mathrm{sgn}(w)$ (any sign on zero coordinates) gives $Q_w\sigma=\{v\in\{\pm1\}^7: v\cdot a=0\}$ up to global sign.

*Realisation.* $q_1,\dots,q_7:\mathbb F_2^m\to\mathbb F_2$ of degree $\le2$, $q_l(0)=0$, such that $N(y,l)=(-1)^{q_l(y)}$ has rank 6 with primitive nullvector $w$. Put $f_l=\mathrm{sgn}(w_l)(-1)^{q_l}$ on the support, so $\sum_la_lf_l=0$ pointwise, $a_l=|w_l|$. Fix a column $l_0$ with $a_{l_0}\ne0$ and put $g_l=f_lf_{l_0}$. Then $g(y)$ is, for each $y$, a row of the *row set* $\mathcal Q(a)=\{v\in\{\pm1\}^{\mathrm{supp}\,a}:v\cdot a=0,\ v_{l_0}=1\}$. Write $\mathcal I\subseteq\mathcal Q(a)$ for the set of rows taken. Bits: $b_l=\frac12(1-g_l)$.

*Density fact (D).* A non-zero $\mathbb F_2$-polynomial of degree $\le2$ on $\mathbb F_2^m$ has density $\ge\frac14$, and density $\frac14$ only if it is the indicator of an affine flat of codimension 2 (minimum weight words of $\mathrm{RM}(2,m)$, a textbook fact).

*Cut principle (C).* For every subset $T$ of the columns, $\bigoplus_{l\in T}b_l$ has degree $\le2$ on $\mathbb F_2^m$, as do constants. So if an affine functional of the bits equals 1 exactly on a subset $\mathcal T\subseteq\mathcal I$, then $\{y:g(y)\in\mathcal T\}$ has an indicator of degree $\le2$, hence density $\ge\frac14$ if $\mathcal T\neq\emptyset$. Sums and disjoint unions of such indicators stay of degree $\le2$.

*Consequence (C4).* If $\mathcal I$ is partitioned into $n$ non-empty parts whose indicators have degree $\le2$, then $n\le4$. In particular if $\mathcal I$ is affinely independent over $\mathbb F_2$ then $|\mathcal I|\le4$.

*Inactive columns.* Profiles $(0,1,1,1,1,1,3)$ and $(0,1,1,1,2,2,3)$ are the $M=6$ profiles of S3789 with an inactive column added. If $w$ has a zero coordinate, the six active columns have rank 5 with primitive nullvector the active part of $w$ (the kernel of the submatrix is the part of $\mathbb Qw$ vanishing on the deleted column), so S3789 applies. Hence neither profile is realisable, against S3400(3).

## 1. Non-realisation of full-support profiles {#sec-1}

Throughout, $a$ has full support, columns are listed by increasing weight, $l_0=7$, $g_7=+$. A *kernel vector* of a row set is $z\in\mathbb Q^7$ orthogonal to all its rows. If $\mathcal I$ has a kernel vector not proportional to $a$, then rank $\le5$. Rank 6 needs at least 6 rows taken, so if $|\mathcal Q(a)|=6$ then $\mathcal I=\mathcal Q(a)$.

**$(1,1,1,1,1,1,4)$.** $\sum_{l\le6}g_l=-4$: six rows, $R_j$: $g_j=+$, the rest $-$. $1_{R_j}=1+b_j$. Six parts: contradicts (C4).

**$(1,1,1,1,3,3,4)$.** $4+3(g_5+g_6)+\sum_{l\le4}g_l=0$. Rows $(b_1,\dots,b_6)$: $P_j=(e_j,1,1)$, $j\le4$ ($g_5=g_6=-$, sum of the first four $2$); $R_1=(1,1,1,1,0,1)$, $R_2=(1,1,1,1,1,0)$. Differences from $P_1$: $110000,101000,100100,011110,011101$, independent (coordinates 5,6 detect the last two, coordinates 2,3,4 the first three). Affinely independent, six rows: contradicts (C4).

**$(1,1,1,2,2,2,5)$.** $5+2(g_4+g_5+g_6)+(g_1+g_2+g_3)=0$. Rows: $A_j=(e_j,1,1,1)$, $j\le3$; $B_j=(1,1,1,\mathbf 1-e_j)$, $j=4,5,6$. Differences from $A_1$: $110000,101000,011100,011010,011001$, independent. Contradicts (C4).

**$(1,1,1,2,3,3,5)$.** $5+3(g_5+g_6)+2g_4+(g_1+g_2+g_3)=0$. Six rows: $011011,101011,110011,000111,111101,111110$. Differences from $000111$: $011100,101100,110100,111010,111001$, independent. Contradicts (C4).

**$(1,1,2,2,3,4,5)$.** $5+4g_6+3g_5+2(g_3+g_4)+(g_1+g_2)=0$. Six rows: $000111,001011,110011,011101,101101,111110$. Differences from $000111$: $001100,110100,011010,101010,111001$, independent (the sum of the 3rd and 4th is $110000$, which with the first two spans $000100,001000,110000$; coordinates 5, 6 do the rest). Contradicts (C4).

**$(1,1,2,2,3,3,4)$.** $4+3(g_5+g_6)+2(g_3+g_4)+(g_1+g_2)=0$. Seven rows: $r_1=000111$, $r_2=001011$, $r_3=110011$, $r_4=011101$, $r_5=101101$, $r_6=011110$, $r_7=101110$. Real relation $r_4+r_7=r_5+r_6$ (signs), so rank 6 needs $r_1,r_2,r_3\in\mathcal I$ and at least three of $r_4,\dots,r_7$. With $\xi=b_5+b_6$ (1 exactly on $r_4,\dots,r_7$): $1_{r_1}=b_4+\xi$, $1_{r_2}=b_3+\xi$, $1_{r_3}=1+\xi+b_3+b_4$, $1_{\{r_6,r_7\}}=1+\xi+b_5$, $1_{\{r_4,r_5\}}=\xi+1_{\{r_6,r_7\}}$. At least three of four rows taken makes both pairs non-empty: five parts, contradicts (C4).

**$(1,1,1,1,2,2,4)$.** $4+2(g_5+g_6)+\sum_{l\le4}g_l=0$. Rows: $E_{ij}$: $g_5=g_6=-$, two $+$ and two $-$ among $g_1,\dots,g_4$ (6 rows); $R_1$: $g_{1..4}=-$, $g_5=+,g_6=-$; $R_2$: the same with $5,6$ swapped. Group $E$ by the matchings $M_1:g_1=g_2$, $M_2:g_1=g_3$, $M_3:g_1=g_4$. $R_1\notin\mathcal I$ gives kernel vector $e_5+e_7$, likewise $R_2$. $M_1\cap\mathcal I=\emptyset$ gives $z=e_1+e_2-e_3-e_4$ ($g_1+g_2=g_3+g_4$ on $M_2,M_3,R$), likewise $M_2,M_3$. Put $u=b_1+b_2$, $v=b_1+b_3$, $D=b_5+b_6$. Then $(u,v)=(0,0)$ on $R_1,R_2$ and on no $E_{ij}$, and $D=1$ exactly on $R_1,R_2$. So $(1+u)(1+v)=D$ as functions on $\mathbb F_2^m$, hence $uv=1+u+v+D$ has degree $\le2$. So $1_{M_1}=(1+u)v$, $1_{M_2}=u(1+v)$, $1_{M_3}=uv$ have degree $\le2$. With $1_{R_1}=1+b_5$, $1_{R_2}=1+b_6$: five parts, contradicts (C4).

**$(1,1,1,1,2,3,3)$.** $3+3g_6+2g_5+\sum_{l\le4}g_l=0$. Rows: $P$: $g_6=+$, the rest $-$ ($g_7=+$). $X_j$: $g_6=-,g_5=+$, $g_j=+$, other three $-$. $Y_j$: $g_6=-,g_5=-$, $g_j=-$, other three $+$. $P\notin\mathcal I$: kernel vector $e_6+e_7$. Let $C_j=\{X_j,Y_j\}$. $C_j\cap\mathcal I=\emptyset$: kernel vector $e_j+e_5+e_6+e_7$ (it vanishes on $P$ and on $X_i,Y_i$, $i\ne j$). And $1_P=1+b_6$, $1_{C_j}=b_j+b_5+b_6$. Five parts, contradicts (C4).

**$(1,1,1,2,2,3,4)$.** $4+3g_6+2(g_4+g_5)+(g_1+g_2+g_3)=0$. Rows: $P=(---;--;+)$, $A=(+++;--;-)$, and $C_{j,s}$: $g_6=-$, $g_j=+$ and the other two of $g_1,g_2,g_3$ are $-$, $s\in\{4,5\}$ with $g_s=+$ and the other of $g_4,g_5$ is $-$. Kernel vectors: $P\notin\mathcal I$: $e_6+e_7$; $A\notin\mathcal I$: $(1,1,1,0,0,1,2)$; no $C_{j,4}$: $e_4+e_7$; no $C_{j,5}$: $e_5+e_7$. Parts $\{P\}$ ($1+b_6$), $\{A\}$ ($b_4+b_5+b_6$), $C^4$ ($1+b_4$), $C^5$ ($1+b_5$) are four non-empty parts, so each has density exactly $\frac14$ and $C^4\cup C^5$ has density $\frac12$. Let $J_j=\{C_{j,4},C_{j,5}\}$; $1_{J_j}=1+b_j+1_A$. All three $J_j$ non-empty gives density $\ge\frac34>\frac12$. If $J_3\cap\mathcal I=\emptyset$ then $\mathcal I\subseteq\{P,A,C_{1,4},C_{1,5},C_{2,4},C_{2,5}\}$, where $C_{1,4}-C_{1,5}=C_{2,4}-C_{2,5}$: rank $\le5$. Contradiction.

**$(1,1,2,2,2,3,3)$.** $3+3g_6+2(g_3+g_4+g_5)+(g_1+g_2)=0$. Rows: $P_1=(+-;---;+)$, $P_2=(-+;---;+)$; $X_j$: $g_1=g_2=-$, $g_6=-$, among $g_3,g_4,g_5$ only $g_j=-$; $Y_j$: $g_1=g_2=+$, $g_6=-$, among $g_3,g_4,g_5$ only $g_j=+$. Indicators: $1_Y=1+b_3+b_4+b_5$, $1_{P}=1+b_6$, $1_X=1+1_P+1_Y$, $1_{P_2}=b_1+1_X$, $1_{P_1}=b_2+1_X$. Kernel vectors: $P_1\notin\mathcal I$: $(1,-1,0,0,0,1,1)$; $P_2\notin\mathcal I$: $(-1,1,0,0,0,1,1)$. If no $X_j$ or no $Y_j$ is taken, at most 5 rows. So four non-empty parts, each of density $\frac14$, and $X\cup Y$ has density $\frac12$. With $C_j=\{X_j,Y_j\}$, $1_{C_j}=b_j+1_P+1_Y$. Three non-empty $C_j$ give density $\ge\frac34$. If $C_5\cap\mathcal I=\emptyset$ then $X_3-X_4+Y_3-Y_4=0$ on rows, so at most rank 5 on $\{P_1,P_2,X_3,X_4,Y_3,Y_4\}$. Contradiction.

**Lemma 1.1.** None of the ten profiles above has a realisation, for any $m$. $\square$

## 2. Realisations of nine profiles {#sec-2}

*On $\mathbb F_2^3$.* A function $\mathbb F_2^3\to\mathbb F_2$ has degree $\le2$ iff it has even weight (the coefficient of $x_1x_2x_3$ is the sum of all values). So any list of 8 rows of $\mathcal Q(a)$, assigned to the 8 points in any order, whose bit columns all have even weight, gives $b_l$ of degree $\le2$. Put $q_{l_0}=0$, $q_l=b_l+b_l(0)$; then $q_l(0)=0$, and $w_l=a_lg_l(0)$ is a nullvector. The rank is that of the listed rows.

*Padding.* If $s<7$ active columns on $\mathbb F_2^m$ have rank $s-1$, add variables $y_1,\dots,y_{7-s}$ and columns $(-1)^{y_i}$. These are orthogonal to each other and to all functions of $x$, so the rank is $6$ and the nullvector is unchanged.

Let $E(i,j)$ denote a row with $+$ exactly at $i,j$ among the named weight-one columns.

| profile | rows | why rank is full |
|---|---|---|
| $(1^6,2)$ | $E(1,2)$ three times, $E(1,3),E(2,3),E(4,5),E(4,6),E(5,6)$ | A kernel vector has $z_i+z_j=c$ on edges; the triangles give $z_1=\dots=z_6=c/2$, then $z_7=c$. |
| $(1^5,2,3)$ | $P$ twice ($g_6=+$, weight-one columns $-$); with $g_6=-$: $E(1,2),E(1,3),E(2,3),E(1,4),E(1,5),E(4,5)$ | Triangles $123,145$ give $z_1=\dots=z_5=t$; $P$ and an edge give $z_6=2t$, $z_7=3t$. |
| $(1^4,2,2,2)$ | $r_{jp}$: $+$ on $[4]$ except $-$ at $j$, $-$ on $\{5,6,7\}$ except $+$ at $p$. Take $r_{15},r_{17},r_{25},r_{26},r_{36},r_{37},r_{47},r_{47}$ | $z_j-z_p$ is constant on edges of a connected bipartite graph on all seven vertices; solving gives $z\propto a$. |
| $(1^3,2^3,3)$ | $A=(+++;---)$ twice; $B_{ij}$: $+$ at $i\le3$ and at $j\in\{4,5,6\}$, $-$ elsewhere on $1..6$. Take $B_{14},B_{15},B_{25},B_{26},B_{36},B_{34}$ | $z_i+z_j=d$ on a connected graph, then $A$ gives $z\propto a$. |
| $(0,1^4,2,2)$, active $a,b,3,4,5,6$ with weights $2,2,1,1,1,1$ | $N=(g_b=+$, $f_j=-)$ twice; with $g_b=-$: $E(3,4)$ twice, $E(3,5),E(4,5),E(3,6),E(4,6)$ | Triangles $345,346$ give $z_3=\dots=z_6=z_b/2$, $N$ gives $z_a=z_b$. Rank 5, then pad. |

Parities. In row 1 the degrees are $4,4,2,2,2,2$; in row 2 $b_6$ has weight 6 and the degrees are $4,2,2,2,2$; in row 3 pass to $g=r/r_7$: the classes $J_j$ have size 2 and the classes $\Pi_5,\Pi_6,\Pi_7$ have sizes $2,2,4$, and every bit column is a sum of these; in row 4 bit columns have weights $4,4,4,6,6,6$; in row 5 $b_b$ has weight 6 and the degrees are $4,4,2,2$.

$(0,1^6)$, on $\mathbb F_2^3$ with non-zero points $1,\dots,7$: columns with supports $\{1,2\},\{3,4\},\{5,6\}$ and $\{1,3\},\{2,5\},\{4,6\}$. The sum of the first three indicators equals the sum of the last three. The bipartite graph with these six sets as vertices and points as edges is a 6-cycle, connected, so the rank is 5. Pad.

$(0,0,1^4,2)$, on $\mathbb F_2^2$ (all functions have degree $\le2$): the constant column, and for each of the four points $p$ the column $+$ at $p$, $-$ elsewhere, normalised at $0$. Rank 4: a kernel vector has $z_p$ independent of $p$. Pad.

$(0,0,0,1^4)$, on $\mathbb F_2^2$: $1,(-1)^{x_1},(-1)^{x_1x_2},(-1)^{x_1+x_1x_2}$, nullvector $(1,1,-1,-1)$, rank 3. Pad. $(0^5,1,1)$: two constant columns on a point. Pad.

**Lemma 2.1.** The nine profiles $(0^5,1,1)$, $(0^3,1^4)$, $(0^2,1^4,2)$, $(0,1^6)$, $(0,1^4,2^2)$, $(1^6,2)$, $(1^5,2,3)$, $(1^4,2^3)$, $(1^3,2^3,3)$ have realisations. $\square$

## 3. S3404 {#sec-3}

**Setting.** That of S2462: $\tau_1,\dots,\tau_7$ independent, $\tau_l(0)=1$, $\ell_1=0$, $q_1=0$ (so $\tau_1\equiv1$), $F_0=K$ of rank $\rho_0=6$, $\rho_{\max}=6$; on $K$, $\tau_l=(-1)^{q_l}$ (S2462(1)). $S=\sum(w_0)_l\tau_l$, so $S|_K=0$, and $S\not\equiv0$ by independence.

**Clause (1).** Pick six rows of $N^{\mathbb R}_{F_0}$ of rank 6. Each listed profile has $\max|(w_0)_l|\ge3$ or is $(1,1,1,1,2,2,2)$, so $k=1$ by S3401(3), and each has a coordinate $l_*$ with $|(w_0)_{l_*}|=1$. S3401(4) gives $2c'\in R^7$, and $2=-i\varpi^2$ gives the equivalence with $\varpi^2c'\in R^7$. Then S3403(1),(2) with $\epsilon_0=1$, $l_*\in I_{\rm odd}$, give the two displayed congruences.

**Clause (2).** (a): $\varpi\alpha S(x_*)\in R$ gives $v(\alpha)\ge-1-v(S(x_*))\ge-6$. (b): $v(\alpha)\ge-v(S(x_a+y)-S(x_a+y'))\ge-6$. Conditions (a), (b) do not involve $t$, so for every $t\in L_V$: $\varpi^6c=\varpi^4(\varpi^2c')+(\varpi^6\alpha)w_0\in R^7$, that is $\varpi^6L_V\subseteq L_B$.

**Clause (3).** The listed profiles have $L^1\in\{8,10,10,10,12,12,12,14,14\}$. By S3403(3), $|\mathrm{Re}\,S(x)|+|\mathrm{Im}\,S(x)|\le14$. If $16\mid S(x)\ne0$ this sum is $\ge16$. If (a) fails, every non-zero value has $v\ge6$, so $S(x)=8(p+qi)$, $|p|+|q|\le1$: $S(x)\in\{0,\pm8,\pm8i\}$. If (b) fails, every non-zero intra-fibre difference has $v\ge7$, that is it lies in $8\varpi\mathbb Z[i]$.

**Clause (4).** No family has this profile. Delete the zero coordinate $l_e$ of $w_0$. The other six columns have degree $\le2$ exponents vanishing at $0$ on $K$; the kernel of the $6$-column matrix is the set of elements of $\mathbb Qw_0$ with $l_e$ coordinate zero, which is all of $\mathbb Qw_0$; so rank 5 with primitive nullvector of profile $(1,1,1,1,1,3)$, contradicting S3789. The clause holds vacuously. $\square$

*Remarks.* The word "realisable" in the sealed text is wrong for six of the nine listed profiles: $(0,1,1,1,1,1,3)$, $(0,1,1,1,2,2,3)$ by S3789, and $(1,1,1,1,2,2,4)$, $(1,1,1,1,2,3,3)$, $(1,1,1,2,2,3,4)$, $(1,1,2,2,2,3,3)$ by Lemma 1.1. For those six every clause is vacuous. The proof of clause (4) in route 08 is not repaired here and is not needed; its "codimension-3 subflat" has no content.

## 4. S3405 {#sec-4}

Setting as in section 3.

**Lemma 4.1.** Let $M_0$ be a $6\times7$ sign matrix of rank 6 with primitive nullvector of profile $(0,1,1,1,1,1,1)$. Then $k\le3$ in S3401(2): $|\det M_{0,-l}|\le96$ for every $l$.

*Proof.* Sign changes do not change $|\det|$, so take $w=(0;\mathbf 1_I-\mathbf 1_J)$, $|I|=|J|=3$. Write rows as $(z_r;v_r)$. Up to row negation, $v_r=\mathbf 1$ or $v_r=x_e:=\mathbf 1-2e_i-2e_j$, $e=(i,j)\in I\times J$. Let $U$ be the $6\times6$ matrix of the $v_r$; $\ker U\ni w'=\mathbf 1_I-\mathbf 1_J$ and $\mathrm{rank}\,U=5$. Let $u$ be a primitive left kernel vector. Then $\mathrm{adj}\,U=\lambda w'u^T$, and for $l$ active, expanding along the first column, $|\det M_{0,-l}|=|\lambda|\,|u\cdot z|$, while $|\lambda||u_r|$ is the absolute value of the minor of $U$ deleting row $r$ and column $l$.

*Minors.* (i) Rows $\mathbf 1$ and $x_e$, $e\in F$, $F$ a 4-edge forest, if independent: minor $\pm16$ by S3791(3) (it has an all-ones row and nullvector $w'$). (ii) Let $T$ be a spanning tree of $K_{3,3}$. The system $\sum_{e\in T}u^T_e(e_i+e_j)=\mathbf 1$ has a unique solution, integral by leaf elimination, since $|I|=|J|$. Then $\sum u^T_e=3$ and $\sum u^T_ex_e=\mathbf 1$. The rows $x_e$, $e\in T$, are independent: a relation has vertex sums $C$ with $3C=2C$, so $C=0$, and a forest carries no non-zero such vector. For $u^T_e\ne0$, $|{\rm minor}(T)||u^T_e|=|{\rm minor}(\{\mathbf 1\}\cup T\setminus e)|=16$ by (i), and $16\mid{\rm minor}(T)$. So ${\rm minor}(T)=\pm16$ and $u^T\in\{0,\pm1\}^T$.

*Cases.* If two rows have equal $v$ they have opposite $z$, $u=e_r-e_{r'}$, $|u\cdot z|=2$, and the other five rows are independent with minor 16 by (i) or (ii): $|\det|=32$.

Otherwise the $v_r$ are distinct, with edge set $G$ and possibly $\mathbf 1$, relation $\sum_eu_ex_e+u_0\mathbf 1=0$. Then $\sum_eu_e(e_i+e_j)=C\mathbf 1$ with $2C=\sum u_e+u_0$, and summing over $I$, $\sum u_e=3C$, so $u_0=-C$. If $C=0$: $u$ is in the cycle space of $G$, which is one-dimensional, so $u$ alternates $\pm1$ on a cycle $Z$, $|Z|\le6$; deleting a row of $Z$ leaves case (i) or (ii), so $|\lambda|=16$ and $|\det|\le96$. If $C\ne0$: $\mathbf 1$ is present, $G$ has five edges and they are independent, so $G=T$ is a spanning tree and $u=\pm(-1;u^T)$, $|u\cdot z|\le6$, $|\lambda|=16$ by (ii): $|\det|\le96$. $\square$

**Clause (1).** Let $Q_0\subseteq Q_{w_0}$ have rank 6, take six independent rows, $B$ the $6\times6$ block deleting $l_*$. By S3401(1),(2), $|\det B|=32k$ with $2k\le5$ for the three profiles with $\max=2$, and $k\le3$ for $(0,1^6)$ by Lemma 4.1. So $k\in\{1,2,3\}$. The entries of $B$ are odd, and $2\times2$ minors are even, so the $2$-adic Smith exponents are $0,s_2,\dots,s_6$ with $s_i\ge1$ and sum $5+v_2(k)$: $(0,1,1,1,1,1)$ for $k$ odd, $(0,1,1,1,1,2)$ for $k=2$. If $Q_0$ has more than six rows, the minors of $B$ are among those of $A_6$, so the exponents of $A_6$ have sum at most $5+v_2(k)$; the first is $0$ and the others are at least $1$ for the same reason, so the same two forms result. On $K$, $Bc'_{-l_*}=t|_{\rm rows}\in R^6$, and $4B^{-1}$ is $2$-integral, so $4c'\in R^7$; $4=-\varpi^4$. The profile, not a sign class, is all that is used: rows and $|\det|$ transform by column signs. This covers both sign classes of $(0,1,1,1,1,2,2)$. $\square$

**Lemma 4.2 (size).** If $0\ne z\in\mathbb Z[i]$ and $v(z)\ge5$ then $|\mathrm{Re}\,z|+|\mathrm{Im}\,z|\ge8$; if $v(z)\ge6$ then $z=8(p+qi)$. Indeed $z=4\varpi z'$ with $z'\in\mathbb Z[i]$ non-zero, and $|\mathrm{Re}|+|\mathrm{Im}|$ of $\varpi z'$ is at least 2.

**Clause (2), hypothesis.** In clauses (2), (3) we read $A_6$ as a block whose rows occur in $N^{\mathbb R}_{F_0}$; a row set not taken on $K$ says nothing about $t$. Then $\mathrm{snf}_2(A_6)=(0,1,1,1,1,1)$ gives $2c'\in R^7$, and S3403(1) gives $\varpi\alpha S(x)\in R$ on $A$.

*$L^1=6$.* $S\not\equiv0$; pick $x_*$ with $S(x_*)\ne0$. S3403(3) and Lemma 4.2 give $v(S(x_*))\le4$, so $v(\alpha)\ge-5$, and $\varpi^6c=\varpi^4(\varpi^2c')+(\varpi^6\alpha)w_0\in R^7$. The sealed text prints "$\varpi^5\alpha\in R\subset\varpi^6R$"; the inclusion is false as printed, and the step meant, and proved here, is $\varpi^5\alpha\in R\Rightarrow\varpi^6\alpha\in R$.

*$L^1=8$.* Let $m=\min\{v(S(x)):S(x)\ne0\}$. If $m\le5$, then $v(\alpha)\ge-6$, as before. If $m\ge6$, Lemma 4.2 and S3403(3) give $S(A)\subseteq\{0,\pm8,\pm8i\}$.

Suppose $S(x)=8u$, $u\in\mu_4$. Then $8=\mathrm{Re}(\bar uS(x))=\sum_l|(w_0)_l|\mathrm{Re}(\bar u\,\mathrm{sgn}((w_0)_l)\tau_l(x))\le L^1=8$, so
$$\mathrm{sgn}((w_0)_l)\tau_l(x)=u\quad\text{for every active }l.\tag{A}$$
So with $F_*=\{S\ne0\}$ and any active $l_1$, $\psi:=\frac18S=\mathrm{sgn}((w_0)_{l_1})\mathbf 1_{F_*}\tau_{l_1}$.

*Profile $(1,1,1,1,1,1,2)$.* All seven columns are active. By (A) and $\tau_1\equiv1$, $u=\pm1$ and $\tau_l(x)=\pm1$ for all $l$, so $\ell_l(x)=0$ for all $l$, $x\in K$, $S(x)=0$. So $m\ge6$ would give $S\equiv0$, excluded. Only the first alternative occurs.

*Profile $(0,1,1,1,1,2,2)$.* **Lemma 4.3.** If $S(A)\subseteq\{0,\pm8,\pm8i\}$ then $F_*$ is an affine flat.

*Proof.* Let $e$ be the inactive column, $a,b$ the weight-2 columns, $c_1,\dots,c_4$ the weight-1 columns. For active $l$ put $h_l=\mathrm{sgn}((w_0)_l(w_0)_a)\tau_l\bar\tau_a$; then
$$\mathrm{sgn}((w_0)_a)\bar\tau_aS=2+2h_b+\sum_jh_{c_j}.$$
By (A), $F_*$ is contained in $E:=\bigcap_{l\text{ active}}\ker(\ell_l-\ell_a)$, a subspace containing $K$, and on $E$ each $h_l=\pm(-1)^{q_l+q_a}$, so its bit has degree $\le2$ on $E$. If $x\in E$ and $\ell_a(x)=\ell_e(x)=0$ then $x\in K$. Column 1 is active or equals $e$, and $\ell_1=0$, so $\ell_a=0$ on $E$ or $\ell_e=0$ on $E$. So $\dim E/K\le1$. As $\emptyset\ne F_*\subseteq E\setminus K$, $K=\ker\varepsilon$ for a linear form $\varepsilon\ne0$ on $E$, and $F_*\subseteq\{\varepsilon=1\}$.

On $E$ let $D$ be the bit of $h_b$ (1 where $h_b=-1$), $T_j$ the indicator of $h_{c_j}=+1$. The right side above is real on $E$ and lies in $\{0,\pm8\}$; by (A) a non-zero value is $8$, with $D=0$, $T=1111$. A zero value has $D=0,T=0000$ or $D=1$, $\mathrm{wt}\,T=2$. Put $u'=T_1+T_2$, $v'=T_1+T_3$. Checking the eight rows, $T_1+T_2+T_3+T_4=0$ and $D=u'+v'+u'v'$ on $E$. So $u'v'$ has degree $\le2$, and so have the indicators of the four level sets $L_{ij}$ of $(u',v')$ in $E$.

All four level sets meet $K$: on $K$ the active columns have rank 5, as in clause (4) of section 3. If $L_{00}\cap K=\emptyset$ then $h_b=-1$ on $K$, a kernel vector supported on $\{a,b\}$. If $L_{01}\cap K=\emptyset$ then $T_1\ne T_2$, $T_3\ne T_4$ on $\{D=1\}\cap K$, and $h_{c_1}+h_{c_2}-h_{c_3}-h_{c_4}=0$ on $K$; likewise for the other two levels, a kernel vector not proportional to $w_0$. Fact (D) on $K$ and on $E$ gives density exactly $\frac14$ in each, and each $L_{ij}$ is a flat of codimension 2 in $E$, with $L_{ij}\cap K$ of half its size. So $\varepsilon$ is non-constant on $L_{00}$.

On $L_{00}$, $D=0$ and $T_1=\dots=T_4$; and $T_1=0$ on $L_{00}\cap K$ as $S|_K=0$. So the polynomial $T_1|_{L_{00}}$ of degree $\le2$ vanishes on the hyperplane $\{\varepsilon=0\}$ of the flat $L_{00}$, so $T_1|_{L_{00}}=\varepsilon g$ with $g$ affine. Hence $F_*=\{x\in L_{00}:\varepsilon(x)=1,\ g(x)=1\}$, an affine flat. $\square$

So $\psi=\pm\tau_a\mathbf 1_{F_*}$ is a stabilizer state lying in $V$. At $x_*\in F_*$, $\varpi\alpha S(x_*)\in R$ gives $\varpi(8\alpha)\in R$. Then
$$\varpi^6t=\varpi^4(\varpi^2t')+\varpi^6\alpha S=\varpi^4\sum_l(\varpi^2c'_l)\tau_l+\varpi^5(\varpi\,8\alpha)\psi\in L_S(V).$$
This holds for all $t\in L_V$, so $a_{\max}(V)\le6$ in both alternatives; the first alternative gives $\varpi^6L_V\subseteq L_B$.

**Clause (3).** $\mathrm{snf}_2(A_6)=(0,1,1,1,1,2)$ gives $4c'\in R^7$. S3403(1),(2) with $\epsilon_0=2$ give the two congruences. (a): $v(\alpha)\ge-3-3=-6$. (b): $v(\alpha)\ge-2-4=-6$. A fibre taking $0$ and a value $\pm4,\pm4i$ has a difference with $v=4$. Then $\varpi^6c=\varpi^2(\varpi^4c')+(\varpi^6\alpha)w_0\in R^7$. $\square$

## 5. S3400: what is false, and the profile classification (S4380) {#sec-5}

**Faults of S3400.** (1) As orbits the count is false: $(0,1,1,1,1,2,2)$ holds two $\mathrm{Sym}_7$-classes, $(2,2,-1,-1,-1,-1,0)$ and $(2,-2,1,1,-1,-1,0)$ (the two signings in the table of S3788's proof), and $(0,1,1,1,2,2,3)$ also holds two. As profiles the count 21 is true (Theorem 5.1). (3) is false: "realisable" fails for six of the listed 15 (Lemma 1.1, S3789), and "unconditionally closed by S2904(2)" rests on a `stated` card.

**Theorem 5.1 (S4380).** The primitive $w\in\mathbb Z^7$ with $(1,\dots,1)\in Q_w$ and $\mathrm{rank}\,Q_w=6$ have exactly the 21 profiles: seven with a zero coordinate, namely the profiles of S3788 with a $0$ prepended, and the fourteen in the survivor list below; $|Q_w|$ is as in route 08 Table 1.

*Zero coordinate.* Let $w$ have support of size $s\le6$ and active part $w'$. Free coordinates are unconstrained, so a kernel vector vanishes off the support, and $\mathrm{rank}\,Q_w=(7-s)+r(w')$ with $r(w')$ the rank of the sign solutions of $w'$. Rank 6 means $r(w')=s-1$, the same condition as rank 5 at $M=6$. So S3788 gives the seven profiles. $|Q_w|$ doubles.

*Full support.* Let $a$ be the sorted absolute vector, $L=\sum a_l$. Four filters, each valid when rank is 6.

- (F1) $a_l\le5$ (S3401(2)), and $\sum a_l^2\le114$: Cauchy-Binet and Hadamard give $(32k)^2\sum a_l^2=\det(M_0M_0^T)\le7^6$.
- (F2) The number $o$ of odd entries is even and non-zero. $o\ne2$: if $a_i,a_j$ are the only odd entries, then modulo 4, $a_iv_i+a_jv_j\equiv-\sum_{\rm even}a_l$, and flipping $v_j$ alone changes the left side by $2$ modulo 4, flipping both changes nothing; so $v_iv_j$ is constant on rows, a kernel vector with two non-zero entries.
- (F3) $a_i+a_j\le L/2$ for $i\ne j$: otherwise $v_i\ne v_j$ on all rows.
- (F4) No kernel vector other than multiples of $a$, and at least 6 rows.

So $a$ has six odd entries and one even, or four odd and three even, in $\{1,\dots,5\}$: $28+28+60=116$ multisets. Written as digit strings:

*Survivors (14):* $1111112$, $1111114$, $1111123$, $1111222$, $1111224$, $1111233$, $1111334$, $1112223$, $1112225$, $1112234$, $1112335$, $1122233$, $1122334$, $1122345$.

*Fail (F3):* $1111125,1111235,1111255,1112355,1111134,1111145,1111345,1111455,1111244,1112245,1122255$.

*Fail (F1):* $1255555,2335555,2355555,2555555,1145555,1345555,1455555,3334555,3345555,3455555,4555555,1444555,3344455,2344555,3444555,2245555,2445555,4445555$.

*Reduction modulo 3 forces a relation.* Entries divisible by 3 drop out; the residual signed sum of signs vanishes mod 3. For four signs it is $0$; for three signs it is $\pm3$; for two signs it is $0$.

| multisets | forced on all rows |
|---|---|
| $1112333$, $1113334$, $1222333$, $1223334$, $1233344$, $1333444$, $1233355$, $1333455$, $2333555$, $2223335$, $2233345$, $2333445$, $3334445$ | a linear relation among four signs with coefficients $\pm1$ |
| $1123333$, $1233333$, $1133334$, $2223333$, $2233334$ | $v_1=v_2$ |
| $1233335$ | $v_2=v_7$ |
| $2333355$, $3333345$, $3333455$, $2333344$ | $v_6=v_7$ |
| $3333444$ | $v_5=v_6$ |
| $1333345$ | $v_1=v_6$ |
| $2333335$, $1333334$ | $v_1=-v_7$ |
| $2333333$, $3333334$ | no rows |

*Reduction modulo 5.*

| multisets | forced on all rows |
|---|---|
| $1112555$, $1125555$, $2234555$ | $v_1=v_2$ |
| $1233555$, $1244555$ | $v_3=v_4$ |
| $1222555$ | $v_2=v_3$ |
| $1334555$, $1224555$ | $v_1=v_4$ |
| $1235555$ | $v_1+2v_2+3v_3=0$ |
| $1114555$, $2223555$ | $v_1+v_2+v_3=v_4$ |
| $2225555$ | no rows |

*Solving $\sum a_lv_l=0$ with $v_7=+$; fewer than 6 rows.* Row counts: $1123355$:5, $1133345$:5, $1133455$:4, $1134555$:3, $1112445$:5, $1133444$:3, $1134445$:3, $1122455$:5, $1144455$:1, $1222335$:5, $1233445$:5, $1223455$:5, $1234455$:5, $2223355$:2, $2334455$:4.

*The other 17, solved with $v_7=+$, columns in digit order.* $U$ is the sum of the signs of the weight-1 columns where three such exist, "$j$" a free position in a block, $s$ a free sign. Each kernel vector is checked on the rows shown.

| multiset | rows | kernel vector or relation |
|---|---|---|
| $1111444$ | $\sum_{l\le4}v_l=-4(v_5+v_6+v_7)$ forces $\pm4$ | $v_1=v_2$ |
| $1123555$ | $v_3=v_4=+$, $v_1=-v_2$, $v_5+v_6=-2$; or $v_3=v_4=-$, $v_1=-v_2$, $v_5=-v_6$ | $v_3=v_4$ |
| $1123335$ | $(+,+;+;---)$; $(s,-s;-;$one $+$ among $4,5,6)$ | $(0,0,1,1,1,1,2)$ |
| $1113345$ | $(---;--;+)$; $(U=-1;s,-s;-)$ | $(0,0,0,1,1,1,1)$ |
| $1113455$ | $(---;-,-,+)$; $(U=-1;-,+,-)$; $(U=+1;+,-,-)$ | $(0,0,0,1,1,1,1)$ |
| $1112344$ | $(---;-,-,+)$; $(U=-1;-,+,-)$; $(U=+1;+,-,-)$ | $(0,0,0,1,1,1,1)$ |
| $1122235$ | $(--;---;+)$; $(s,-s;$one $+$ among $3,4,5;-)$ | $(1,1,0,0,0,1,1)$ |
| $1334445$ | $(-;s,-s;$one $+$ among $4,5,6)$; $(+;+,+;---)$ | $(1,-1,-1,0,0,0,1)$ |
| $1222355$ | $(-;---;-,+)$; $(-;$one $+$ among $2,3,4;+,-)$; $(+;$one $-$ among $2,3,4;-,-)$ | $(1,0,0,0,1,1,1)$ |
| $1344455$ | $(-,+;---;+)$; $(-,-;$one $-$ among $3,4,5;-)$; $(+,+;$one $+$ among $3,4,5;-)$ | $(1,-1,0,0,0,1,1)$ |
| $1113444$ | $(U=1;+;--)$; $(U=-1;-;s,-s)$ | $(1,1,1,-1,0,0,0)$ |
| $1114445$ | $(U=-1;$one $+$ among $4,5,6)$ | $(1,1,1,0,0,0,1)$ |

Five more have exactly six rows, listed here with $v_7=+$ omitted and blocks separated by semicolons. In each, four of the six rows satisfy a linear relation, so the rank is at most 5.

| multiset | rows | relation |
|---|---|---|
| $1123344$ | $(s,-s;-;-,-;+)$; $r_{s}=(-,-;+;s,-s;-)$; $r'_{s}=(+,+;-;s,-s;-)$ | $r_+-r_-=r'_+-r'_-$ |
| $1124455$ | $(s,-s;-;-,-;+)$; $r_{s}=(-,-;+;s,-s;-)$; $r'_{s}=(+,+;-;s,-s;-)$ | $r_+-r_-=r'_+-r'_-$ |
| $2233455$ | $(s,-s;-,-;-;+)$; $r_{s}=(-,-;s,-s;+;-)$; $r'_{s}=(+,+;s,-s;-;-)$ | $r_+-r_-=r'_+-r'_-$ |
| $1123445$ | $(-,-;+;+;-,-)$; $(+,+;-;+;-,-)$; $r_{ss'}=(s,-s;-;-;s',-s')$ | $r_{++}-r_{+-}=r_{-+}-r_{--}$ |
| $1223345$ | $(+;-,-;-,-;+)$; $(+;+,+;-,-;-)$; $r_{ss'}=(-;s,-s;s',-s';-)$ | $r_{++}-r_{+-}=r_{-+}-r_{--}$ |

Every multiset of the 116 is accounted for: $14+11+18+29+12+15+17=116$ (the 17 are the 12 of the first table and the 5 of the second). $\square$

*Rank 6 of the survivors, and $|Q_w|$.* $1111112,1111123,1111222,1112223$ have rank 6 by section 2; their rows are $E_{ij}$ (15), $P,E_{ij}$ (11), $r_{jp}$ (12), $A,B_{ij}$ (10). For the other ten, solve $z\cdot r=0$ on the rows of section 1, with $g_7=+$:

- $1111114$: $z_1=\dots=z_6=t$, $z_7=4t$.
- $1111334$: $P_j$ give $z_{1..4}=t$; $R_1,R_2$ give $z_5=z_6=p$, $z_7=4t$; $P_j$ gives $p=3t$.
- $1112225$: $z_{1..3}=t$, $z_{4..6}=p$; $t-3p+z_7=0=-3t-p+z_7$: $p=2t$, $z_7=5t$.
- $1112335$: $z_{1..3}=t$, $z_5=z_6=p$; the rows give $z_4=2t$, $z_7=5t$, $p=3t$.
- $1122345$: $z_1=z_2=c$, $z_3=z_4=b$; then $b=2c$, $z_7=5c$, $z_6=4c$, $z_5=3c$.
- $1122334$: $z_1=z_2=c$, $z_3=z_4=b$, $z_5=z_6=p$; then $b=2c$, $z_7=4c$, $p=3c$.
- $1111224$: $z_{1..4}=t$, $z_5=z_6=p$; $z_7=2p=4t$.
- $1111233$: $z_{1..4}=t$; $z_6=z_7=s$, $z_5=2t$, $s=3t$.
- $1112234$: $z_{1..3}=t$, $z_4=z_5=p$; $z_6=3t$, $z_7=4t$, $p=2t$.
- $1122233$: $z_{3..5}=t$, $z_6=z_7=s$; $z_1=z_2=t/2$, $s=3t/2$.

In all cases the kernel is $\mathbb Qa$. Row counts are $6,6,6,6,6,7,8,9,8,8$, matching route 08 Table 1.

## 6. Realisable profiles and Smith forms (S4381, S4382) {#sec-6}

**Theorem 6.1 (S4381).** Let $q_1,\dots,q_7:\mathbb F_2^m\to\mathbb F_2$ have degree $\le2$, $q_l(0)=0$, and let $N(y,l)=(-1)^{q_l(y)}$ have rank 6 with primitive nullvector $w$. Then the profile of $w$ is one of the nine of Lemma 2.1, and each of the nine occurs. In particular $\max|w_l|\le3$ and $\sum|w_l|\le12$.

*Proof.* The row at $y=0$ is all ones and every row lies in $Q_w$, so $\mathrm{rank}\,Q_w=6$ and Theorem 5.1 gives the 21 profiles. The two with a zero coordinate and a weight-3 entry are excluded by S3789 (section 3, clause (4), for $(0,1^5,3)$; the same argument for $(0,1,1,1,2,2,3)$). The ten of Lemma 1.1 are excluded there. Nine remain, and Lemma 2.1 realises them. $\square$

The Class II of S3400 therefore reduces to $(1^5,2,3)$, $(1^4,2^3)$, $(1^3,2^3,3)$; its Class III is intact; its Class I is intact as a list.

**Lemma 6.2 (S4382).** Let $M_0$ be a $6\times7$ sign matrix of rank 6 with primitive nullvector $w$ of weight not in $\{2,4\}$, and let $(w)_{l_*}$ be odd. Then the $2$-adic Smith exponents of $M_{0,-l_*}$ are $(0,1,1,1,1,1)$ or $(0,1,1,1,1,2)$.

*Proof.* A row orthogonal to $w$ gives $\sum|w_l|$ even. If $\max|w_l|\ge2$ then $k\le2$ by S3401(2). If $\max|w_l|=1$ the weight is even, not 2 or 4, so it is 6: $k\le3$ by Lemma 4.1. So $v_2(k)\le1$ and $v_2\det M_{0,-l_*}=5+v_2(k)$. Exponents as in clause (1) of section 4. $\square$

## 7. Closure of the realisable Class II (S4383) {#sec-7}

**Theorem 7.1 (S4383).** In the setting of section 3, if $w_0$ has profile $(1^5,2,3)$, $(1^4,2^3)$ or $(1^3,2^3,3)$ then $a_{\max}(V)\le6$.

*Proof.* Let $t\in L_V$ and $c',\alpha$ as in S3404(1), $d=\varpi^2c'\in R^7$. Let $m=\min\{v(S(x)):S(x)\ne0\}$, $\psi=\varpi^{-m}S$, $\kappa=\varpi^{2+m}\alpha$. Then
$$\varpi^2t=\kappa\psi+\sum_ld_l\tau_l.$$
At a point where $\psi$ is a unit, S3403(1) gives $\varpi^{1+m}\alpha\in R$, so $\kappa\in\varpi R$. If $m\le5$ this gives $\varpi^6\alpha\in R$, hence $\varpi^6c\in R^7$. Here $L^1\le12$, so by S3403(3) and the computation of clause (3) in section 3, $m\le6$, and if $m=6$ then $S(A)\subseteq\{0,\pm8,\pm8i\}$. Let $m=6$ and $\kappa=\varpi\kappa_1$. If $\kappa_1\in\varpi R$ then $\varpi^6\alpha\in R$ again.

Let $\kappa_1$ be a unit. Since $\tau_l\equiv1+\varpi\ell_l\pmod{\varpi^2}$ and the left side is in $\varpi^2R$:
$$\varpi\kappa_1\psi(x)+D+\varpi\sum_ld_l\ell_l(x)\equiv0\pmod{\varpi^2},\quad D=\sum_ld_l.$$
At $x=0$: $\psi(0)=0$, $\ell_l(0)=0$, so $D\equiv0$. So $\kappa_1\psi(x)\equiv\lambda(x)\pmod\varpi$ with $\lambda=\sum\bar d_l\ell_l$ an $\mathbb F_2$-linear form. As $\psi$ is a unit somewhere, $\lambda\ne0$, and $H:=\{\lambda=1\}=\{S\ne0\}$ is an affine hyperplane.

For $x\in H$, $S(x)=8u$ with $u\in\mu_4$. Let $h_l=\bar u\,\mathrm{sgn}((w_0)_l)\tau_l(x)\in\mu_4$. Then $\sum a_l(1-\mathrm{Re}\,h_l)=L^1-8$ and $\sum a_l\mathrm{Im}\,h_l=0$. Let $l_3$ be a heaviest column.

- $(1^5,2,3)$: deficit 2. $h_{l_3}\ne1$ costs at least 3.
- $(1^4,2^3)$: deficit 2. A weight-2 column with $h=-1$ costs 4. With $h=\pm i$ it costs 2, so all others have $h=1$ and $\sum a_l\mathrm{Im}\,h_l=\pm2\ne0$.
- $(1^3,2^3,3)$: deficit 4. $h_{l_3}=-1$ costs 6. $h_{l_3}=\pm i$ costs 3, leaving exactly one weight-1 column with $h=\pm i$, and then $\sum a_l\mathrm{Im}\,h_l\in\{\pm2,\pm4\}\ne0$.

So $h_{l_3}=1$ on $H$: $S=8\,\mathrm{sgn}((w_0)_{l_3})\tau_{l_3}\mathbf 1_H$. So $\psi$ is a unit multiple of the stabilizer state $\tau_{l_3}\mathbf 1_H\in V$, and $\varpi^2t\in L_S(V)$.

In every branch $\varpi^6t\in L_S(V)$: when $\varpi^6\alpha\in R$, $\varpi^6t=\varpi^4(\varpi^2t')+\varpi^6\alpha S\in L_B$. $\square$

With Theorem 6.1 this gives $a_{\max}(V)\le6$ for every family in the setting of S3404.
