# Line 63 (round 52): the window charge $\rho(\mu)$

Status: DONE. S34345 ($\rho(\mu)-2\mu\to\infty$) not proved, not refuted. Proved: $\rho$ is phase-free (S34580); unit-avoiding flats classified (S34581); face–slice/straddler inequalities in both directions (S34582); $5\le\rho(6)\le6$, $\rho(7)\le8$, $\rho(8)\le10$, so the known values sit on $2\mu-6$, the threshold slope (S34583); shape of $5$-families at $\mu=6$ and the pinned two-$(4,1,1)$ case excluded (S34584). Open: $\rho(6)=6$ (S34585), $\rho(\mu)\le2\mu-6$ for all $\mu$? (S34586). Ids S34580–S34586 used, S34587–S34609 unused; cards in `cards-63/`.

## 0 Inputs read

- Brief `00-brief.md`, `README.md`.
- Line 55 in full; cards `cards-55/` S34343, S34345 (full); referee 61 (in progress: S34340 and S34342 Correct, no corrected statements yet, S34343 not yet refereed).
- Cards S33564 (Lemma J), S33890 (junk parity), S33894 (HW$_2$), `ledger/TEMPLATE.md`.
- Not re-read: lines 31, 42 and referees 36, 50 beyond the cards above (their content enters only through S33564 and S33890).

Notation as in line 55: $O_\mu,E_\mu$ odd and even vectors of $\mathbb F_2^\mu$, $P_\mu$ the units, $J_\mu=O_\mu\setminus P_\mu$, $\phi_G=(-1)^{e_G}\mathbf 1_{O_\mu}$. A *cleaner* is a stabilizer state on $\mathbb F_2^\mu$ whose support is a flat in $O_\mu$ avoiding $P_\mu$ (WLOG, line 55 Section 1.3). $\rho(\mu,G)$ is the least number of cleaners spanning $\phi_G\mathbf 1_{J_\mu}$. For a coordinate $a$: the face $\Phi_a=\{y\in O_\mu:y_a=0\}$ and the top slice $T_a=\{y\in O_\mu:y_a=1\}$. For a flat $B=p+V$: $\mathrm{supp}\,V=\bigcup_{v\in V}\mathrm{supp}\,v$.

All arguments are $\mathbb F_2$-combinatorial or exact-value arguments. No 2-adic depth, no NORM-BASED step, no computation.

## 1 Claims

### 1.1 The phase graph is irrelevant: $\rho(\mu,G)=\rho(\mu,\emptyset)$ (PROVED, S34580)

**Lemma 1.1.** For every graph $G$ on $[\mu]$, $\rho(\mu,G)=\rho(\mu,\emptyset)$. Hence $\rho(\mu)=\bar\rho(\mu)$, and the target may be taken to be $\mathbf 1_{J_\mu}$.

Proof. $CZ_G=\prod_{jk\in G}CZ_{jk}$ is a diagonal Clifford unitary, $CZ_G|y\rangle=(-1)^{e_G(y)}|y\rangle$. It maps stabilizer states to stabilizer states, and as a diagonal map it does not change supports, so it maps cleaners to cleaners bijectively. It maps $\mathbf 1_{J_\mu}$ to $\phi_G\mathbf 1_{J_\mu}$. So a combination of $r$ cleaners for one target gives one for the other. $\square$

The same argument shows: multiplying every cleaner by any fixed diagonal Clifford phase $i^{\ell}(-1)^{q}$ ($\ell$ affine, $\deg q\le2$) keeps a valid family for the multiplied target. In particular the "for every $G$" in S34343(c) and S34345 is automatic, and S34343(d) holds for $\rho$ itself: $\rho(\nu_1+\nu_2)\le\rho(\nu_1)+\rho(\nu_2)+\nu_1+\nu_2-2$.

### 1.2 Unit-avoiding flats (PROVED, S34581)

**Lemma 1.2.** (a) The flats $B\subseteq O_\mu$ with $B\cap P_\mu=\emptyset$ are exactly the sets
$$B_U=\{y\in O_\mu:\ \langle S,y\rangle=0\ \ \forall S\in U\},$$
with $U\subseteq\mathbb F_2^\mu$ a linear subspace, $\mathbf 1\notin U$, $\bigcup_{S\in U}S=[\mu]$ (full support); $\operatorname{codim}_{O_\mu}B_U=\dim U$ and $U$ is determined by $B$. Equivalently, $B=\{y\in O_\mu:\sum_jy_jw_j=0\}$ for a labelling $w:[\mu]\to\mathbb F_2^c\setminus\{0\}$.
(b) $\dim U\ge2$; the unit-avoiding flats of codimension $2$ in $O_\mu$ are exactly the 3-partition flats $B_{XYZ}=\{\pi_X=\pi_Y=\pi_Z=1\}$, $X\sqcup Y\sqcup Z=[\mu]$, all parts nonempty.
(c) On $O_\mu$, $\mathbf 1_{B_U}=2^{-\dim U}\sum_{S\in U}\chi_S$ with $\chi_S(y)=(-1)^{\langle S,y\rangle}$; for instance $\mathbf 1_{B_{XYZ}}=\frac14(1-\chi_X-\chi_Y-\chi_Z)$.

Proof. (a) A flat $B=p+V\subseteq O_\mu$ has $V\subseteq E_\mu$. Every $S$ with $\langle S,\cdot\rangle$ constant on $B$ has constant $0$ or $1$; let $U$ be those with constant $0$. Since $\langle\mathbf 1,y\rangle=1$ on $O_\mu$, the annihilator of $V$ is $U\sqcup(U+\mathbf 1)$, so $\mathbf 1\notin U$ and $B=\{y\in O_\mu:y\perp U\}$, with $\dim U=\operatorname{codim}_{O_\mu}B$. The unit $e_j$ lies in $B_U$ iff $S_j=0$ for all $S\in U$; so $B$ avoids all units iff $U$ has full support. Labelling form: pick a basis $S^1,\dots,S^c$ of $U$ and put $w_j=(S^1_j,\dots,S^c_j)$; full support means $w_j\ne0$.
(b) $\dim U=1$, $U=\{0,S\}$, has full support only for $S=\mathbf 1$, excluded. For $\dim U=2$ with labels in $\mathbb F_2^2\setminus0=\{\alpha,\beta,\alpha+\beta\}$, put $X,Y,Z$ the label classes; $\sum_jy_jw_j=\pi_X\alpha+\pi_Y\beta+\pi_Z(\alpha+\beta)=0$ iff $\pi_X=\pi_Y=\pi_Z$, and on odd $y$ the three parities sum to $1$, so all are $1$. All three classes are nonempty since $\dim U=2$ needs the labels to span, and two labels alone ($\alpha,\beta$ say) would force $\pi_X=\pi_Y=0$, i.e. $|y|$ even.
(c) Character sum over the annihilator, using $\chi_{S+\mathbf 1}=-\chi_S$ on $O_\mu$; for $U=\{0,X\cup Z,Y\cup Z,X\cup Y\}$ (labels $w=\alpha$ on $X$, $\beta$ on $Y$, $\alpha+\beta$ on $Z$, dual basis) and $\chi_{X\cup Z}=-\chi_Y$ etc. $\square$

### 1.3 Straddlers control both directions of the recursion (PROVED, S34582)

For a family $\mathcal C$ of cleaners and $a\in[\mu]$ let $t(a)$, $f(a)$, $s(a)$ count the cleaners whose support lies in $T_a$, lies in $\Phi_a$, meets both (*straddlers at $a$*: $a\in\mathrm{supp}\,V$). So $t+f+s=|\mathcal C|$ and $\sum_as(a)=\sum_{\tau\in\mathcal C}|\mathrm{supp}\,V_\tau|$.

**Lemma 1.3.** (a) (lower) If $\mathcal C$ spans $\mathbf 1_{J_\mu}$ then for every $a$: $f(a)+s(a)\ge\rho(\mu-1)$ and $t(a)+s(a)\ge\mu-2$; hence $|\mathcal C|\ge\rho(\mu-1)+\mu-2-s(a)$.
(b) (upper) If $\mathcal C$ spans $\mathbf 1_{J_\mu}$ then $\rho(\mu+1)\le|\mathcal C|+s(a)+1$ for every $a$.
(c) Consequently every optimal family for $\mu$ has $s(a)\ge\mu-2+\rho(\mu-1)-\rho(\mu)$ at every coordinate, and $\rho(\mu+1)\le\rho(\mu)+1+\min_{\mathcal C\text{ optimal},\,a}s_{\mathcal C}(a)$.

Proof. (a) Restricting to $\Phi_a\cong O_{\mu-1}$ gives a family for $\mathbf 1_{J_{\mu-1}}$ made of the restrictions of the $f+s$ cleaners meeting $\Phi_a$ (S34343(a)). On $T_a$ the identity $\mathbf 1_{P_\mu}=\mathbf 1_{O_\mu}-\sum c_\tau\tau$ reads $\delta_{e_a}=\mathbf 1_{T_a}-\sum c_\tau\tau|_{T_a}$: only $\mathbf 1_{O_\mu}$ covers $e_a$, the target is a point mass on $T_a$, so Lemma J ([[S33564]]) gives $\ge\dim T_a=\mu-2$ cleaners meeting $T_a$ (this is the proof of S34343(b)).
(b) Add a coordinate $u$ and let $\pi(y)=y|_{[\mu]}+y_ue_a$, linear, onto, parity-preserving, mapping units to units, $|\pi(y)|=|y|$ unless $y_a=y_u=1$. Put $F=\{y\in O_{\mu+1}:y_a=y_u=1\}$ (the 3-partition flat with parts $\{a\},\{u\},[\mu]\setminus a$) and $N=O_{\mu+1}\setminus F$. Then
$$\mathbf 1_{J_{\mu+1}}=\mathbf 1_N\cdot(\mathbf 1_{J_\mu}\circ\pi)+\mathbf 1_F :$$
on $F$ both sides are $1$ (weight $\ge3$); on $N$, $|\pi(y)|=|y|$, so $\pi(y)\in J_\mu$ iff $y\in J_{\mu+1}$; on even vectors both sides vanish. Expand $\mathbf 1_{J_\mu}=\sum c_\tau\tau$. Each $\tau\circ\pi$ is a stabilizer function on the flat $\pi^{-1}(B_\tau)\subseteq O_{\mu+1}$, which avoids the units (they map to units). If $B_\tau\subseteq T_a$, then $y_a+y_u=1$ on $\pi^{-1}(B_\tau)$, which misses $F$: one cleaner. If $B_\tau\subseteq\Phi_a$, then $y_a=y_u$ there and $\mathbf 1_N=\mathbf 1_{\{y_u=0\}}$ on it: one cleaner (restriction to a coordinate hyperplane, (F1) of line 55). If $\tau$ straddles, $\mathbf 1_N=\mathbf 1_{\{y_u=0\}}+\mathbf 1_{\{y_u=1,y_a=0\}}$ splits it into two cleaners. With $\mathbf 1_F$: $t+f+2s+1=|\mathcal C|+s(a)+1$ cleaners.
(c) Apply (a) to an optimal family, and (b). $\square$

Examples. The optimal family of S34343(c) at $\mu=5$, $\{123,124,125,12345\}$, $\{135,145,235,245\}$, $\{134,234\}$, $\{345\}$, has $s(5)=1$ (only the first straddles coordinate $5$), the least value allowed by (c) ($3+\rho(4)-\rho(5)=1$); (b) then gives $\rho(6)\le6$ again. At $\mu=4$, $\{1110,1101\},\{1011,0111\}$ has $s(1)=1$ and (b) gives $\rho(5)\le4$.

So the growth of $\rho$ is governed by one number, $\sigma(\mu)=\min_{\mathcal C\text{ optimal},\,a}s_{\mathcal C}(a)$: write $\Delta(\mu)=\rho(\mu)-\rho(\mu-1)$; then (c) reads
$$\mu-2-\Delta(\mu)\ \le\ \sigma(\mu),\qquad \Delta(\mu+1)\ \le\ 1+\sigma(\mu).$$
Two consequences (PROVED). (i) If $\Delta(\mu)\le2$ then every optimal family for $\mu$ has $s(a)\ge\mu-4$ at every coordinate, so the merge step (b) cannot give $\Delta(\mu+1)\le2$ once $\mu\ge6$: a construction with $\rho(\mu)\le2\mu+O(1)$ cannot be built by one-coordinate merges. (ii) $\Delta(\mu)\ge3$ whenever some optimal family for $\mu$ has a coordinate with at most $\mu-5$ straddlers.

### 1.4 Small values: $\rho(6)\in\{5,6\}$, and the trend $2\mu-6$ (PROVED as labelled, S34583)

**Upper bounds (PROVED).** By Lemma 1.1 the doubling bound S34343(d) holds for $\rho$: $\rho(6)\le2\rho(3)+4=6$, $\rho(7)\le\rho(3)+\rho(4)+5=8$, $\rho(8)\le2\rho(4)+6=10$, $\rho(9)\le\rho(4)+\rho(5)+7=13$.

So $\rho(\mu)\le2\mu-6$ for $4\le\mu\le8$, with equality at $\mu=4,5$: the slope of the known values is exactly the threshold slope $2$ of S34344. Doubling cannot keep it: with $f(\nu)=2\nu-6$, $f(\nu_1)+f(\nu_2)+\nu_1+\nu_2-2=(2\mu-6)+(\mu-8)$ for $\mu=\nu_1+\nu_2$, above $2\mu-6$ once $\mu>8$; one-coordinate merges cannot keep it either (Section 1.3, consequence (i)).

**Proposition 1.4 (PROVED).** $\rho(6)\ge5$.

Proof. Let $\mathcal C$ be a family of $4$ cleaners for $\mathbf 1_{J_6}$. By Lemma 1.3(a) with $\rho(5)=4$: $f(a)+s(a)\ge4$ and $t(a)+s(a)\ge4$ with $t+f+s=4$, so $s(a)=4$ for every $a$: every cleaner has $\mathrm{supp}\,V=[6]$. Every point of $J_6$ ($20$ of weight $3$; six of weight $5$, $\bar a:=\mathbf 1+e_a$) lies in some support, and supports have $\le8$ points (codimension $\ge2$ in $O_6$), so at least three cleaners have $8$ points ($8+8+4+4<26$). By Lemma 1.2(b) these are 3-partition flats, and full $\mathrm{supp}\,V$ (the union of the parts of size $\ge2$) forces type $(2,2,2)$. A $(2,2,2)$ flat contains no $\bar a$ (the two parts avoiding $a$ have even parity on $\bar a$). So the fourth support contains all six $\bar a$, hence their odd sums, among them $\bar1+\cdots+\bar5=e_6$, a unit: impossible. $\square$

**Lemma 1.5 (PROVED; shape of a $5$-family at $\mu=6$).** Let $\mathcal C$ span $\mathbf 1_{J_6}$ with $|\mathcal C|=5$, and put $C_\epsilon(B)=\{d:y_d\equiv\epsilon\text{ on }B\}$, $W(B)=\{a:\bar a\in B\}$.
(a) The sets $C_1(B)$, $B\in\mathcal C$, are pairwise disjoint, and so are the $C_0(B)$; every coordinate is straddled by $\ge3$ cleaners; at least two supports have $8$ points.
(b) $|W(B)|\le4$. $|W(B)|=4$ iff $B$ is the $(4,1,1)$ flat with $X=W(B)$, and then $C_1(B)=W(B)^c$. $|W(B)|=3$ iff $B=Q_A:=\{\bar a,\bar b,\bar c,\mathbf 1+e_a+e_b+e_c\}$ with $A=\{a,b,c\}$, and then $C_1(B)=A^c$. If $|W(B)|=2$ then $|C_1(B)|\ge1$, with equality iff $B$ is a $(3,2,1)$ flat with $2$-part $W(B)$.
(c) (parity) If every cleaner has a private point (a point of $J_6$ in no other support), every point of $J_6$ lies in an odd number of supports; and for each coordinate $i$ an odd number of cleaners have $|B|\le2$ and $\#\{y\in B:y_i=0\}$ odd. In particular $\mathcal C$ contains a line or a point.

Proof. (a) Lemma 1.3(a) with $|\mathcal C|=5$, $\rho(5)=4$: $t(d),f(d)\le1$, $s(d)\ge3$. Sizes: $8+4\cdot4=24<26$.
(b) The odd sums of $\{\bar a:a\in A\}$ are $\mathbf 1+e_S$, $S\subseteq A$, $|S|$ odd; $|S|=5$ is a unit, so $|W|\le4$. For $|A|=4$ these sums form the $(4,1,1)$ flat $\{y_e=y_f=1\}$, $\{e,f\}=A^c$, maximal by Lemma 1.2(b). For $|A|=3$ the span is $Q_A$, and a larger unit-avoiding flat would be a 3-partition flat; those contain $4$, $2$, $0$ points $\bar a$ (types $(4,1,1)$; $(3,2,1)$, the $\bar a$ with $a$ in the $2$-part; $(2,2,2)$). For $W=\{a,b\}$: $e_a+e_b\in V$, and every constant coordinate is $\ne a$, where $\bar a$ is $1$; so $C_1=[6]\setminus\mathrm{supp}\,V$. A line has $|C_1|=4$. A 2-flat has $V=\langle e_a+e_b,v\rangle$ with $v$ even; going through $v$ of weight $2$ and $4$ ($v=\mathbf 1$ gives $\bar a+\mathbf 1=e_a$): either $B=Q_A$, or one of $\bar a+v,\bar b+v$ is a unit, or $V=\langle e_a+e_b,e_c+e_d\rangle$ with $|C_1|=2$. An $8$-point flat with $|W|=2$ is of type $(3,2,1)$, $|C_1|=1$.
(c) A cleaner with private point $x$ has $c_\tau\tau(x)=1$, so $c_\tau\tau\in\mu_4$ on its support; a sum of $k$ elements of $\mu_4$ is $1$ only for $k$ odd (the count of [[S33890]]). So $\sum_B\mathbf 1_B\equiv\mathbf 1_{J_6}\pmod 2$ pointwise on $O_6$. Count the points with $y_i=0$: the right side gives $|J_5|=11$; a flat with $\ge4$ points meets $\{y_i=0\}$ in $0$, half, or all of its points. $\square$

**Proposition 1.6 (PROVED).** A $5$-family for $\mathbf 1_{J_6}$ in which every cleaner has a private point contains at most one $(4,1,1)$ flat.

Proof. Two $(4,1,1)$ flats have disjoint $C_1$ (Lemma 1.5(a)), so their $X$'s cover $[6]$; up to symmetry $B_1=\{y_5=y_6=1\}$, $B_2=\{y_1=y_2=1\}$ (in $O_6$), meeting in $\{\bar3,\bar4\}$, and the other three cleaners have $C_1\subseteq\{3,4\}$. By (c), $\bar3$ lies in a third support $B$; by (b), $|W(B)|\le2$ ($|W|=4$ needs $C_1=\{3,4\}$, $X=\{1,2,5,6\}\not\ni3$; $|W|=3$ needs $|C_1|=3$). If $|W(B)|=2$, $|C_1(B)|=1$, $B$ is $(3,2,1)$ with $3$ in the $2$-part and $C_1=\{4\}$ (the $1$-part is $\{4\}$). If $W(B)=\{3\}$: $C_1(B)\subseteq\{4\}$, the coordinates $1,2,5,6$ are not constant, and every $v\in V\setminus0$ makes $\bar3+v$ of weight $3$; this forces $V=\langle e_x+e_w,e_3+e_x+e_y+e_z\rangle$ with $\{x,w,y,z\}=\{1,2,5,6\}$, $B=\{\bar3,4yz,34w,34x\}$, again $C_1=\{4\}$ (no line through $\bar3$ qualifies: $v\supseteq\{1,2,5,6\}$ even gives $e_4$ or $e_3$). Symmetrically a cleaner through $\bar4$ has $C_1=\{3\}$. So $B_3\ni\bar3$, $B_4\ni\bar4$ are $8$- or $4$-point flats, and by (c) the fifth cleaner $B_5$ is a line or point; a point $p$ would need $p_i=0$ for all $i$, so $B_5=\{T,T^c\}$ for a $3$-set $T$ ($v=\mathbf 1$). The $12$ weight-$3$ points outside $B_1\cup B_2$ (triples containing neither $\{1,2\}$ nor $\{5,6\}$) must be covered by $B_3,B_4,B_5$. A $(3,2,1)$ choice of $B_3$ ($1$-part $\{4\}$, $2$-part $\{3,b\}$) holds the $5$ such points $34x$ ($x\ne b$, $x\notin\{3,4\}$) and $4bx$ ($x$ not the partner of $b$ in $\{1,2\},\{5,6\}$); a $4$-point choice holds $\le3$; for $B_4$ the same with $3,4$ exchanged; $B_3\cap B_4\supseteq\{34x:x\in\{1,2,5,6\}\setminus\{b,b'\}\}$ has $\ge2$ such points. Total $\le5+5-2+2=10<12$ (and $\le5+3+2$ or $3+3+2$ with a $4$-point choice). $\square$

So $\rho(6)=6$ is reduced to excluding $5$-families with at most one $(4,1,1)$ flat (cases: one $(4,1,1)$; none, where the six $\bar a$ are covered by flats with $|W|\le3$ under the disjoint-$C_1$ budget of Lemma 1.5(a),(b)), and $5$-families with a cleaner lacking a private point. I did not finish these cases (OPEN, S34585).

## 2 Obstruction

S34345 is not proved, and no family with $\rho(\mu)\le2\mu+O(1)$ is found. What stands:

1. (PROVED) The problem is phase-free (Lemma 1.1): $\rho(\mu)$ is the least number of stabilizer states supported on unit-avoiding flats $B_U$ (Lemma 1.2) spanning $\mathbf 1_{J_\mu}$. The phase graph $G$ is no lever at all.
2. (PROVED) The known values sit on the threshold line: $\rho(4)=2$, $\rho(5)=4$, $5\le\rho(6)\le6$, $\rho(7)\le8$, $\rho(8)\le10$, i.e. $\rho(\mu)\le2\mu-6$ for $4\le\mu\le8$, and $\rho(9)\le13$. Neither doubling nor one-coordinate merges continue the line $2\mu-6$ (Sections 1.3, 1.4), so $\mu=9$ is the first value where the trend is open in both directions.
3. (PROVED) Every lower bound available here is a face–slice count (Lemma 1.3(a)): the face $\Phi_a$ costs $\rho(\mu-1)$, the slice $T_a$ costs $\mu-2$ (Lemma J), and the two charges overlap exactly in the straddlers. So $\Delta(\mu)=\rho(\mu)-\rho(\mu-1)\ge\mu-2-\min_as_{\mathcal C}(a)$ for every optimal $\mathcal C$. A gain needs a coordinate with few straddlers, and nothing forces one: big cleaners ($(2,2,2)$-type 3-partition flats) straddle every coordinate.
4. (PROVED at $\mu=6$, pinned case) Exact cancellation does bite beyond covering: parity (S33890) plus the $\mathbb F_2$-degree count of Lemma 1.5(c) forces a support of $\le2$ points (a line $\{T,T^c\}$ in the two-$(4,1,1)$ case) and excludes two $(4,1,1)$ flats. But it acts only on families where every cleaner has a private point, and only through the top-degree coefficient, so it costs $O(1)$ terms, not a slope.

Smallest precise open statements:
- **S34585 (OPEN, finite):** $\rho(6)=6$. It decides whether the values $\rho(4),\rho(5),\rho(6)=2,4,6$ stay on $2\mu-6$.
- **S34586 (OPEN, question):** is $\rho(\mu)\le2\mu-6$ for all $\mu\ge4$? A yes refutes S34345 and shows the window route of S34344 cannot cross its threshold; a no at one $\mu$ says nothing asymptotically. The first open case is $\mu=9$ ($\rho(9)\le12$?), needing a family not built from doublings or merges.
- Sufficient for S34345 (PROVED implication, Lemma 1.3(a)): for all large $\mu$ some optimal family for $\mathbf 1_{J_\mu}$ has a coordinate straddled by at most $\mu-4$ of its cleaners, and for infinitely many $\mu$ by at most $\mu-5$. (Not carded: it is a reformulation through the straddler count, not visibly easier.)

## Hand-back

S34345 is not reached either way: there is no proof of $\rho(\mu)-2\mu\to\infty$ or of a linear gain, and no family with $\rho\le2\mu+O(1)$. No 2-adic, NORM-BASED or computational steps were used. Cards are in `cards-63/`, ids S34580–S34586 (S34587–S34609 unused).
- PROVED (S34580): $\rho(\mu,G)=\rho(\mu,\emptyset)$, because the diagonal Clifford $CZ_G$ maps cleaners to cleaners. So $\rho=\bar\rho$, the phase graph is no lever, and the target is $\mathbf 1_{J_\mu}$.
- PROVED (S34581): the unit-avoiding flats of $O_\mu$ are $\{y:\langle S,y\rangle=0\ \forall S\in U\}$, with $U$ of full support and $\mathbf 1\notin U$. The codimension-2 ones are exactly the 3-partition flats.
- PROVED (S34582): for every family $\mathcal C$ and coordinate $a$, with $s(a)$ the number of cleaners straddling $a$:
  - $|\mathcal C|\ge\rho(\mu-1)+\mu-2-s(a)$ (face, plus Lemma J on the slice);
  - $\rho(\mu+1)\le|\mathcal C|+s(a)+1$ (merge a new coordinate into $a$).
  If an increment is $\le2$, every optimal family has $s\ge\mu-4$ everywhere, so merges cannot keep slope 2. An increment is $\ge3$ if an optimal family has a coordinate with $\le\mu-5$ straddlers.
- PROVED (S34583): $5\le\rho(6)\le6$, $\rho(7)\le8$, $\rho(8)\le10$, $\rho(9)\le13$. So $\rho(\mu)\le2\mu-6$ for $4\le\mu\le8$, with equality at $4,5$: exactly the route's threshold slope 2. Doubling and merges both leave this line after $\mu=8$.
- PROVED (S34584): in a 5-family at $\mu=6$, the constant-1 coordinate sets are disjoint, as are the constant-0 ones, and each coordinate has $\ge3$ straddlers; each flat holds $\le4$ weight-5 points. If every term has a private point, parity (S33890) plus an $\mathbb F_2$ count forces a support of $\le2$ points and rules out two $(4,1,1)$ flats. That is exact cancellation beyond covering, but it is worth only $O(1)$ terms.
- OPEN (S34585, finite): $\rho(6)=6$. Left: pinned families with $\le1$ $(4,1,1)$ flat, and families with a term that has no private point.
- OPEN (S34586, question): is $\rho(\mu)\le2\mu-6$ for all $\mu\ge4$? A yes refutes S34345 and caps the window route (S34344) at its threshold. First open case: $\rho(9)\le12$.
- Not carded: S34345 follows if, for all large $\mu$, some optimal family has a coordinate with $\le\mu-4$ straddlers, and $\le\mu-5$ for infinitely many $\mu$.
- File: `attacks/round52-first-rungs/63-window-charge-rho.md`.
