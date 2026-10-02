# Round 19, route 07: the surviving 8-term $\mu_8$ ansatz for $\mathrm{cat}_9$ (2026-09-19)

**Rule:** no computation; proofs by hand only.

**Plan.**
1. Restate the round-18 route-07 survivor: four $\mu_8$-phased rank-2 pieces $\mathrm{glue}(a_j,\mathrm{cat}_4)$ on 3-sets $S_j$, no pair in three sets.
2. Write the ansatz explicitly and reduce to a finite system over $\mathbb{Q}(\omega)$ on weight / orbit classes.
3. Solve or refute using Thm S, Thm B3, Y4/M, parity picture, round-19 route 04.
4. If refuted, name the next-most-plausible 8-term shape.

## Log

### Entry 1: the ansatz written out, and two free reductions

Conventions of round 18 route 07: $\mathrm{cat}_m=\sum_{\lvert x\rvert\text{ even}}i^{\lvert x\rvert/2}\ket x$, $h(z)=i^{\lfloor\lvert z\rvert/2\rfloor}$ on 3 bits, values $(1,1,i,i)$ by weight. $\pi(y)=\lvert y\rvert\bmod2$, $p_S(x)=\pi(x_S)$.

**Ansatz.** 3-sets $S_1,\dots,S_4\subset[9]$, distinct, no pair of qubits in three of them, and 7-qubit stabilizer vectors $A_j(y,p)$ ($y$ on $\bar S_j$):
$$\mathrm{cat}_9=\sum_{j=1}^4 A_j(x_{\bar S_j},p_{S_j})\,h(x_{S_j}),\qquad h=\tfrac{1+i}{2}\mathbf 1+\tfrac{1-i}{2}(-1)^{e_2},$$
so piece $j$ is $U_j+V_j$ with $U_j=\tfrac{1+i}2A_j(\cdot)$ and $V_j=\tfrac{1-i}2A_j(\cdot)(-1)^{e_2(x_{S_j})}$. Both are $\mu_8$-phased ($\tfrac{1\pm i}2=\omega^{\pm1}/\sqrt2$).

**Reduction R1 (Proved): WLOG every $A_j$ lives on the even cube.** Apply $\Pi_{+Z^{\otimes9}}$. It fixes $\mathrm{cat}_9$ and replaces $A_j$ by $a_j(y)\,\delta_{p=\pi(y)}$ with $a_j(y):=A_j(y,\pi(y))$, which is a 6-qubit stabilizer vector or $0$. The ansatz becomes
$$(\ast)\qquad \mathrm{cat}_9(x)=\sum_j a_j(x_{\bar S_j})\,h(x_{S_j})\quad\text{for all even }x .$$

**Reduction R2 (Proved): phase-stripped form.** Two identities: $h(z)=\omega^{\lvert z\rvert}\bar\omega^{\pi(z)}$ (check $w=0..3$: $1,\ \omega\bar\omega=1,\ \omega^2=i,\ \omega^3\bar\omega=i$), and on the even cube $\mathrm{cat}_9(x)=g(x_{\bar S})\,h(x_S)$ for every 3-set $S$, where
$$g(y)=i^{\lceil\lvert y\rvert/2\rceil}\quad(6\text{ qubits}),$$
the parity-picture state ($g\cong\mathrm{cat}_7$). Check: for $\lvert z\rvert$ even, $\lfloor\lvert z\rvert/2\rfloor+\lceil\lvert y\rvert/2\rceil=\lvert x\rvert/2$; for $\lvert z\rvert$ odd, $\tfrac{\lvert z\rvert-1}2+\tfrac{\lvert y\rvert+1}2=\lvert x\rvert/2$. Dividing $(\ast)$ by $\mathrm{cat}_9$:
$$(\mathrm{E})\qquad \sum_{j=1}^4\alpha_j(x_{\bar S_j})=1\ \text{ on the even cube},\qquad \alpha_j:=\bar g\,a_j .$$
If all $S_j$ are equal this reads $\sum_ja_j=g$, which needs $4\ge c_7=6$ terms. That is round 18's "dead" case.

### Entry 2: the Fourier (junta) form of (E) and a local no-go

**Frame.** $\mathrm{cat}_9=T^{\otimes9}\ket{E}$ with $E(x)=[\lvert x\rvert\text{ even}]$, because $\mathrm{cat}_9(x)=\omega^{\lvert x\rvert}$ on even $x$. So $\mathrm{cat}_9$ is fixed by $K_{ab}:=T^{\otimes9}X_aX_bT^{\dagger\otimes9}=M_aM_b$ with $M=(X+Y)/\sqrt2$, for **every** pair $a,b$. These are Clifford, non-Pauli involutions: $K_{ab}f(x)=-i\,i^{x_a+x_b}f(x+e_a+e_b)$. Piece $j$ is fixed by $K_{ab}$ for $a,b\in S_j$. (Proved; direct check.)

**Lemma F (Fourier support, Proved).** Write $W_j$ for the even-weight vectors supported in $S_j$, so $\alpha_j$ is $W_j$-invariant. Characters of the even cube are $u\in\mathbb F_2^9/\langle\mathbf 1\rangle$, i.e. 2-colourings of $[9]$ up to swapping colours. $\hat\alpha_j$ lives on $R_j=\{u:\ S_j\text{ monochromatic}\}$. Then (E) says, for every $u$,
$$\sum_{j:\ S_j\text{ mono under }u}\hat\alpha_j(u)=256\,[u\equiv0].$$
Hence $\hat\alpha_j$ vanishes on colourings where $S_j$ is the only monochromatic set, and
$$a_j\in\sum_{k\ne j}F_{jk},\qquad F_{jk}:=g\cdot\{\varphi:\ \varphi\ \text{invariant under }D_{jk}\},\quad D_{jk}:=W_k\vert_{\bar S_j}.$$
Concretely:
- $D_{jk}=\langle e_c\rangle$ if $\lvert S_j\cap S_k\rvert=2$ ($c$ the odd point of $S_k$);
- $D_{jk}=\langle e_c,e_{c'}\rangle$ if $\lvert S_j\cap S_k\rvert=1$;
- $D_{jk}=W_k$ if the two sets are disjoint.

Also $\hat\alpha_j(u)=\langle Z^{u_j}g,a_j\rangle$: the "$g$-spectrum" of $a_j$ in the orthogonal basis $\{Z^wg\}$ (unimodular entries, so Donoho–Stark gives $\lvert\mathrm{supp}\,a\rvert\cdot\lvert\mathrm{supp}\,\hat\alpha\rvert\ge64$).

**Lemma N (local no-go, Proved).** If $\lvert S_j\cap S_k\rvert\le1$, then $F_{jk}$ contains no nonzero stabilizer vector.

*Proof.* Take $a=g\varphi$ with $\varphi$ constant on the cosets of $D=D_{jk}$ (2-dimensional in both cases). Restrict $a$ to one coset, meaning: fix the coordinates off the coset, and in the disjoint case also apply $\Pi_{\pm Z^{\otimes3}_{S_k}}$. The restriction of a stabilizer vector is stabilizer or $0$. On the coset, $a\propto g$, and $g$ on such a plane has the pattern $(1,i,i,i)$ or $(1,1,1,i)$ (a controlled-$S$ state, not stabilizer). Check for $\langle e_c,e_{c'}\rangle$ with weight $w$ off the plane: $i^{\lceil(w+s+t)/2\rceil}$ gives $(1,i,i,i)\,i^{w/2}$ for $w$ even and $(1,1,1,i)\,i^{(w+1)/2}$ for $w$ odd. The even and odd planes of $S_k$ give the same two patterns. So every restriction is $0$, and $a=0$. $\square$

By contrast, for $\lvert S_j\cap S_k\rvert=2$ ($D=\langle e_c\rangle$), and for $D$ spanned by disjoint weight-2 vectors, $g$ restricted to cosets *is* stabilizer. The obstruction is specific to the "fat" directions.

**Remark (why counting cannot close it).** Every stabilizer-bra or Pauli-projection count is at best tight:
- a 2-qubit bra on a shared pair gives $6\le6$;
- a 3-qubit bra on $S_j$ gives $\langle\beta\vert\mathrm{cat}_9=A\,\mathrm{cat}_6+B\,g^{\rm od}$, of rank $F_6(B/A)\le c_7=6$, against $1+2+2+2=7$.

Rank arguments that treat pieces as black boxes stop exactly at $c_7=c_8=6$. A refutation must use the internal linear structure (Lemma F).

### Entry 3: magic frame; the $K_4^{(3)}$ configuration is dead

**Magic frame (Proved, reformulation).** Let $M=TXT^\dagger=(X+Y)/\sqrt2$ and let $m_v=\bigotimes_cT\ket{(-1)^{v_c}}$ be its product eigenbasis. Then $H^{\otimes9}T^{\dagger\otimes9}\mathrm{cat}_9\propto\ket{0^9}+\ket{1^9}$. Piece $j$ becomes $\iota_j(R^{\otimes7}A_j)$, where $R=HT^\dagger$ and $\iota_j$ copies the 7th qubit $p$ onto the three qubits of $S_j$. So the ansatz is
$$\mathrm{GHZ}_9=\sum_j\iota_j\big(B_j\big),\qquad B_j(v)=\langle m_v\vert A_j\rangle\ \ (\text{the "magic spectrum" of }A_j),$$
a pointwise system on $v\in\mathbb F_2^9$. In this language Lemma F reads
$$A_j\in\sum_{k\ne j}\mathrm{Fix}(\mathcal M_{jk}),$$
where $\mathcal M_{jk}$ is generated by $M_cM_p$ for $c\in S_k\setminus S_j$ (overlap 1 or 2), or by $M_aM_b$ for $a,b\in S_k$ (disjoint). Lemma N says $\mathrm{Fix}$ of a 3-point $MM$-group holds no stabilizer vector. By contrast:

**Lemma 2F (Proved).** $\mathrm{Fix}(M_bM_p)$ on two qubits is $\mathrm{span}(\mathrm{cat}_2,\Psi^+)$. A stabilizer vector in $\mathrm{span}(\mathrm{cat}_2,\Psi^+)_{bp}\otimes\mathbb C^{2^r}$ is $\mathrm{cat}_2\otimes s$ or $\Psi^+\otimes s'$, never a mixture.

*Proof.* The two summands are the $Z_bZ_p=\pm1$ parts. If both are nonzero, some $Q\in\mathrm{Stab}$ anticommutes with $Z_bZ_p$ and maps one part to the other, so $\Psi^+\propto Q_{bp}\mathrm{cat}_2$. But the Pauli orbit of $\mathrm{cat}_2=\ket{00}+i\ket{11}$ is $\{\ket{00}\pm i\ket{11},\ket{01}\pm i\ket{10}\}$ up to scalars, and $\Psi^+=\ket{01}+\ket{10}$ is not in it. $\square$

(Equivalently, in the 6-qubit picture: $a=\ket{+i}_b\otimes s+\ket+_b\otimes s'$ with $s$ even and $s'$ odd is stabilizer only if $s=0$ or $s'=0$, because Pauli images of $\ket{+i}$ are $\ket{\pm i}$.)

**Proposition K4 (Proved).** The configuration $S_j=B\setminus\{b_j\}$ (the four triples of a 4-set $B$, rest $R$, $\lvert R\rvert=5$) has no solution.

*Proof.* Every $S_k$ with $k\ne j$ meets $S_j$ in two points and $S_k\setminus S_j=\{b_j\}$. So all three $D_{jk}$ equal $\langle e_{b_j}\rangle$, and Lemma F gives $\alpha_j=\varphi_j(x_R)$, a function of $x_R$ alone. Then (E) is $\sum_j\varphi_j=1$ on $\mathbb F_2^5$. Now $g(x_b,x_R)=i^{x_b}g_5^{\rm ev}(x_R)+g_5^{\rm od}(x_R)$, with $g_5(x_R)=i^{\lceil\lvert x_R\rvert/2\rceil}$. So
$$a_j=\ket{+i}_{b_j}\otimes s_j+\ket{+}_{b_j}\otimes s'_j,\qquad s_j=g_5^{\rm ev}\varphi_j,\quad s'_j=g_5^{\rm od}\varphi_j .$$
By Lemma 2F each $j$ has $s_j=0$ or $s'_j=0$, and the nonzero one is stabilizer. Summing, $\sum_js_j=g_5^{\rm ev}=\mathrm{cat}_5$ and $\sum_js'_j=g_5^{\rm od}=\mathrm{cat}^o_5$. Each has rank $c_5=3$, and each $j$ feeds only one of the two sums. So $4\ge3+3$, a contradiction. $\square$

This is the prototype. **The pieces must split into an "even" and an "odd" team, and each team must rebuild a smaller cat.** Next: all configurations.

### Entry 4: the complete finite system (profiles), and why Lemma F alone cannot finish

**Proposition P (complete linear parametrization, Proved).** Solutions of (E) with $\alpha_j\in V_j$ are exactly
$$\alpha_j=\Phi_j:=c_j+\sum_{k\ne j}\psi_{jk},\qquad \psi_{kj}=-\psi_{jk}\in V_j\cap V_k,\qquad \sum_jc_j=1 .$$
*Proof.* Fourier: at a character $u$ the kernel of $(\hat\alpha_j(u))_{j\in J(u)}\mapsto\sum$ is spanned by pairwise differences. $\square$

Here $V_j\cap V_k$ is the set of functions of $x$ modulo $W_j+W_k$:
- overlap 2: a function of the 5 coordinates off $S_j\cup S_k$;
- overlap 1: a function of the 4 coordinates off $S_j\cup S_k$;
- disjoint: a function of the 3 coordinates off $S_j\cup S_k$ and of $p_{S_j}$.

So **the ansatz is equivalent to: choose the configuration, six antisymmetric pair-functions $\psi_{jk}$ and constants $c_j$ such that every $a_j=g_{\bar S_j}\Phi_j$ is a 6-qubit stabilizer vector.** This is the finite system over $\mathbb Q(i)$ asked for. Solvability over $\mathbb C$ implies solvability over $\mathbb Q(i)$, since for fixed stabilizer shapes the system is linear with $\mathbb Q(i)$ coefficients.

**Modulus rigidity (Proved, elementary).** A stabilizer vector has constant modulus on an affine support, and $\lvert g\rvert=1$. So $\lvert\Phi_j\rvert\in\{0,\lambda_j\}$ with affine support, and $\Phi_j=\lambda_j\,i^{\,q_j(y)-\lceil\lvert y\rvert/2\rceil}$ on it ($q_j$ a stabilizer $\mathbb Z_4$-quadratic). After multiplying by $\mathrm{cat}_9$, (E) becomes a **phase tiling** of the even cube:
$$\sum_j\lambda_j\,i^{\,\mathrm{Maj}(x_{S_j})+q_j(x_{\bar S_j})}\,[x\in A_j]=i^{\lvert x\rvert/2},\qquad h=i^{\mathrm{Maj}_3}.$$
- At any point covered by one piece only, that piece's $\lambda_j\in\mu_4$ (after normalization).
- A region covered only by piece $j$ cannot contain a coset of a coordinate 2-plane of $\bar S_j$, because $g$ is a controlled-$S$ pattern there (as in Lemma N).

**Local solutions exist: the "singlet trick" (Proved).** Lemma F does not kill fat configurations piece by piece. Example: for $Q_1=\{1,2,3\}$ and $Q_2=\{1,2,4\}$, the stabilizer state $\mathrm{cat}_2(1,2)\otimes\mathrm{singlet}(3,4)$ has magic spectrum on $\{v_1=v_2,\ v_3\ne v_4\}\subset L_{Q_1}\cup L_{Q_2}$. The singlet has $M\otimes M=\det M=-1$, and one of $v_3,v_4$ equals $v_1$. So $\mathrm{Fix}(\mathcal M_{Q_1})+\mathrm{Fix}(\mathcal M_{Q_2})$ contains stabilizer states although each summand contains none. Concretely, in the chain configuration $S_1=\{1,2,3\},S_2=\{2,3,4\},S_3=\{3,4,5\},S_4=\{4,5,6\}$, piece 1 admits $A_1=\mathrm{singlet}(p,5)\otimes\mathrm{cat}_2(4,6)\otimes s(7,8,9)$ with $s$ odd, as well as $\mathrm{cat}_2(4,p)\otimes s$ and $\Psi^+(4,p)\otimes s'$. **Heuristic consequence:** a refutation must use the cross-coupling (the same $\psi_{jk}$ appears in $a_j$ and in $a_k$), not single-piece constraints.

**Two quick negative checks (Proved).**
1. *Grid, rows $S_1,S_2,S_3$ and one column $S_4$; row piece with product ansatz.* All three $D_{1k}$ are fat. The ansatz $A_1=\mathrm{cat}_2\otimes\mathrm{cat}_2\otimes(\text{state on }r_2,r_3,p)$ forces the 3-qubit factor into the magic-GHZ span, which Lemma N forbids. The same happens with a singlet on $(r_2,r_3)$: the 4-qubit factor is forced into the magic-GHZ span of $\{s_2,t_2,s_3,t_3\}$. Other row-piece shapes are not excluded.
2. *Two blocks $S_1=\{1,2,3\},S_2=\{1,2,4\},S_3=\{5,6,7\},S_4=\{5,6,8\}$ with block-product teams* $\mathrm{cat}_4(B_1)\otimes y_1+\mathrm{cat}^o_4(B_1)\otimes y_2+(\text{same on }B_2)$. Projecting on the $B_1$-parity gives $\mathrm{cat}_4(B_1)\otimes(\mathrm{cat}_5-y_1)=(\text{stabilizer terms with }B_1\text{-marginal range a stabilizer code})$. So those terms vanish and $y_1=\mathrm{cat}_5$ must have rank 1, which is false. Mixed pieces are not excluded.

### Entry 5: the contraction identity; a second configuration dies

**Contraction identity (Proved).** Apply the projector $P_j$ onto $V_j$ to (E), and multiply by $g_{\bar S_j}$:
$$g_{\bar S_j}=a_j+\sum_{k\ne j}\Gamma_{jk},\qquad \Gamma_{jk}:=g_{\bar S_j}\,P_j\alpha_k=\tfrac14 L_{S_j}^\dagger(\mathrm{piece}_k)\big\vert_{\rm even}.$$
Here $g_{\bar S_j}\cong\mathrm{cat}_7$ has rank $6$. So **$6\le1+\sum_{k\ne j}\operatorname{rank}\Gamma_{jk}$ for every $j$.**

**$\Gamma$ for an overlap-2 neighbour (Proved).** Let $S_j=\{a,b,c\}$, $S_k=\{a,b,d\}$, $\rho=[9]\setminus(S_j\cup S_k)$ (5 qubits). Contract $x_a,x_b$ using $\bar h(00c)h(00d)+\bar h(11c)h(11d)=2$ and $\bar h(01c)h(01d)+\bar h(10c)h(10d)=2i^{x_d-x_c}$. Put $\tilde a(x_d,x_\rho):=a_k(x_c=x_d+\pi(x_\rho),x_\rho)$, a Clifford relabelling of $a_k$. Then
$$\Gamma_{jk}\propto\Pi_{+Y_d}\,\tilde a^{\,\rho\text{-even}}+\Pi_{+X_d}\,\tilde a^{\,\rho\text{-odd}}.$$
Check: for $\pi_\rho=0$ the phase is $-i(-1)^{x_d}$, giving $I-iZX=I+Y$; for $\pi_\rho=1$ it is $1$, giving $I+X$. So $\operatorname{rank}\Gamma_{jk}\le2$, and $\operatorname{rank}\Gamma_{jk}\le1$ whenever $a_k$ has definite parity on $\rho$ (or one of the two projections vanishes).

**Pure-thin pieces.** Piece $k$ is *pure thin in direction $c$* if $e_c\in D_{kl}$ for all $l\ne k$. Then $\sum_lF_{kl}=F(\langle e_c\rangle)$ and Lemma 2F gives $a_k=\ket{+i}_c\otimes s$ ($s$ even) or $\ket+_c\otimes s'$ ($s'$ odd). This happens iff $c$ lies in all three other sets and each of them meets $S_k$. For such $k$ and any $j$ with $S_j\setminus S_k=\{c\}$ and overlap 2, $\operatorname{rank}\Gamma_{jk}=1$ (direct check: $\Gamma=2\ket{+i}_d\otimes s$, resp. $2\ket{+i}_d\otimes s'$ up to phase).

**Proposition C1 (Proved).** The configuration $S_1=\{1,2,3\},S_2=\{1,2,4\},S_3=\{1,3,4\},S_4=\{2,4,5\}$ ($K_4^{(3)}$ minus one triple, plus a tail) has no solution.

*Proof.* Lemma F with nested directions gives:
- piece 1 is pure thin in $e_4$ ($D_{12}=D_{13}=\langle e_4\rangle\subset D_{14}=\langle e_4,e_5\rangle$), so $\alpha_1=\varphi_1(x_5,x_R)$;
- piece 3 is pure thin in $e_2$, so $\alpha_3=\varphi_3(x_5,x_R)$;
- piece 4 is pure thin in $e_1$ ($D_{42}=\langle e_1\rangle\subset D_{41}=D_{43}=\langle e_1,e_3\rangle$), so $\alpha_4=\varphi_4(x_3,x_R)$.

All three are $W_2$-invariant, so $\Gamma_{2k}=g_{\bar S_2}\alpha_k$. By Lemma 2F these are $\ket{\cdot}_3\otimes s_1$, $\ket{\cdot}_3\otimes s_3$ and $\ket{\cdot}_5\otimes s_4$, each of rank 1. The identity at $j=2$ then writes $g_{\{3,5\}\cup R}$ (rank $c_7=6$) as 4 stabilizer vectors. Contradiction. $\square$

(Proposition K4 is the case where the identity holds at every $j$ with all $\Gamma$ of rank 1: $g=a_j+3$ terms. The even/odd team proof above is the same fact seen differently.)

### Entry 6: Criterion PT, the star dies, and the configuration census

**Criterion PT (Proved).** Suppose some $j$ has three neighbours $k$ with $\lvert S_j\cap S_k\rvert=2$. Suppose further that at least two of them are pure thin in direction $S_j\setminus S_k$. Then the configuration is dead.

*Proof.* In the contraction identity at $j$, those two $\Gamma_{jk}$ have rank 1 (Entry 5), and the third has rank $\le2$ (overlap-2 formula). So $1+1+1+2=5<6=\operatorname{rank}g_{\bar S_j}$. $\square$

**Proposition Star (Proved).** $\{123,124,135,236\}$ is dead. Pieces 2, 3 and 4 are pure thin in $e_3,e_2,e_1$ respectively. For example, for piece 2: $S_1\setminus S_2=\{3\}$, $S_3\setminus S_2=\{3,5\}$, $S_4\setminus S_2=\{3,6\}$, and all three sets meet $S_2$. These directions are exactly $S_1\setminus S_k$, and all overlaps with $S_1$ are 2. Apply PT at $j=1$.

**Census by the overlap-2 graph** (vertices = pieces, edge = the two sets share a pair). Here $t$ is the number of edges. A triangle of overlap-2 edges forces the three sets into one 4-set $B$, since a common pair would lie in three sets.

| $t$ | configurations (up to isomorphism) | status |
|---|---|---|
| 6 | $K_4^{(3)}=\{123,124,134,234\}$ | **dead** (Prop K4; also PT) |
| 5 | none: the 4th set would put a pair in three sets | impossible (Proved) |
| 4, paw | $C_1=\{123,124,134,245\}$ (unique: $S_4=P\cup\{5\}$, $P$ a once-covered pair of $B$) | **dead** (Prop C1) |
| 4, $C_4$ | $\{123,234,345,135\}$ (unique) | open |
| 3, star | $\{123,124,135,236\}$ (unique) | **dead** (Prop Star) |
| 3, path | $\{123,234,345,456\}$, $\{123,234,345,356\}$, $\{123,234,345,145\}$ | open |
| 3, triangle | $B$-triangle plus $S_4$ with $\lvert S_4\cap B\rvert\le1$: $S_4\cap B=\varnothing$, the apex, or a non-apex point | open |
| $\le2$ | many (includes the $3\times3$ grid, rows plus column, and the two-blocks example) | open |

For the open $C_4$ configuration the system is completely explicit (Prop P with nested directions absorbed):
$$\alpha_1=c_1+\psi_{12}(x_5,x_R)+\psi_{14}(x_4,x_R),\quad\alpha_2=c_2-\psi_{12}+\psi_{23}(x_1,x_R),$$
$$\alpha_3=c_3-\psi_{23}+\psi_{34}(x_2,x_R),\quad\alpha_4=c_4-\psi_{34}-\psi_{14},$$
with $R=\{6,7,8,9\}$. Each $a_j$ restricted to its 2-plane of directions (for example $(x_4,x_5)$ for $j=1$) must be one of:
- $0$;
- the singlet, or $\ket{00}-i\ket{11}$ (the two Bell states with magic support $v\ne v'$);
- one of four product states, depending on $\lvert x_R\rvert$: $\ket0\ket{+i},\ket{+i}\ket0,\ket1\ket+,\ket+\ket1$ for even $\lvert x_R\rvert$, and $\ket0\ket+,\ket+\ket0,\ket1\ket{+i},\ket{+i}\ket1$ for odd.

(Proved by solving $\sum(-1)^{x_4+x_5}\bar g\,s=0$ over the 2-qubit stabilizer states.) No piece is pure thin here: each has two thin directions. So PT does not apply, and killing $C_4$ needs the overlap-1 $\Gamma$'s. Those have rank $\le4$ in general, and $\le2$ when the neighbour's residual state has definite parity on $R$.

## Verdict

**Partly decided. Not refuted in full, and no solution found.**

1. **Exact reduction (Proved).** The ansatz is equivalent to the finite system of Prop P over $\mathbb Q(i)$: $\alpha_j=\bar g\,a_j=c_j+\sum_k\psi_{jk}$, with antisymmetric pair-functions $\psi_{jk}$ of 3–5 variables and every $a_j$ a 6-qubit stabilizer vector.
   - Magic-frame form: $\mathrm{GHZ}_9=\sum_j\iota_j(R^{\otimes7}A_j)$, $R=HT^\dagger$.
   - Phase-tiling form: modulus rigidity.
   - $\mathrm{cat}_9=T^{\otimes9}\ket E$ is fixed by the non-Pauli Clifford checks $M_aM_b$ for every pair $a,b$.
2. **Local lemmas (Proved).**
   - Lemma N: fat directions (overlap $\le1$) admit no stabilizer vector.
   - Lemma 2F: a thin direction forces $\ket{+i}\otimes(\text{even})$ or $\ket+\otimes(\text{odd})$.
   - The singlet trick shows sums of fat spaces do contain stabilizers, so single-piece arguments cannot finish.
3. **Contraction identity (Proved).** $g_{\bar S_j}=a_j+\sum_k\Gamma_{jk}$, so $6\le1+\sum_k\operatorname{rank}\Gamma_{jk}$. For overlap-2 neighbours, $\operatorname{rank}\Gamma_{jk}\le2$, and it is $1$ for pure-thin neighbours. This gives Criterion PT.
4. **Dead configurations (Proved):** $K_4^{(3)}$, the paw $C_1$, the star. $t=5$ is impossible. **Open:** $C_4=\{123,234,345,135\}$, three paths, three triangles, and all configurations with $\le2$ shared pairs.
5. **Confidence.** Reductions and lemmas: 88% (all hand-checked once, the $\Gamma$ formula twice). Kills of $K_4$, $C_1$, star: 85%. That the ansatz has a solution in some open configuration: 10%. My reason: every configuration where thin structure is rich died, and the sparse ones must fight Lemma N using only singlet-type escapes.

**Next steps / next-most-plausible shape.**
- Inside the ansatz, the least constrained survivors are the $t\le1$ configurations, e.g. rows plus one column of the $3\times3$ grid. There every direction is fat, and only singlet-type local solutions exist. The cheapest next kill is $C_4$, via the overlap-1 $\Gamma$: it suffices to show $\operatorname{rank}\Gamma_{13}\le2$, since $1+2+2+\operatorname{rank}\Gamma_{13}<6$ would follow. A one-line computation, if computation is ever allowed: enumerate $C_4$ and the paths with the plane classification of Entry 6.
- Outside the ansatz, the next shape is **four rank-2 pieces $\psi_j\in M_{S_j}=\mathrm{Im}\,L_{S_j}$ with $L_{S_j}^{-1}\psi_j$ non-stabilizer**, i.e. rank-2 vectors fixed by the checks $M_aM_b$ on $S_j$ that are not glues of a single stabilizer. A close second is the same ansatz with $\mathrm{cat}_3$-glue pieces on four 2-sets ($h_2=i^{x_ax_b}$). That one has no fat directions at all, so Lemma N never bites, but PT-type contractions ($g_7\cong\mathrm{cat}_8$, rank 6) apply verbatim.
