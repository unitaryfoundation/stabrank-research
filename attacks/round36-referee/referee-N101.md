# Referee N101

Round 36, batch N101: S1940, S1941, S1944. Proof pointer for all three: `attacks/round30-structure/17-exact-2-covers.md`. Definitions checked against [[S0820]] and [[S0100]] ($\varpi=1+i$, $\chi_R$ over unit-entry stabilizer states, $\rho_2$ over $\mathbb F_2$).

## 1. Table

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S1940 | Correct | yes | Lemma A1 proves (i)-(iv); pullback and restriction to a complementary hyperplane preserve flats, disjointness and unit-entry states; exactness, $K$, $G$ follow from $A_l=p^{-1}(pA_l)$. |
| S1941 | Minor | yes | B1, B2, B3 prove (i), (ii), (iii); the route gives only $\beta(K_m)\ge$; equality needs the balanced bipartition, one line. |
| S1944 | Correct | yes | D2 and D4 prove exactness, completeness, the column formula via $t=y^{1/(k-1)}s$, and both $\rho_2$ bounds; the $\chi_R$ bound is the same column sum. |

## 2. Clauses that stand

All clauses of all three cards stand. No card here is Gap, Overclaimed or Wrong.

## 3. `uses` corrections

- S1940: none. [[S0820]] supplies $\chi_R,\rho_2$.
- S1941: none. [[S1721]] is invoked for (iii), [[S1940]] for the cells.
- S1944: [[S1940]] is listed but no lemma of it is invoked; D2 and D4 argue directly from the hyperoval. It supplies only the words "exact 2-cover" and "cover graph". Harmless; may be removed. Nothing is missing.

## 4. Notes

**S1940.** (i) A point of $A_l$ has multiplicity $2$, so it lies on exactly one other piece; two distinct edges with a common cell point would put it on at least three pieces. Repeated flats are legal and give a degree-1 pair, covered by (iii). (ii) Cells are nonempty, disjoint, one per neighbour. (iii) Binary uniqueness in $2^a=2^{c_1}+2^{c_2}$; $C_1$ has codimension 1 in $A_l$ and $C_2$ is its complement. (iv) Each $A_l$ has a cell, so $w\in\mathrm{dir}A_l$ and $A_l=p^{-1}(pA_l)$; the route leaves exactness of the quotient, $K$ and $G$ implicit, and they follow since $p$ is onto and preserves intersections of saturated sets. $\chi_R$: a state $\tau\mathbf 1_A$ composed with $p$ is a unit-entry state, and restriction to $H$ with $H\oplus\langle w\rangle=\mathbb F_2^n$ is a state or $0$ (CNOT to a coordinate hyperplane). $\pi$: both operations keep disjointness.

Description only, not sealed: "$\pi(U)\le|U|\le K$" must be read per component as in route D3(b). (iv) needs $w$ in every cell, and components may have different $W$. Summing gives $\pi(U)\le\sum_cK_c=K$, which is true.

**S1941.** (i) At $x\in C_{ll'}$ only $w_l,w_{l'}$ can be nonzero. $\chi_R$ is subadditive and $w_l\in\mathbb Z^{2^n}\subset R^{2^n}$. (ii) On $C_e$ the identity reads $a_l+a_{l'}+b_e=1$, since no other piece or cell meets $x$; on $\{b_e=0\}$ the parity of $a$ is a proper 2-colouring. Repair of the equality: the route shows $\beta(K_m)\ge\binom m2-m^2/4$; the sealed text says $=\binom m2-\lfloor m^2/4\rfloor$. Mantel gives $\ge$ with the floor, and the balanced complete bipartite subgraph, with $\lfloor m^2/4\rfloor$ edges, gives $\le$.

(iii) [[S1721]] applies with $f=\sum_l\mathbf 1_{A_l}=2\cdot\mathbf 1_U$: $r_l=1$, multiplicity $\le2\le3$, $\varpi\mid2$, $I=[K]$; its $\beta=|E|-\mathrm{maxcut}$ agrees with the card's $\beta$. Only its first display is needed, which is the identity $\mathbf 1_U=\sum_{X}\mathbf 1_{A_l}-\sum_{\text{inside }X}\mathbf 1_C+\sum_{\text{outside }X}\mathbf 1_C$, rechecked at the three types of cell. Then $\mathrm{maxcut}\ge|E|/2$ and $|E|\le K\Delta/2$.

**S1944.** Exactness: for $a=(u_0,u_1,1)$ the line $a^\perp$ misses $(0,0,1)$, meets $(1,t,t^k)$ iff $u_0+tu_1+t^k=0$, meets $(0,1,0)$ iff $u_1=0$; so the cover multiplicity is $|a^\perp\cap H|\in\{0,2\}$. Completeness: $L_s\cap L_t$ is the one point with $u_1=(s^k+t^k)/(s+t)$; $L_t\cap L_\infty=\{(t^k,0)\}$. Column $u_1=0$: $t\mapsto t^k$ is a permutation (else $H$ has three points collinear with $(0,1,0)$), so every point has multiplicity 2. Column $y\ne0$: with $c^{k-1}=y$, which exists by the gcd hypothesis, $t=cs$ gives $t^k+ty=c^k(s^k+s)$, so the column is $c^kV_k$. Lower bound: restrict to the flat $u_1=1$, where $c=1$. Upper bounds: $\mathbf 1_{cV\times\{y\}}$ is a linear change of $\mathbf 1_V$ tensored with a basis vector, for $\rho_2$ and for $\chi_R$.

Boundary and sanity checks by hand. $q=2$, where $k=1$ is formally allowed: $U=\mathbb F_2^2\setminus\{(1,1)\}$, $V=\{0\}$, $\rho_2$ values $1\le2\le2$; the exponent $k/(k-1)$ is void since $y=1$. $q=4$, $k=2$, $y=a$: values of $t\mapsto t^2+ty$ are $\{0,a^2\}$, each twice, which is $a^2V_2$. $q=8$, $k=6$: $V_6=\{0,a^3,a^5,a^6\}$ with $a^3=a+1$, each value twice, not a flat since $a^3+a^5=a^2\notin V_6$, and a union of two disjoint lines, so $\rho_2=2$ as the Description says. $|U|=q+(q-1)q/2=\binom{q+1}2$ agrees with D2.

The computed values for $e=5,7$ in the Description are not sealed and I did not rerun them; scripts `scripts/r30_17_vset.py` and `scripts/r30_17_hyper.py` exist.

## 5. Flags outside the batch

- Route 17 header still says "in progress" and sections F, G read "(to fill)", though cards cite the file as a finished proof.
- Route 17, after D4: "(E2)" for $V_6$ not being a flat should be E1.
- Route 17, B2: $\beta(K_{q+1})\ge(q^2-1)/4$ is weaker than the exact $q^2/4$ for even $q$; harmless.
- S1940 Description: "$\pi(U)\le|U|\le K$" needs "per component" (see Notes).
