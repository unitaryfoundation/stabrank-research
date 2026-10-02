# Route 17: small-$n$ upper bounds for $\chi(D^n_2)$ and the exact formula

Pure reasoning, no computation; every identity is hand-checked in the log. Labels: **Proved** / **Sketch** / **Conjecture** / **False**.

## Plan

1. $n=7$: look for a 5-term decomposition of $D^7_2$. Candidates: (a) $K_6$ sieve plus a cheap star/junk correction; (b) $W_6$ nested decomposition on the $x_7=1$ slice glued to a $D^6_2$ decomposition on $x_7=0$; (c) the complement splitting via $h=D^7_2-D^7_6$; (d) the 16-edge tile plus a 5-edge star; (e) sieves on $V_{\rm even}(7)$ with a twisted quadric.
2. $n=8..16$: packings of $K_n$ by $K_6$ pairs, $K_5$'s, bipartite pieces and leftover cycles/lines; improve the table $2,2,3,6,6,8,11,13,14,18,21,26,28$.
3. The exact formula: candidates and consistency with the lower bounds.

## Log

(Coordinator update received: the lower bound $\chi(D^7_2)\ge5$ is now claimed by hand, so (1) decides $n=7$.)

### Entry 1. Partition-type 5-term decompositions of $K_7$ all fail (Proved, modulo the rank-3 structure lemma of `09`)

Call a decomposition **partitionable** if its terms split into groups each summing to a 0/1 edge indicator. For 5 terms the group-rank patterns are $2+3$, $1+4$, $1+2+2$, $1+1+3$, $1+1+1+2$, $1^5$. Edge budgets: rank-1 graphs have $1,2,4$ edges; rank-2 graphs with $\ge7$ edges are $K_5$ (10) or two edge-disjoint $C_4$'s (8) (`09` structure lemma), otherwise $\le6$; rank-3 graphs have $\le16$ edges (`05`).
- $1^5$: $\le5\cdot4=20<21$. ✗
- $1+1+1+2$: needs $\ge21-12=9$ edges in the rank-2 group, so it is $K_5$, and the three rank-1 groups partition $K_{1,1,5}$ (11 edges), which would give $\chi(K_{1,1,5})\le3$. ✗ by Prop 1.1.
- $2+3$ with $G_2=K_5$: $G_3=K_{1,1,5}$. ✗ by Prop 1.1.
- $1+2+2$: two rank-2 groups are $\le10+10$ with two edge-disjoint $K_5$'s impossible in $K_7$ (they share $\ge3$ vertices); so $\le10+8+4=22$ and the only candidates are $K_5\sqcup(2C_4)\sqcup C_4$ or $K_5\sqcup 2C_4\sqcup\{\text{point}\}$... all contain $K_5$ plus a rank-3 partition of $K_{1,1,5}$. ✗ Also $8+8+4=20<21$. ✗
- $1+1+3$: rank-3 group $\ge13$ edges; covered below together with $2+3$.
- $2+3$ with $G_2=2C_4$ (8 edges): $G_3$ is a 13-edge graph. Treated in Entry 2.
- $2+3$ with $\lvert G_2\rvert\le6$: $G_3$ needs $\ge15$ edges at rank 3. (Sketch) the 15–16-edge rank-3 graphs coming out of `05` §3–6 are the $K_6$ sieve family, plus possibly type-H triangles with $e_X\le4$ and a $K_{3,4}$-hull pair (16 edges); a $K_{3,4}\subseteq K_7$ plus a 4-cycle is not the complement of a 5–6-edge rank-2 graph containing ... (not finished). **Open as stated**, but see Entry 2 for why all these are dominated by the slice argument.
- $1+4$: the rank-4 part is $K_7$ minus a point, a line, or a $C_4$ (20, 19, 17 edges). Not decided here.

**Proposition 1.1 (Proved).** $\chi(K_{1,1,m})=\lceil m/2\rceil+1$. In particular $\chi(K_{1,1,5})=4$, so $K_7=K_5\sqcup K_{1,1,5}$ gives only $2+4=6$.

*Proof.* Vertices $1..m$ and $a,b$; edges $ia,ib,ab$. As a function of $(y,x_a,x_b)$:
$$\Psi=W_m\otimes(\lvert10\rangle+\lvert01\rangle)+\lvert0^m\rangle\lvert11\rangle.$$
CNOT $a\to b$ maps $(x_a,x_b)$: $10\mapsto11$, $01\mapsto01$, $11\mapsto10$. So $\Psi\mapsto W_m\otimes(\lvert0\rangle+\lvert1\rangle)_a\lvert1\rangle_b+\lvert0^m\rangle\lvert1\rangle_a\lvert0\rangle_b$. The unnormalised Hadamard $\lvert0\rangle\mapsto\lvert0\rangle+\lvert1\rangle$, $\lvert1\rangle\mapsto\lvert0\rangle-\lvert1\rangle$ on qubit $a$ sends $\lvert0\rangle+\lvert1\rangle\mapsto2\lvert0\rangle$, so
$$\Psi\ \mapsto\ 2\sum_{i\le m}\delta_{(e_i,0,1)}+\delta_{(0,0,0)}-\delta_{(0,1,0)}.$$
The $m+2$ points are affinely independent (differences from $(0,0,0)$: $e_i+e_b$ and $e_a$, linearly independent). An affine bijection is a Clifford, so $\Psi$ is a weighted $W_{m+2}$ with all weights nonzero: by round 3-W Theorem 2, $\chi\ge\lceil(m+2)/2\rceil$. Upper bound: pair the two weight-$\pm1$ points into one line term and use $\chi(W_m)=\lceil m/2\rceil$. $\square$

(Lesson: a graph with a vertex cover of size 2 through an edge collapses to a weighted $W$; the extra edge $ab$ costs a whole term.)

### Entry 2. The "two overlapping $K_6$'s" reformulation, and $S_5$-invariant decompositions need 6 (Proved)

**2.1 Identity (Proved).** Write $x=(y,x_6,x_7)$, $y\in\mathbb F_2^5$, $j_v=1^7+e_v$ (weight 6). Put
$$\Pi:=\mathbf 1\{x:\lvert x\rvert\equiv2\ (4),\ (x_6,x_7)\ne(1,1)\}=\mathbf 1_{K_7-\{67\}}+\delta_{j_6}+\delta_{j_7},\qquad C:=\delta_{e_6+e_7}-\delta_{j_6}-\delta_{j_7}.$$
Then $D^7_2=\Pi+C$. Check: weight-2 points of $\{\lvert x\rvert\equiv2\ (4)\}$ are the 21 edges, of which only $67$ has $x_6=x_7=1$; weight-6 points are $j_1,\dots,j_7$, and $j_v$ has $x_6=x_7=1$ unless $v\in\{6,7\}$. ✓ So $\Pi=\mathbf 1_{T_1\cup T_2}$ with $T_1=K_6([7]\setminus7)\cup\{j_7\}$, $T_2=K_6([7]\setminus6)\cup\{j_6\}$ the two $K_6$ sieve sets (overlap $K_5$ on $[5]$).
- $\chi(\Pi)\le4$: on $V=V_{\rm even}(7)$, $\Pi=\tfrac12(1-(-1)^{e_2})\cdot\tfrac12(1+(-1)^{x_6x_7})=\tfrac14\big[1+(-1)^{x_6x_7}-(-1)^{e_2}-(-1)^{e_2+x_6x_7}\big]\mathbf 1_V$.
- $\chi(C)=2$: three points; $j_6+j_7=e_6+e_7$, so $\{0,j_6,j_7,e_6+e_7\}$ is a plane and $C=\pm\big(\text{plane term with values }(\mp1;-1,-1,+1)\big)\mp\delta_0$ (the plane condition $f(0)f(e_6+e_7)/(f(j_6)f(j_7))=\pm1$ holds). Not a flat, so not 1.
- Hence $\chi(D^7_2)\le\chi(\Pi)+2\le6$, and $\chi(D^7_2)\le1+\chi(\Pi\pm\delta_0)$. **$\chi(\Pi)=3$ or $\chi(\Pi\pm\delta_0)=4$ would give 5.** This is the same $K_6$ pair as route 4's record tile, but the two 6-sets share 5 vertices instead of $\le1$, so the junk points now lie on a *plane* with the missing edge $67$ rather than on a line.

**2.2 Symmetric slot calculus.** Let $S_5$ act on $y$. A stabilizer state on 7 qubits invariant up to scalar under $S_5$ is invariant (the sign character would force vanishing: every $y\in\mathbb F_2^5$ is fixed by a transposition). Its slice at a slot $s=(x_6,x_7)$ is a symmetric stabilizer function of $y$, hence a function of $w=\lvert y\rvert$. Classification by $y$-support (hand check below):
- *periodic type*: support $\mathbb F_2^5$, $E$ (even $y$) or $O$ (odd $y$); the slice is $w\mapsto c\,i^{kw}(-1)^{\epsilon\binom w2}$ on the support, which is 4-periodic in $w$. On $E$ the only symmetric stabilizer functions are $(f_0,f_2,f_4)\propto(1,\pm1,1)$: the planes $\{0,e_{12},e_{13},e_{23}\}$, $\{e_{12},e_{13},e_{14},e_{1234}\}$ force $f_0,f_4\in\pm f_2$, and $(1,1,-1)$, $(-1,1,1)$, $(1,-1,-1)$ would be $(-1)^{\mathbf 1_X}$ with $\lvert X\rvert=5,1,15$ odd, not a quadric in dimension 4. Same on $O$ with $(f_1,f_3,f_5)$.
- *GHZ type*: $y$-support inside $\{0,1^5\}$; slice in $\mathrm{span}(\delta_{w=0},\delta_{w=5})$.
Every term is of one type in all its slots (the $y$-direction space is common). Periodic vectors and $\mathrm{span}(\delta_{w=0},\delta_{w=5})$ meet in $0$. So the GHZ-type terms must sum exactly to the non-periodic part of each slot target:
- slot $00$: $D^5_2=(0,0,1,0,0,0)$ over $w=0..5$, already periodic;
- slots $01,10$: $W_5=(0,1,0,0,0,1)-\delta_{w=5}$;
- slot $11$: $\delta_0=0+\delta_{w=0}$.
So the GHZ part is exactly $C$ and the periodic part is exactly $\Pi$ (consistent with 2.1).

**Lemma 2.3 (sign rigidity; Proved).** For a periodic-type term, the ratio $\sigma=t(w+2)/t(w)$ is the same in every slot and every parity: $\chi_{k,\epsilon}(w+2)/\chi_{k,\epsilon}(w)=i^{2k}(-1)^{\epsilon(2w+1)}=(-1)^{k+\epsilon}$. Slots of one term differ by a Pauli on $y$ that keeps the slices symmetric. A $Z$-twist $(-1)^{u\cdot y}$ keeps symmetry only for $u\in\{0,1^5\}$, which is constant on a parity class. An $X$-shift gives $\chi(y+v)=\mathrm{const}\cdot\chi(y)(-1)^{(k+\epsilon)(y\cdot v)+\epsilon\lvert y\rvert\lvert v\rvert}$, again a $Z$-twist. On $E/O$ supports, $(-1)^{e_2}$ restricted to $O$ is $(1,-1,1)$, never constant. So $\sigma$ is preserved. (There is no symmetric Clifford phase $i^{\lvert y\rvert x_6}$: that would be a controlled-$S$.)

**Proposition 2.4 (Proved).** Every decomposition of $D^7_2$ into stabilizer states each invariant under $S_5$ acting on 5 of the coordinates has at least 6 terms. (6 is attained: $\Pi$ by 4 and $C$ by 2.)

*Proof.* GHZ-type terms sum to $C$: $\ge2$. For the periodic part $\Pi$, split each slot into parity cells, 8 cells in all, and evaluate on the pair $(w,w+2)$. A term contributes $a(1,\sigma)$ to each cell it touches, with one $\sigma$ for the whole term.
- The nonzero cells are $(00,\text{even})$ with target $(0,1)$ and $(01,\text{odd})$, $(10,\text{odd})$ with target $(1,0)$. None is a multiple of $(1,\pm1)$, so each needs terms of both signs.
- In a zero cell, the contributions of each sign must cancel, so each sign present there has $\ge2$ terms.

With 3 terms the signs are, up to swapping, $(+,+,-)$. The lone $-$ term must touch all three nonzero slots $00,01,10$. Its slot set is a flat of $\mathbb F_2^2$, so it is all four slots, and it touches a cell of slot $11$ (a zero cell) with nobody of its sign to cancel it. Contradiction. Two terms are even fewer. So the periodic part needs $\ge4$. $\square$

*Remark.* Set-wise $S_5$-invariance is weaker. $A_5$-invariant states are symmetric, because $A_5$ is transitive on $k$-subsets and perfect, so the orbits of $S_5$ on a 5-term set have size 1 or 5. Proposition 2.4 therefore leaves only the case of **one orbit of five terms, each stabilised by an $S_4$**. That case is open.

(Coordinator reassigned this agent to route 25 at this point; parts (2) and (3) were not started.)

## Summary

**Proved.**
1. **Prop 1.1: $\chi(K_{1,1,m})=\lceil m/2\rceil+1$.** A CNOT and a Hadamard on the edge $ab$ turn $K_{1,1,m}$ into a weighted $W_{m+2}$ on affinely independent points, and round 3-W Thm 2 applies. So $\chi(K_{1,1,5})=4$, and the split $K_7=K_5\sqcup K_{1,1,5}$ gives only $2+4=6$.
2. **Partition-type 5-term decompositions of $K_7$ (Entry 1).** The patterns $1^5$, $1+1+1+2$, $1+2+2$ and $2+3$ with $G_2=K_5$ are all impossible. Still open: $2+3$ with $G_2=2C_4$ (a 13-edge rank-3 complement), $2+3$ with a $\le6$-edge $G_2$ (needs a 15–16-edge rank-3 graph other than the $K_6$ family), and $1+4$.
3. **Identity 2.1.** $D^7_2=\Pi+C$, where $\Pi=\mathbf 1_{T_1\cup T_2}$ is the union of the two $K_6$ sieve sets on $[7]\setminus7$ and $[7]\setminus6$, and $C=\delta_{67}-\delta_{j_6}-\delta_{j_7}$ lies on a plane through $0$. Also $\chi(\Pi)\le4$ and $\chi(C)=2$. **So $\chi(D^7_2)\le5$ iff (in this family) $\chi(\Pi)=3$ or $\chi(\Pi\pm\delta_0)=4$.** This is the natural target for anyone continuing (1).
4. **Prop 2.4.** A decomposition of $D^7_2$ whose terms are each $S_5$-invariant (on any 5 coordinates) has $\ge6$ terms. The proof splits each target into a 4-periodic part and a GHZ part. The GHZ part is $C$ and costs 2. For the periodic part, each term carries a single sign $\sigma=t(w+2)/t(w)$ (Lemma 2.3), and a three-cell sign-counting argument then forces $\ge4$ terms. Consequently every decomposition invariant under $S_6$ or $S_7$ (term-wise or set-wise) also has $\ge6$ terms. The only set-wise $S_5$-invariant case left open is a single orbit of five $S_4$-stabilised terms.

**Sketch / observed.** The natural gluings all give exactly 6:
- $K_6$ sieve + star is a $K_6$ sieve plus an affine $W_7$, since the junk point and the six star edges are affinely independent;
- the 16-edge tile + 5-edge star reduces to the same affine $W_7$;
- $W_6$ nested + $K_6$ sieve cannot share a term, because the dimensions $\{2,3,3\}$ and $\{5,5,0\}$ do not match;
- $2+5$ and $1+6$ splits give 6, and $3+4$ gives 7.

**Not done.** (2), the table improvements for $n=8..16$, and (3), the formula proposal. Given the claimed $\chi(D^7_2)\ge5$, $\lceil n(n-1)/12\rceil$ already fails at $n=7$ (it gives 4). Any exact formula needs a lower-order correction at small $n$, while the leading term $n^2/12$ remains the construction's.
