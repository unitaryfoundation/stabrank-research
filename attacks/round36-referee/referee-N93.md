# Round 36 referee N93 (S3860, S3866, S3868)

Written before opening any card's History or any other referee file.

## 1. Table

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S3860 | Correct | yes | Persistence from $D_k(d+1)=D_k(d)+D_{k-1}(d)\le2D_k(d)$; all 30 table entries recomputed independently from binomials, each with both inequalities, including the ties at $D=1$ and $(k,D)=(3,12)$. |
| S3866 | Correct | yes | $E_j$ misses $A_l$ for $l\in T_{j+1}\setminus T_j$, $F_j\cap A_l\ne\emptyset$, so S4156(2) gives codimension $\ge2$ at each step; sum over $j$. |
| S3868 | Correct | yes | Each clause follows from flat geometry, $x_0\notin A_{l'}$, and S2621(1) at $x_0$; codimension bounds checked directly. Existence of the forms is not sealed but also holds. |

## 2. Clauses that stand

Not applicable: all three cards are Correct.

## 3. `uses` corrections

- S3860: none. S0041 supplies $D_k(d)$, and nothing else is invoked.
- S3866: none. S3760 gives the setting, S4156(2) the codimension law. The Description still links the deprecated [[S2842]](2); read it as S4156(2). The hypotheses meet both forms, since $E_j\subseteq\Lambda_k$.
- S3868: S4156 is not needed for any sealed clause. It enters only in two unsealed remarks of the Description, the "at least two forms exist" count and the restoration on the sub-hull. Keeping it is harmless, since those remarks do cite it. The same stale link to [[S2842]](2) appears.

## 4. Notes

**S3860.**
- Persistence: Pascal gives $D_k(d+1)=D_k(d)+D_{k-1}(d)$, valid also at $k=0$ with $D_{-1}=0$. So $2^{d-D}>D_k(d)$ implies $2^{d+1-D}>D_k(d+1)$.
- An entry $d$ is right iff $2^{d-D}>D_k(d)$ and $2^{d-1-D}\le D_k(d-1)$, by the contrapositive of persistence.
- I recomputed every value used in W2-E-note section 1 from binomials, with Pascal cross-checks such as $\binom{36}{7}=1623160+6724520=8347680$. All agree. Examples: $D_3(23)=2048$, $D_5(11)=1024$, $D_7(15)=16384$, $D_7(22)=280600$, $D_7(31)=3572224$, $D_7(35)=8731848$, $D_7(36)=10739176$.
- Table check, $k=3$: $(D,d)$ pairs $(0,4),(1,8),(2,10),(3,11),(4,13),(5,14),(6,16),(8,18),(9,20),(12,24)$ all pass both inequalities. Ties occur at $(1,7)$ and $(12,23)$.
- Table check, $k=5$ and $k=7$: all ten columns pass. Tightest lower sides: $16384\le16664$ at $k=5$, $d=19$, and $524288\le536155$ at $k=7$, $d=24$.
- The card's 30 entries match the route's 27 plus the column $D=1$. The Description's side claim $D_7(14)=3473+3003+3432=9908>8192$ also holds.
- Nonemptiness of the set defining the minimum is not stated, but it is immediate: exponential beats polynomial.

**S3866.**
- $T_j\subsetneq T_{j+1}$ gives $l\in T_{j+1}\setminus T_j\subseteq H\setminus T_j$. Since $\Omega_{T_j}^\circ\subseteq C_{T_j}^H$, $E_j\cap A_l=\emptyset$.
- $F_{j+1}\ne\emptyset$ because the chain is nested and $F_{s+1}\ne\emptyset$; also $A_{T_{j+1}}\subseteq A_l$. So $F_j\cap A_l$ is a nonempty proper flat of $F_j$.
- Apply S4156(2) with $A_T=A_{T_j}$ and $\mathcal I=\{l\}$; $B_l$ is proper since $E_j\subseteq A_{T_j}$ misses it.
- Direct check of the law: if the codimension were $1$, then $E_j$ would lie in the complementary hyperplane, a flat, so $\mathrm{aff}(E_j)\ne F_j$. Contradiction.
- $F_{s+1}$ needs no hull structure, as the Description says. No step uses $E_{s+1}$.

**S3868.**
- $x_0\in F_J$: $\gamma_j(x_0)=0$. $\dim F_J\ge d-r$: nonempty, cut by $r$ affine forms.
- $F_J\cap A_{l_j'}=\emptyset$: $\gamma_j=1$ on $F\cap A_{l_j'}$ and $\gamma_j=0$ on $F_J$.
- $P_T^{\ne0}(x_0)=1$: S2621(1) at $x_0\in(C_T^H\setminus U_{\le T_*})\cap\Lambda_k$.
- Codimension $\ge1$: $x_0\in F_J$ and $x_0\notin A_{l'}$, because $x_0\in C_T^H$ and $l'\in H\setminus T$.
- Codimension $\ge c_{l'}-r$: $\dim(F_J\cap A_{l'})\le d-c_{l'}$ and $\dim F_J\ge d-r$.
- Codimension $\le c_{l'}$: $\dim(U\cap W)\ge\dim U+\dim W-\dim V$ on directions, as the two flats meet.
- Existence (unsealed): the functionals on $\mathrm{dir}(F)/W$ with value $1$ at $\bar v\ne0$ form a coset of dimension $c_{l'}-1$; correct. Route forms $\alpha_{l'}$ equal $\gamma_j+1$.
- Small test on $\mathbb F_2^3$: $x_0=0$, $\gamma=x_1$ for $\{x_1=x_2=1\}$, and $B'=\{x_2=x_3=1\}$ or $\{x_1=0,x_2=1\}$ give codimension $2$ and $1$ in $F_J$, both in $[\max(1,1),2]$.

## 5. Flags outside the batch

- Descriptions of S3866 and S3868 link deprecated S2842(2); the live reference is S4156(2). Cosmetic only.
