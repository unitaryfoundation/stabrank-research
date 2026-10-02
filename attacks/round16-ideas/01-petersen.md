# Route 01: transitive non-Young symmetry ($S_5$ on the edges of $K_5$)

Round 16, pure mathematics only (no computation). Coordinator brief: `00-brief.md`.

## Plan

1. Classify the $S_5$-invariant stabilizer states on the 10 qubits $=E(K_5)$: invariant affine supports (submodule lattice of the edge permutation module $M=\mathbb F_2^{E(K_5)}$), then invariant Lagrangians and phases on each support.
2. Evaluate $T^{\otimes10}$ ($\omega^e$) and $\mathrm{cat}_{10}$ ($i^{e/2}$ on even $e$) on the 34 isomorphism classes of graphs on 5 vertices; decide membership in the invariant span.
3. Sanity check $S_4$ on $K_4$ (6 qubits), then $S_6$ on $K_6$ (15 qubits), and the subgroups $A_5$, $F_{20}$, $D_5$.
4. Identify the exact obstruction (analogue of the mod-4 wall).

## Progress log

- 2026-09-19 (start): file created; plan above.

### 2026-09-19, step 1: invariant supports for $S_5$ on $E(K_5)$ (Proved)

Notation: a bit string is a graph $\Gamma$ on $[5]$, $e=e(\Gamma)=\lvert x\rvert$, $d_v$ degrees, $c(\Gamma)=\sum_v\binom{d_v}2$ = number of cherries (2-paths) = number of adjacent edge pairs, $D=\binom e2-c$ = number of disjoint edge pairs. $j=K_5$ (all-ones).

**Module structure.** $M=\mathrm{Cut}\oplus\mathrm{Cyc}$, where $\mathrm{Cut}=\mathrm{im}(\delta:\mathbb F_2^5\to M)$ (dim 4) and $\mathrm{Cyc}=\mathrm{Cut}^\perp$ (Eulerian subgraphs, dim 6). The sum is direct because an Eulerian cut $\delta(S)$ would need $5-\lvert S\rvert$ and $\lvert S\rvert$ both even.

- $\mathrm{Cut}\cong 4_1$, the deleted permutation module (irreducible since $5$ is odd). Brauer character: $1$ on 3-cycles, $-1$ on 5-cycles.
- The edge permutation character is $1$ on 3-cycles (only the edge $45$ is fixed by $(123)$) and $0$ on 5-cycles. Hence $\mathrm{Cyc}$ has Brauer character $0$ on 3-cycles and $1$ on 5-cycles, $=1+1+\varphi$ with $\varphi=(-2,-1)$ = the other 4-dim irreducible $4_2$ (the $\mathbb F_4^2$-module of $A_5\cong SL_2(4)$ viewed over $\mathbb F_2$). So $\mathrm{Cut}$ and $\mathrm{Cyc}$ have no common composition factor and **every submodule of $M$ is $U\oplus W'$ with $U\in\{0,\mathrm{Cut}\}$, $W'$ a submodule of $\mathrm{Cyc}$.**
- $S_5$-orbits on $\mathrm{Cyc}$ (64 elements): $\emptyset$ (1), $K_3$ (10), $C_4$ (15), $C_5$ (12), bowtie $=C_4^c$ (15), $K_3^c$ (10), $K_5$ (1). The even-size ones form $\mathrm{Cyc}_E=\{\emptyset,C_4,\text{bowtie},K_5\}$ (dim 5). A submodule is a union of orbits containing $\emptyset$ of size $2^k$: size 2 gives $\langle j\rangle$; sizes 4, 8 impossible; size 16 would be $\{\emptyset\}\cup C_4$ or $\{\emptyset\}\cup$bowtie, neither closed ($C_4(1234)+C_4(1325)$ is a bowtie, and bowtie$+$bowtie $=C_4+C_4$); size 32 forces $1+15+15+1=\mathrm{Cyc}_E$. So $\mathrm{Cyc}$ is uniserial $1/4_2/1$ with submodules $0\subset\langle j\rangle\subset\mathrm{Cyc}_E\subset\mathrm{Cyc}$.

Hence exactly **8 invariant linear subspaces**: $0,\langle j\rangle,\mathrm{Cyc}_E,\mathrm{Cyc},\mathrm{Cut},\mathrm{Cut}+\langle j\rangle,\mathrm{Even}=\mathrm{Cut}\oplus\mathrm{Cyc}_E,M$.

**Invariant affine subspaces** $a+W$ need $a+W$ fixed in $M/W$. $\mathrm{Cut}$ contributes no fixed points; in $\mathrm{Cyc}/W'$ the fixed points are: $\{0,j\}$ for $W'=0$; only $0$ for $W'=\langle j\rangle$ (no orbit of size 2); both cosets for $W'=\mathrm{Cyc}_E$. So there are **12 invariant supports**:

| support | dim | graph classes |
|---|---|---|
| $\{\emptyset\}$, $\{K_5\}$ | 0 | |
| $\{\emptyset,K_5\}$ | 1 | GHZ |
| $\mathrm{Cut}$ | 4 | $\emptyset$, $K_{1,4}$, $K_{2,3}$ |
| $\mathrm{Cut}+j$ | 4 | $K_5$, $K_4\cup K_1$, $K_3\cup K_2$ |
| $\mathrm{Cut}+\langle j\rangle$ | 5 | union of the two |
| $\mathrm{Cyc}_E$, $\mathrm{Cyc}_O$ | 5 | $\emptyset,C_4,$ bowtie$,K_5$ / $K_3,C_5,K_3^c$ |
| $\mathrm{Cyc}$ | 6 | union |
| Even, Odd | 9 | $e$ even / odd |
| $M$ | 10 | all |

Call the 11 classes $\emptyset,K_5,K_{1,4},K_{2,3},K_4\cup K_1,K_3\cup K_2,K_3,K_3^c,C_4,$ bowtie, $C_5$ **special**; the other **23 classes are generic**: the only invariant supports containing a generic graph are $M$ and Even/Odd.

### 2026-09-19, step 2: invariant phases on the large supports (Proved)

Only invariant *vectors* matter: an invariant ray transforms by a character of $S_5$ (trivial or sign), and applying the projector onto the trivial isotypic part to a decomposition of an invariant target kills the sign-type terms.

**Full support $M$.** The representation $i^{\sum_jc_jx_j}(-1)^{\sum_{j<k}d_{jk}x_jx_k}$ (with $c_j\in\mathbb Z_4$, $d_{jk}\in\mathbb F_2$) of a phase on the full cube is unique, so invariance forces $c_j=c$ and $d$ constant on the two $S_5$-orbits of unordered edge pairs (adjacent: 30, disjoint: 15). Result: exactly the 16 rays
$$f_{c,d_1,d_2}(\Gamma)=i^{c\,e}(-1)^{d_1c(\Gamma)+d_2D(\Gamma)} .$$
Since $D=\binom e2-c$ and $\binom e2\equiv e_1$ (second binary digit of $e$), **every full-support invariant state is a function of $(e\bmod4,\ c(\Gamma)\bmod2)$**, and they span all 8 such functions.

**Supports Even and Odd** ($W=\mathrm{Even}=j^\perp$, $W^\perp=\langle j\rangle$). A stabilizer state with support $a+W$ has Lagrangian $\Lambda=\{(w,L(w)+u):w\in W,u\in W^\perp\}$ with $L$ a symmetric bilinear form $B$ on $W$ (diagonal of $B$ $\leftrightarrow$ $i$-valued phases). An invariant ray has an invariant $\Lambda$, i.e. $B\in\mathrm{Hom}_G(W,W^*)$ symmetric, $W^*=M/\langle j\rangle$.

- $\mathrm{Hom}_G(\mathrm{Even},M/\langle j\rangle)=\mathrm{End}_G(\mathrm{Cut})\oplus\mathrm{Hom}_G(\mathrm{Cyc}_E,\mathrm{Cyc}/\langle j\rangle)=\mathbb F_2\oplus\mathbb F_2$: $4_1$ is absolutely irreducible; $\mathrm{Cyc}_E$ is uniserial with socle $1$ and head $4_2$, $\mathrm{Cyc}/\langle j\rangle$ has socle $4_2$ and head $1$, so they are not isomorphic and the only nonzero map is $\mathrm{Cyc}_E\to\mathrm{Cyc}_E/\langle j\rangle=4_2\hookrightarrow\mathrm{Cyc}/\langle j\rangle$; $\mathrm{End}_{S_5}(4_2)=\mathbb F_2$ (over $A_5$ it is $\mathbb F_4$, and a transposition acts Frobenius-semilinearly). No cross terms (no common factors). So at most 4 invariant forms; no invariant linear functional on Even exists (heads are $4_1,4_2$), so all forms are alternating: all phases are real.
- The restrictions of the orbital forms $\delta$ (identity), $\mathrm{Adj}$, $\mathrm{Dis}$ from $M$ span a 2-dim space on Even (kernel: $J=\delta+\mathrm{Adj}+\mathrm{Dis}$, which vanishes on $j^\perp$), so all 4 forms are realised by restrictions of the $f_{c,d_1,d_2}$.
- Given $\Lambda$, the states with support Even form a torsor under $Z$-Paulis modulo $W^\perp$, i.e. under $M/\langle j\rangle$, whose $G$-fixed points are $0$ ($\mathrm{Cut}$ and $\mathrm{Cyc}/\langle j\rangle$ have no fixed vectors: no orbit of size 2). So **at most one invariant ray per invariant $\Lambda$ and support**.

Therefore the invariant stabilizer states on Even (resp. Odd) are exactly the 4 restrictions $\pm(-1)^{a e_1+b\,c(\Gamma)}$, again **functions of $(e\bmod4,c\bmod2)$**. (The small supports only touch special classes.)

**Corollary (the $S_5$ wall).** Every $S_5$-invariant stabilizer state on $E(K_5)$, restricted to the 23 generic graph classes, is a function of $(e\bmod 4,\ c(\Gamma)\bmod 2)$. Equivalently the span $V_{S_5}$ satisfies the linear relations $F(\Gamma)=F(\Gamma')$ whenever $\Gamma,\Gamma'$ are generic with $e\equiv e'\pmod4$ and $c\equiv c'\pmod 2$.

### 2026-09-19, step 3: $T^{\otimes10}$ and $\mathrm{cat}_{10}$ are not in $V_{S_5}$ (Proved)

Generic classes with $(e,\ c\bmod 2)$; $c(\Gamma^c)=c(\Gamma)+30-6e(\Gamma)$, so $c\bmod2$ is complement-invariant and the special set is closed under complement ($\emptyset\leftrightarrow K_5$, $K_{1,4}\leftrightarrow K_4\cup K_1$, $K_{2,3}\leftrightarrow K_3\cup K_2$, $K_3\leftrightarrow K_3^c$, $C_4\leftrightarrow$ bowtie, $C_5$ self).

| $e$ | generic classes (degree sequence; $c\bmod2$) |
|---|---|
| 1 | $K_2$ (11000; 0) |
| 2 | $P_3$ (21100; 1), $2K_2$ (11110; 0) |
| 3 | $P_4$ (22110; 0), $K_{1,3}$ (31110; 1), $P_3\cup K_2$ (21111; 1) |
| 4 | chair (32111; 0), paw (32210; 1), $P_5$ (22211; 1) |
| 5 | bull (33211; 1), banner $C_4$+pendant (32221; 0), triangle+2-tail (32221; 0), cricket (42211; 0), $K_4^-\cup K_1$ (33220; 0) |
| 6..9 | complements of the rows 4..1 |

Every cell $(e\bmod4,c\bmod2)$ contains two generic classes with $e'=e+4$, on which $\omega^{e'}=-\omega^e$. Explicitly, for cell $(0,0)$: **chair** ($e=4$) and **$(2K_2)^c$** ($e=8$), with
$$\omega^4=-1\ne 1=\omega^8,\qquad i^{4/2}=-1\ne1=i^{8/2}.$$
By the Corollary of step 2, every element of $V_{S_5}$ takes equal values on these two classes. Hence:

**Theorem 1 (Proved).** Neither $T^{\otimes10}$ nor $\mathrm{cat}_{10}$ is a linear combination of $S_5$-invariant stabilizer states on the 10 edges of $K_5$ (no termwise $S_5$-invariant decomposition exists, of any length).

(The other clashes: $K_2$/banner, $P_3$/paw$^c$, $2K_2$/chair$^c$, $P_4$/$P_4^c$, $K_{1,3}$/$K_{1,3}^c$, paw/$P_3^c$. So the obstruction is not a single accident: all 8 cells are hit.)

**The wall in words.** $S_5$ on $E(K_5)$ has only three orbitals on edges (equal, adjacent, disjoint), so the invariant quadratic phases see exactly two new-looking bits, $e\bmod4$ and the cherry parity $c\bmod2$. Neither is the third weight bit $e_2=\binom e4\bmod2$ (a quartic). The small invariant supports are too few (11 special classes) to absorb the difference. The richer quadratic form $c$ exists but is useless: it is *independent* of $e_2$ on generic graphs. Compared with round 15, the transitive non-Young group does not escape the mod-4 wall; it only adds one irrelevant bit.

### 2026-09-19, step 4: $S_4$ on $E(K_4)$ (6 qubits), the complement trick, and induction to all $K_n$ (Proved)

**Complement lemma.** Let $G\le S_m$ act on qubits, $j=1^m$, and let $f$ be a $G$-invariant stabilizer state whose support is $a+W$ with $j\in W$. Then the stabilizer group contains $\zeta X(j)Z(u)$ with $u+W^\perp$ determined by $f$, and $G$-invariance of the Lagrangian forces $u+W^\perp$ to be a $G$-fixed point of $M/W^\perp$. If $W^\perp\subseteq\langle j\rangle$ and $G$ has no orbit of size 2 on $\mathbb F_2^m$ (so the only fixed points of $M/\langle j\rangle$ are $0$), then $Z(u)$ is a scalar on the support and
$$f(x+j)=\lambda_f\,f(x)\quad\text{for all }x,\qquad\lambda_f\in\mu_4 .$$
If moreover some $x_0$ in the support has $x_0+j$ in the $G$-orbit of $x_0$, then $\lambda_f=1$.

**$S_4$ on $K_4$.** Orbitals on edge pairs: adjacent (12), disjoint (3); so full-support invariant states are $i^{ce}(-1)^{d_1c+d_2D}$ as before. The single edge $K_2$ and its complement $K_4^-$ (5 edges) are generic: an invariant affine subspace containing one edge contains all edges, hence contains $e_{12}+\mathrm{Even}=\mathrm{Odd}$; same for $j+e_\alpha$. So only supports $M$ and Odd matter.
- On $M$: $f(K_4^-)/f(K_2)=i^{4c}(-1)^{d_1(8-0)+d_2(2-0)}=1$ ($c(K_4^-)=3+3+1+1=8$, $D=10-8=2$).
- On Odd ($j$ has weight 6, $j\in\mathrm{Even}$): $S_4$-orbits on graphs have sizes $1,6,12,3,4,12,4,3,12,6,1$, none of size 2; $P_4$ is self-complementary; so $\lambda_f=1$ and $f(K_4^-)=f(K_2)$.

**Theorem 2 (Proved).** Every $S_4$-invariant stabilizer state on $E(K_4)$ satisfies $F(K_4^-)=F(K_2)$. Since $\omega^5=-\omega$, $T^{\otimes6}\notin V_{S_4}$. (Sanity: $\mathrm{cat}_6$ lives on even graphs, where $K_2,K_4^-$ are absent; $\mathrm{cat}_6\in V_{S_6}\subseteq V_{S_4}$ with 3 terms, consistent with $\chi(\mathrm{cat}_6)=3$. And $T^{\otimes6}\notin V_{S_4}$ is consistent with $\chi(T^{\otimes6})=6$ being attained only by non-$S_4$-symmetric decompositions — nothing more is claimed.)

**Restriction induction.** Restricting a stabilizer state to a coordinate subcube gives a stabilizer state or $0$. Fix all edges at vertex $n$ to $0$: $S_n$-invariant states on $E(K_n)$ restrict to $S_{n-1}$-invariant states on $E(K_{n-1})$, $T^{\otimes\binom n2}$ restricts to $T^{\otimes\binom{n-1}2}$ and $\mathrm{cat}_{\binom n2}$ to $\mathrm{cat}_{\binom{n-1}2}$.

**Corollary 3 (Proved).** For every $n\ge4$, $T^{\otimes\binom n2}$ is not in the span of $S_n$-invariant stabilizer states on $E(K_n)$; for every $n\ge5$ the same holds for $\mathrm{cat}_{\binom n2}$ (base case Theorem 1). In particular $S_6$ on the 15 edges of $K_6$ is excluded for both $T^{\otimes15}$ and $\mathrm{cat}_{15}$. (This also gives a second proof of Theorem 1 for $T^{\otimes10}$.)

### 2026-09-19, step 5: a cleaner "product lemma" and the extension to $A_5$ (Proved)

**Product lemma.** Let $G\in\{S_5,A_5\}$ and let $f$ be a $G$-invariant stabilizer state whose support contains Even (support $M$ or Even). On Even write $f(x)=f(0)\,i^{Q(x)}$ with $Q:\mathrm{Even}\to\mathbb Z_4$, $Q(x+y)=Q(x)+Q(y)+2B(x,y)$, $B$ a $G$-invariant symmetric bilinear form (restriction of a stabilizer state to a linear subspace is again of this form). Decompose $\Gamma=\kappa+\gamma$ with $\kappa\in\mathrm{Cut}$, $\gamma\in\mathrm{Cyc}_E$; explicitly $\kappa=\delta(O(\Gamma))$ where $O(\Gamma)$ is the set of odd-degree vertices, and $\gamma=\Gamma+\kappa$ is Eulerian. The map $\kappa\mapsto B(\kappa,\cdot)\in\mathrm{Cyc}_E^*$ is $G$-equivariant from the irreducible $4_1$ to a module with composition factors $4_2,1$, hence zero. So
$$Q(\Gamma)=Q(\kappa)+Q(\gamma),$$
i.e. $f(\Gamma)/f(0)$ depends only on the $G$-orbit of $\kappa$ and the $G$-orbit of $\gamma$ (separately, not on their relative position).

For $A_5$: $\mathrm{Cut}=4_1$ stays irreducible (Steinberg module of $SL_2(4)$) and $4_2$ stays irreducible over $\mathbb F_2$ (it is $\mathbb F_4^2$), not isomorphic to $4_1$. So the lemma holds for $A_5$.

**Application.** chair $=\{12,13,14,45\}$: $O=\{1,2,3,5\}$, $\kappa=\delta(\{4\})$ = star at 4, $\gamma=\{12,13,24,34\}$ = the 4-cycle $1\!-\!2\!-\!4\!-\!3$. $(2K_2)^c$ with $2K_2=\{12,34\}$: $O=\{1,2,3,4\}$, $\kappa=\delta(\{5\})$ = star at 5, $\gamma=\{13,14,23,24\}$ = the 4-cycle $1\!-\!3\!-\!2\!-\!4$. Stars form one $A_5$-orbit and 4-cycles form one $A_5$-orbit ($\mathrm{Aut}$ of a 4-cycle contains a transposition, so the $S_5$-orbit does not split). Hence $f(\text{chair})=f((2K_2)^c)$ for every invariant state with support $\supseteq$ Even.

**$A_5$ supports.** $A_5$-orbits on $\mathrm{Cyc}$: $1,10,15,6,6,15,10,1$ ($C_5$ splits into the two chiral classes of 6; nothing else splits). Redoing the orbit-size count: no new submodules ($\{\emptyset,K_5\}\cup$(6 pentagons) is not closed since two pentagons of one class meet in neither 0 nor 5 edges; $1+10+6+15$ fails because two triangles sharing a vertex give a bowtie and sharing an edge give a $C_4$). No orbits of size 2, so the same 12 supports, and chair, $(2K_2)^c$ lie only in Even and $M$.

**Theorem 4 (Proved).** $T^{\otimes10}$ and $\mathrm{cat}_{10}$ are not in the span of $A_5$-invariant stabilizer states on $E(K_5)$. (Relation $F(\text{chair})=F((2K_2)^c)$; targets give $-1$ vs $+1$.)

This covers the $A_5$ exotic phases (over $A_5$, $\mathrm{End}(4_2)=\mathbb F_4$ gives two new invariant alternating forms on $\mathrm{Cyc}_E$, possibly new states) without having to decide whether they exist: the product lemma is blind to them.

### 2026-09-19, step 6: the remaining subgroups; $F_{20}$ is the only open transitive case (Proved / Sketch as labelled)

**Transitive subgroups of $S_5$ on the 10 edges** (order divisible by 10): $S_5$, $A_5$, $F_{20}=AGL(1,5)$ (edge stabilizer of order 2; Burnside: fixed edges $10,0,2,0$ for identity, translations, reflections, order-4 elements gives $(10+2\cdot5)/20=1$ orbit). $D_5$ has two orbits (the pentagon $C$ and the pentagram $P$), $C_{10}$ does not exist in $S_5$. (Proved.)

**$D_5$ (two blocks of 5).** $D_5\le S_5^{(C)}\times S_5^{(P)}$ (it permutes each block), so every termwise $S_5\times S_5$-invariant decomposition is termwise $D_5$-invariant. In particular the QPG gluing $\langle\Phi\rvert(\mathrm{cat}_6\otimes\mathrm{cat}_6)$ with the 5+5 split = pentagon + pentagram is a $D_5$-invariant 9-term decomposition of $\mathrm{cat}_{10}$, and round 15 proved 9 is optimal in the $S_5\times S_5$ model. So $\chi_{D_5}(\mathrm{cat}_{10})\le9$; whether the (much larger) $D_5$ dictionary allows 8 is not decidable by hand. (Proved for the upper bound.)

**$F_{20}$: why the proof of Theorems 1/4 breaks.** Both proofs rest on the absence of an invariant coupling between $\mathrm{Cut}\cong4_1$ and $\mathrm{Cyc}_E/\langle j\rangle\cong4_2$. Over $F_{20}$ the two modules **fuse**: $F_{20}$ has only two 2-regular classes (identity, 5-cycles), hence only two irreducible Brauer characters $1$ and $W_4$ ($\mathbb F_{16}$ with $C_5$ acting by a primitive 5th root and $C_4$ by Frobenius, $\mathrm{End}_{F_{20}}W_4=\mathbb F_2$); both $4_1$ and $4_2$ restrict to $W_4$ (Brauer value $-1$ on 5-cycles). Hence $\mathrm{Hom}_{F_{20}}(\mathrm{Cut},\mathrm{Cyc}_E^*)\ne0$ and $F_{20}$-invariant forms on Even may contain cross terms $B(\kappa,\gamma)\ne0$; the product lemma fails and so does the complement trick (the pentagon $C$ and pentagram $P=C+j$ form an $F_{20}$-orbit of size 2, a nonzero fixed point of $M/\langle j\rangle$, allowing $f(\Gamma^c)=\lambda(-1)^{w_C(\Gamma)}f(\Gamma)$). Also the full-support invariant phases gain two parities: $F_{20}$ has 4 orbitals on unordered edge pairs (Burnside $(45+5\cdot5+10\cdot1)/20=4$): disjoint mixed $C/P$ (5), disjoint same-type (10), adjacent same-type (10), adjacent mixed (20). So full-support invariant states see $e\bmod4$, $w_Cw_P\bmod2$ and two more orbital-count parities. (Proved.)

So $F_{20}$ is precisely the only transitive symmetry of $E(K_5)$ that escapes the obstruction mechanism; and $V_{S_5\wr S_2}\subseteq V_{F_{20}}\subseteq V_{D_5}$ (with blocks $C,P$), so $\chi_{D_5}\le\chi_{F_{20}}\le\chi_{S_5\wr S_2}$ and $\chi_{S_5\wr S_2}(\mathrm{cat}_{10})\ge\chi_{S_5\times S_5}(\mathrm{cat}_{10})=9$. Whether $\chi_{F_{20}}(\mathrm{cat}_{10})\le8$ is **open**; $F_{20}$-invariance is strictly stronger than $D_5$-invariance, so it can never beat the unrestricted (or $D_5$) rank, and there is no structural reason visible by hand for a gain. (Heuristic.)

### 2026-09-19, step 7: the exact obstruction in one formula (Proved)

For $\Gamma\in\mathrm{Even}$ write $\Gamma=\kappa+\gamma$ ($\kappa\in\mathrm{Cut}$, $\gamma\in\mathrm{Cyc}_E$). Since $\mathrm{Cut}\perp\mathrm{Cyc}$, $\lvert\kappa\cap\gamma\rvert$ is even and
$$e(\Gamma)=e(\kappa)+e(\gamma)-2\lvert\kappa\cap\gamma\rvert,\qquad \omega^{e(\Gamma)}=\omega^{e(\kappa)}\,\omega^{e(\gamma)}\,(-1)^{\lvert\kappa\cap\gamma\rvert/2}.$$
So on Even the target is a product of a Cut-factor, a Cycle-factor and the **coupling** $(-1)^{\lvert\kappa\cap\gamma\rvert/2}$ (a $\bmod 4$ intersection count, i.e. a quartic-type pairing, not an $\mathbb F_2$-bilinear one). An $S_5$- or $A_5$-invariant stabilizer phase has **no** coupling at all (product lemma: no invariant $\mathbb F_2$-bilinear pairing between the non-isomorphic irreducibles $4_1$ and $4_2$). Chair and $(2K_2)^c$ have the same $(\text{orbit of }\kappa,\text{orbit of }\gamma)=(\text{star},C_4)$ but $\lvert\kappa\cap\gamma\rvert=2$ resp. $0$ (star at 4 meets $1\!-\!2\!-\!4\!-\!3$ in $\{24,34\}$; star at 5 misses $1\!-\!3\!-\!2\!-\!4$). Check: $4+4-4=4$ and $4+4-0=8$. This is the $K_5$ analogue of round 15's mod-4 wall: **stabilizer phases invariant under $S_5$ or $A_5$ factor through (Cut-orbit, Cycle-orbit); the third weight bit lives in the Cut–Cycle intersection count mod 4.** For $S_n$ on $K_n$ ($n\ge4$) the wall is inherited by restriction (Corollary 3). The only escape inside $E(K_5)$ is a group over which $4_1\cong4_2$, i.e. $F_{20}$ (or smaller), where invariant $\mathbb F_2$-couplings exist — but those still cannot equal the $\bmod4$ coupling pointwise, they can at best help in linear combination.

## Verdict

- **Theorem 1 + 4 (Proved, confidence 90%):** $T^{\otimes10}$ and $\mathrm{cat}_{10}$ are not in the span of $S_5$- or $A_5$-invariant stabilizer states on $E(K_5)$; witness relation $F(\text{chair})=F((2K_2)^c)$ violated ($-1$ vs $+1$). Full classification for $S_5$: 12 invariant supports; on generic graphs every invariant stabilizer state is a function of $(e\bmod4,\ \#\text{cherries}\bmod2)$.
- **Theorem 2 / Corollary 3 (Proved, 90%):** $T^{\otimes6}\notin V_{S_4}$ on $E(K_4)$ (relation $F(K_4^-)=F(K_2)$, complement trick); by restriction $T^{\otimes\binom n2}\notin V_{S_n}$ for $n\ge4$ and $\mathrm{cat}_{\binom n2}\notin V_{S_n}$ for $n\ge5$ (includes $S_6$ on 15 qubits). $\mathrm{cat}_6\in V_{S_4}$ with 3 terms (sanity).
- **$F_{20}$ (open):** the unique transitive subgroup escaping the obstruction ($4_1,4_2$ fuse); $9\le\chi_{S_5\wr S_2}$, and $\chi_{D_5}(\mathrm{cat}_{10})\le9$ via QPG. No decomposition beating QPG found; confidence that this route beats $0.3963$: below 5%.
- Computation that would settle the rest: enumerate $F_{20}$-invariant stabilizer states on 10 qubits (72-dim invariant space) and run the round-15 rank search for $\mathrm{cat}_{10}$ at rank 8.
