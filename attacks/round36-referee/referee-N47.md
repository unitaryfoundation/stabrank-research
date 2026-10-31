# Referee N47 (round 36)

Batch: S0310, S0312, S0333, S0721, S0722, S3895, S3896, S3897, S3898.

## 1. Table

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S0310 | Minor | yes | Every clause proved, but Note 6d proves only $\le$ in $\min=2^{-\gamma k+O(\log k)}$. The other direction is one line: $\binom sk\le2^{sH(k/s)}$ and $g\le\gamma$. |
| S0312 | Correct | yes | Both tile identities recomputed weight by weight; edge counts 16, 36; ranks 3 by slices to $W_6$, $D^7_3$; the three products are right. |
| S0333 | Correct | yes | Note 2 Prop 6 with Note 4 Cor 2. Span $V_m$, lower bound $S(6)\ge8$ and identity (5) rederived by hand. |
| S0721 | Correct | yes | $V$, $\Sigma(V)$, $L_V/L_S(V)$, $e^{\min}$ recomputed by hand on atoms; uniqueness of the two-term decomposition reproved by hand, independently of S0371. |
| S0722 | Correct | yes | Same lattice computation by hand: exponents $[0,0,2]$, three rays. Uniqueness rests on S0371, in `uses`; not reproved here. |
| S3895 | Correct | yes | Lemma 1.1(1) checks: S2621(1), S2620 degree, S2741(2) for $\lvert T\rvert\le3$ (rechecked by hand). |
| S3896 | Correct | yes | Inclusion by S2621(1); three bounds by value $g(\mathbf 1_S)=1$, S4130(1) and Reed-Muller distance; $\ge1$ link now valid since $k-D\ge1$. |
| S3897 | Correct | yes | W2-F section 6: Moebius gives exact degree, OR construction gives $r-k$, split on $k$ gives $2^b-1$; consequence by S2621, S2620. |
| S3898 | Correct | yes | Swaps span $\mathrm{Even}(C_0)$; class stays in $C_0$ because $e_i\in\mathrm{dir}(A_T)$; bounds are S2821(1). |

## 2. Clauses that stand

All cards in this batch are Correct or Minor, so nothing to list.

## 3. `uses` corrections

- S0310: add S0300 (the proof uses $S(m)$ and the per-layer bound of Note 2 Prop 4). That bound $\chi(\psi)\le S(m)^{n/m}$ has no card.
- S0333: none. Note 4 Thm 1 and Cor 2 are uncarded; they are read through the Evidence pointer.
- S0312, S3895, S3896, S3897, S3898: none.
- S0721, S0722: S0349 is listed but never invoked (route 06 cites it only at $(4,2)$ and for $W_n$).

## 4. Notes

**S0310.**
- Lower bound: S0311, restrict $k-1$ coordinates to 1. Upper bound and exactness: limit of S0309.
- $\chi(D^s_k)\le8^{s/6}=2^{s/2}$ for $6\mid s$: partition into blocks of 6; a symmetric vector lies in $\mathrm{Sym}_6^{\otimes s/6}$. Then the infimum of S0309.
- Asymptotics: $g'$, $\sigma_0=2+\sqrt2$, $g(\sigma_0)=\gamma$ all recomputed; $\gamma=1.7716-0.5$.
- Repair: for every $s$, $\log_2(2^{s/2}/\binom sk)\ge s/2-sH(k/s)=-kg(s/k)\ge-\gamma k$. So $\min\ge2^{-\gamma k}$, and with the note's direction the two-sided $O(\log k)$ holds.
- Submultiplicativity: join on disjoint vertex sets, infimum formula.

**S0312.**
- $k=2$: on $A$, $\frac12(1-(-1)^{\binom w2})$ is $0,1,0,1$ at $w=0,2,4,6$; adding $|e_1+e_7\rangle-|\mathbf 1_S\rangle$ gives $K_6$ plus the pendant edge. Slice $x_7=1$ is $\delta_{6,1}$, rank 3.
- $k=3$: $\frac12(1-(-1)^{\binom w2})$ is $0,1,0,1$ at $w=1,3,5,7$. Slice $x_8=0$ is $\delta_{7,3}$, rank $\ge\lceil5/2\rceil=3$ (clause 1 of S0310).
- $(3/16)^2=9/256$, $\frac3{16}\cdot\frac1{12}=\frac1{64}$, $(3/16)^3=27/4096$, $c^*=c^*_2/2$.

**S0333.**
- "Span $\mathrm{Sym}_6$" is read as in S0300, $U\subseteq\mathrm{span}$. $u_A\notin\mathrm{Sym}_6$, so the span of the eight states is larger than $\mathrm{Sym}_6$.
- For $m=5$: $|0\rangle$, $|1^5\rangle$, two states on each parity class give six independent vectors. At $m=6$: odd class $g(1)=g(5)$ checked from the quadratic relation (a quadratic phase symmetric under $S_5$ has $B(e_{23},e_{45})=2B'=0$).
- Identity: $\sigma=(1,1,-1,-1)$, sums $2,0,0,-2$ at $(n_1,n_2)=(0,1),(0,3),(1,2),(2,3)$.

**S0721.**
- $E$ the even hyperplane, $s_1=\mathbf 1_E$, $s_2=(-1)^{e_2}\mathbf 1_E$, $t=\frac12(s_1-s_2)$. Vectors of $V$ are $(a,b)$: value $a$ on weights $0,4$, $b$ on weight 2.
- $\Sigma(V)$: the sets of sizes 6 and 10 are not flats, and $(1,\pm i)$ fails the quadratic relation at $e_{12},e_{13}$. So two rays.
- $L_V=R^2$, $L_S$ has matrix $\binom{1\ 1}{1\ {-1}}$, Smith $(1,2)$, so $R/\varpi^2$. $t=(0,1)$ has coordinates $\pm\frac12$, depth 2 in the only basis.
- Uniqueness by hand. Same flat: the zero set of $g$ forces $\lambda$ trivial, the ratio is $\zeta(-1)^{e_2}$, $A=E$ (on $\mathbb F_2^5$ the degree is 3), and constant $\tau_1$ on the weight-2 points gives $s_1,s_2$. Different flats: $A_j\setminus A_{j'}\subseteq\Lambda_2$ and a 3-flat holds at most 6 edges (types $K_4$, $K_{2,3}$) force $\dim\le3$, then a case check on $|A_1\cap A_2|\in\{1,2,4\}$ fails.
- The depth lower bound S0346(1) was also rechecked: at $D=1$ the deep flats sum to 0 mod 2, the integer sum is even, and each deep term leaves one flat at level 1.

**S0722.**
- $s_1=\mathbf 1_E$, $s_2=(-1)^{e_2}\mathbf 1_E$, $s_3=|1^6\rangle$, $t=\frac12s_1-\frac12s_2-s_3$. Coordinates on weights $\{0,4\},\{2\},\{6\}$: $(1,1,1)$, $(1,-1,-1)$, $(0,0,1)$.
- $\Sigma(V)$: by Note 4 Thm 1 the only symmetric stabilizer rays with $f(0)=f(\text{weight }4)$ on $E$ are these three.
- Determinant $-2$, a 2-minor is a unit, so Smith $(1,1,2)$. Coefficients $(\frac12,-\frac12,-1)$ give depth 2 in the only basis.
- Uniqueness of the three-term decomposition is S0371 (Note 5, `prop:exact`(d), an exact lift enumeration). I did not repeat it; one sub-branch ($A_1=A_2=E$, $A_3$ inside a hyperplane $x_i=x_j$) was checked by hand and gives no other solution.
- The value $e^{\min}=2$ does not need uniqueness: S0346(1) with $\rho_2(\delta_{6,2})=4$ (S0342) gives $\ge2$, the witness gives $\le2$. Only the words "the unique span" rest on S0371.

**S3895.** $\mathbf 1_S$ is the only weight-$k$ point of $Q_S$. Degree of $P_T^{\ne0}$: the value of $g$ depends on $\rho_T-1$ relative phases, two bits each, of degree 1 and 2. For $|T|\le3$: a $\mathbb Z_4$-quadratic form is determined by weights $\le2$; with $|\mathcal Z|=2$ the forms $\tilde q$ of S2741 are constant on $Q_S^{\le2}$, so on $Q_S$. Then $g\equiv0$ on $Q_S$ against $g(\mathbf 1_S)=1$.

**S3896.**
- Inclusion: a non-layer point of $Q_S$ with $g\ne0$ cannot lie in $C_T^H\setminus U_{\le T_*}$.
- $|T|\in\{2,3\}$: only degree $\le2$ of the cut-out polynomials matters. I rederived that independently: the zero locus is a point or line in the four bits of the two relative phases; bits have degree $\le2$; two affine forms merge in one OR, so $r\le3$ also holds.
- Third bullet: $k-D_T^{\mathrm{rel}}\ge1$ gives $\ge1$. The deleted middle term of S3040 is not in the sealed text.
- $T_*\ge k$ is not used by the argument beyond S4130's hypothesis.

**S3897.** Tested by hand at $(k,r)=(3,3),(3,6),(3,31),(4,10),(5,9),(5,12),(6,13)$. All three lower bounds and $w_{\max}$ agree. W2-F section 6 replaces the route's faulty step; I confirm the route's "$r-2^b+k>r-k$" is wrong and is not needed.

**S3898.** $Q_0\cap\Lambda_k\subseteq A_T$ since $0\in A_T$. The tree of swaps gives $s_0-1$ independent directions. All $i\in C_0$ are variable on the hull since $s_0\ge k+1$. $d^{\mathrm{pair}}\ge s_0-1$ from the one class. Here in fact $r_1=0$, so the last bound reads $k(d^{(k)}+1)$; the sealed form stays true.

## 5. Flags outside the batch

- S0309: Description says "lower bound by averaging over a random $s$-subset"; the proof is the infimum-versus-liminf chain. Text only.
- Note 2 Prop 4 ($\chi(\psi)\le S(m)^{n/m}$, per-layer bound) has no card, though S0310 uses it.
- Note 4 Thm 1 and Cor 2 (symmetric stabilizer states) have no card, though S0333 uses them.
- S0371: its public proof text is a description of a computation; the scripts are in the private folder. S0721, S0722 and S0725 cite it.
