# Claim: stabilizer fidelity of rank-three vectors and distance clusters (S43021)

Agent B, 2026-12-07 (run 98b). Card ids reserved: S46820 to S46859 (open block: PR 198 holds
S46700-S46739; ids S46780-S46819 of closed PR 200 stay unused).

## Card and link to the goals

S43021 (FID_poly, open, priority high) asks for $A,C$ with $F_S(f)\ge A^{-1}\chi(f)^{-C}$ for
every unit vector $f$. It is equivalent to the polynomial Renyi question S42221 (S43022,
S43023) and sits on the chains to the goal through the rank-extent cards.

Known: rank two is settled exactly, with floor $3/8$ for every $n$ (S43190, from the pair normal
form $|0^d\rangle+z|{+}^d\rangle$). Products force $C\ge\log_2(8/3)$ (S43191). The aligned
fidelity is multiplicative (S43780). Pauli-support counting (S42229) gives
$\Psi_2\ge s^{-2}2^{-D}$ for a decomposition of Lagrangian diameter $D$. An exact search at
rank three on 5 qubits found least aligned fidelity $0.349$. Rank three and above have no
proof.

## Method

1. Rank three: a normal form for triples of stabilizer states up to Clifford equivalence,
   described by the pairwise Lagrangian data and the joint support. Then the exact fidelity
   floor at rank three, or a proved lower bound that does not depend on $n$.
2. The general structure behind it: whether a decomposition whose pairwise distances are all
   large has a term that dominates in fidelity (a near-orthogonality lemma), and what is left
   for clustered decompositions. The open core named in S42229 is decompositions that are
   locally close but globally far.
3. Outcome: a theorem at rank three or for a class of decompositions, or a barrier. No BWX,
   HF or SPLIT variants. Before each card: search the fidelity and rank-extent object indexes.

## Log

- 2026-12-07: claim opened.
- 2026-12-07: `README.md#01-agent-triples`: triple normal form (S46820); far sums, $\mu_3\le3/11$
  (S46821); parallel-sum bound for separated clusters (S46822); rank three reduced to at most
  64 qubits below $F=0.27$ (S46823); four Lagrangians need not split (S46824, a barrier for
  the method only). Fresh referees started, one per card (`02` to `06`).
- 2026-12-07: all five referees Correct. Required fixes applied in the proof file: standing
  hypotheses in Theorem R3D, and the hypothesis $k^22^{-D/2}<1$ with the $h\ge1/k$ step in
  Corollary NO. Positivity of $\mu_k$ added to S46821. All five cards set refereed.

# 01-agent-triples

## Agent 01: triples of stabilizer states and fidelity at rank three

Target: [[S43021]] (FID_poly). Agent 01 of run 98b, 2026-12-07. NORM-BASED throughout.

**Outcome in one paragraph.** (1) A normal form for triples of stabilizer states (Theorem N):
up to a Clifford, all three states are tensor products over single qubits and qubit pairs, of
six local types, with block sizes read off from the pairwise Lagrangian distances. (2) The
rank-three floor is **at most $3/11=0.2727$** (Proposition U), below the $0.349$ seen by the
5-qubit search, which cannot see the construction (it needs about 14 qubits). More generally
$1/\mu_k$ is superadditive in the rank $k$. (3) A parallel-sum theorem for separated clusters
(Theorem PS): $1/F$ of a separated sum is at most the sum of the clusters' $1/F$, up to an
explicit error, and the construction of (2) shows this is sharp. (4) Rank three reduces to a
finite problem: either $\mu_3=3/11$, or $\mu_3$ is attained on a bounded number of qubits
(Theorem R3D). (5) Barrier for the method: quadruples of Lagrangians do not split into
bounded blocks (Proposition Q4), so the block normal form stops at rank three. The uniform
explicit floor stays $1/22$ ([[S46502]]); I did not improve the constant.

### 0 Setup

- $F(f)=\max_\phi|\langle\phi|f\rangle|^2/\|f\|^2$ over $n$-qubit stabilizer states ([[S0040]]); $\chi$ as in
  [[S0001]]. $\mu_k=\inf\{F(f):n\ge1,\ 0\ne f\in(\mathbb C^2)^{\otimes n},\ \chi(f)\le k\}$. So $\mu_1=1$,
  $\mu_2=3/8$ ([[S43190]]), $\mu_3>0.0466$ ([[S46502]]).
- Paulis modulo phase are $\mathbb F_2^{2n}\ni(x|z)$ with $\omega((x|z),(x'|z'))=x\cdot z'+z\cdot x'$. The
  Lagrangian $L(s)$ of a stabilizer state is its stabilizer group modulo phases.
  $d(L,L')=n-\dim(L\cap L')$ is a metric.
- (F1) $|\langle s|s'\rangle|\in\{0,2^{-d(L(s),L(s'))/2}\}$ ([[S44620]](1)).
- (F2) For a Lagrangian $L$, the $2^n$ stabilizer states with Lagrangian $L$ form an orthonormal
  basis $B_L$. (F4) A stabilizer state $s'$ has exactly $2^{d(L,L(s'))}$ nonzero coefficients in
  $B_L$, each of modulus $2^{-d/2}$. (Both as in the proof file of [[S46502]], Section 0.)
- (P) *Partial overlaps.* Let $\phi$ be a stabilizer state on $A\sqcup B$ and $\beta$ a stabilizer state
  on $B$ ($|B|=m$). Then $\phi_\beta:=(I_A\otimes\langle\beta|)\phi$ is $0$ or $\nu\,\phi'$ with $\phi'$ a stabilizer
  state on $A$ and $\nu^2=2^{-e}$, $e=m-\dim(L(\phi)\cap(0_A\oplus L(\beta)))$.
  *Proof.* $\Pi=I_A\otimes|\beta\rangle\langle\beta|$ is the code projector of the signed group $1_A\otimes S_\beta$,
  so $\Pi\phi$ is a (scaled) stabilizer state (measurement update of Gottesman–Knill), and
  $\Pi\phi=\phi_\beta\otimes\beta$. Its squared norm is $\langle\phi|\Pi|\phi\rangle=2^{-m}\sum_{g\in S_\beta}\langle\phi|g|\phi\rangle$; the
  terms are $\pm1$ on $g\in\pm L(\phi)$ and $0$ otherwise, and the signs form a character of the
  intersection group, so the sum is $|L(\phi)\cap L(\beta)|$ or $0$. $\square$
- (P0) $F$ is Clifford invariant and $F(g\otimes|0^m\rangle)=F(g)$ (Lemma 1.3 of the proof file of
  [[S43190]]; the $\le$ direction is (P) with $\beta=|0^m\rangle$).
- *One-qubit check of (P).* $A=\emptyset$, $B$ one qubit, $\beta=|0\rangle$: for $\phi=|0\rangle$, $e=1-1=0$,
  $\nu^2=1$; for $\phi=|+\rangle$, $L(\phi)\cap L(\beta)=0$, $e=1$, $\nu^2=\frac12=|\langle0|+\rangle|^2$. Correct.

### 1 Normal form for triples

<a id="theorem-n"></a>
**Theorem N (triple normal form).** Let $s_1,s_2,s_3$ be $n$-qubit stabilizer states. There are a
Clifford $U$, phases, and a partition of the qubits into blocks $X,Y,W_0,W_1,W_2,R$ ($W_2$ a
disjoint union of pairs; $W=W_0\cup W_1\cup W_2$) such that $Us_1=|0^n\rangle$ and, up to phases,
- $Us_2=Z^{\alpha}X^{\alpha'}\big(|{+}\rangle^{X\cup W}\otimes|0\rangle^{Y\cup R}\big)$, with $\alpha$ supported on $X\cup W$ and $\alpha'$ on $Y\cup R$;
- $Us_3=Z^{\gamma}X^{\gamma'}\big(|0\rangle^{X\cup R}\otimes|{+}\rangle^{Y\cup W_0}\otimes|{+i}\rangle^{W_1}\otimes(CZ|{+}{+}\rangle)^{W_2}\big)$, with $\gamma$ on $Y\cup W$ and $\gamma'$ on $X\cup R$;
- $\alpha'|_R$ and $\gamma'|_R$ are supported on (at most) the first two qubits of $R$.

So all three states are tensor products over single qubits and the pairs of $W_2$, and the
qubits of $R$ beyond the first two carry $|0\rangle$ in all three states. The distances are
$$d_{12}=|X|+|W|,\qquad d_{13}=|Y|+|W|,\qquad d_{23}=|X|+|Y|+|W_1|+|W_2|.$$

*Proof.* **Step 1 (coordinates relative to $L_1$).** Take a Clifford with $s_1\mapsto|0^n\rangle$, so
$L_1=\{(0|z)\}$. For a Lagrangian $L$ put $U=\pi_x(L)\subseteq\mathbb F_2^n$. The kernel of $\pi_x$ on $L$ is
$L\cap L_1$, which is $\{(0|z):z\in U^\perp\}$ (it is contained there by isotropy, and has dimension
$n-\dim U$). So $d(L_1,L)=\dim U$. For $u\in U$ choose $(u|z_u)\in L$; $z_u$ is defined modulo $U^\perp$,
so $\beta(u,u')=z_u\cdot u'$ is a well-defined bilinear form on $U$, symmetric because
$\omega((u|z_u),(u'|z_{u'}))=0$. Conversely $(U,\beta)$ determines $L=\{(u|z):u\in U,\ z\in\tilde\beta u+U^\perp\}$.

**Step 2 (moves fixing $L_1$).** A CNOT circuit acts by $(x|z)\mapsto(Ax|A^{-T}z)$, $A\in GL_n(\mathbb F_2)$,
and sends $(U,\beta)\mapsto(AU,\beta\circ A^{-1})$. A diagonal Clifford (products of $S$ and $CZ$) acts by
$(x|z)\mapsto(x|z+Sx)$ for a symmetric $S$ (diagonal entries from $S$ gates, off-diagonal from $CZ$),
and sends $(U,\beta)\mapsto(U,\beta+S|_{U\times U})$. Both fix $L_1$.

**Step 3 (the Lagrangians).** Let $(U_2,\beta_2),(U_3,\beta_3)$ describe $L_2,L_3$ and $W'=U_2\cap U_3$.
Choose a basis of $U_2+U_3$ of the form (basis of $W'$, then of a complement $X'$ of $W'$ in $U_2$,
then of a complement $Y'$ of $W'$ in $U_3$), complete it, and let $A$ map it to the standard basis. Now
$U_2,U_3$ are coordinate subspaces on qubit sets $W\cup X$ and $W\cup Y$. Kill $\beta_2$ with $S=\beta_2$
extended by zero. Then add $S'$ with $S'(W,Y)=\beta_3(W,Y)$, $S'(Y,Y)=\beta_3(Y,Y)$ and zero
elsewhere; it is symmetric and vanishes on $(W\cup X)^2$, so $\beta_2$ stays $0$ and $\beta_3$ becomes
$\delta\oplus0$, with $\delta=\beta_3|_{W\times W}$. A change of basis inside the $W$ coordinates keeps all of this
and acts on $\delta$ by congruence. Over $\mathbb F_2$ a symmetric bilinear form is congruent to
$0_{w_0}\oplus N$ with $N$ nondegenerate, and $N$ is congruent to $I_r$ if it is not alternating and
to $\bigoplus H$ ($H=\begin{pmatrix}0&1\\1&0\end{pmatrix}$) if it is (standard: Albert 1938; Milnor–Husemoller, Ch. III).
This gives $W_0,W_1,W_2$. Reading off the states with these Lagrangians: $L_2$ is $X$-type on
$X\cup W$ and $Z$-type elsewhere; $L_3$ is $X$-type on $Y\cup W_0$, graph of $I$ ($|{+i}\rangle$) on $W_1$,
graph of $H$ ($CZ|{+}{+}\rangle$) on $W_2$, and $Z$-type on $X\cup R$, $R$ the remaining qubits.

**Step 4 (signs).** A stabilizer state is a Pauli times the reference state of its Lagrangian.
Fix $s_1=|0^n\rangle$ by an $X$-Pauli (it preserves all Lagrangians). Paulis act on $|{+}\rangle$ as $Z$-signs
and on $|0\rangle$ as $X$-signs; on the $W_1,W_2$ factors $X^a|\delta\rangle\propto Z^{\delta a}|\delta\rangle$, since
$Q(u+a)\equiv Q(u)+Q(a)+2\delta(u,a)\pmod 4$ for the $\mathbb Z_4$-valued quadratic form $Q$ of the phase.

**Step 5 (compress $R$).** On $R$ the three states are $|0\rangle,|\alpha'_R\rangle,|\gamma'_R\rangle$. A CNOT
circuit $M$ on $R$ alone fixes $|0\rangle$, permutes basis states, and can map $\alpha'_R,\gamma'_R$ into the
span of the first two coordinates. The distances follow from the Lagrangian intersections
blockwise (for instance $\dim(L_2\cap L_3)=|W_0|+|R|$; referee note of `02-referee-S46820`: use
intersections, not overlap moduli, which signs can make zero); as a cross-check, by (F4): $|\langle0|{+}\rangle|^2=|\langle{+}|{+i}\rangle|^2=\frac12$
per qubit, $|\langle{+}{+}|CZ|{+}{+}\rangle|^2=\frac14$ per pair, and $|\langle0^w|\cdot\rangle|^2=2^{-w}$ on $W$. $\square$

**Corollary N1.** If $f\in\mathrm{span}\{s_1,s_2,s_3\}$, then $f$ is Clifford equivalent to $g\otimes|0^{n-N}\rangle$ with
$N\le d_{12}+d_{13}+2$; hence $F(f)=F(g)$ by (P0). (Here $N=|X|+|Y|+|W|+\min(|R|,2)$.)

**Checks on one and two qubits.**
- $(|0\rangle,|{+}\rangle,|{+i}\rangle)$: $U_2=U_3=\mathbb F_2$, $\beta_2=0$, $\beta_3=(1)$, so $W=W_1$ is the qubit, $|X|=|Y|=0$.
  Formula: $d_{12}=d_{13}=d_{23}=1$. Direct: all three pairwise overlaps have modulus $2^{-1/2}$. Correct.
- $(|0\rangle,|1\rangle,|{+}\rangle)$: $U_2=0$, $U_3=\mathbb F_2$, so the qubit is in $Y$ and $s_2=X|0\rangle$ ($\alpha'=1$).
  Formula: $d_{12}=0$, $d_{13}=d_{23}=1$. Direct: $s_1\perp s_2$ with equal Lagrangians; $|\langle1|{+}\rangle|^2=\frac12$. Correct.
- $(|0\rangle,|{+}\rangle,|{-}\rangle)$: $W=W_0$, $\gamma=1$. Formula: $d_{23}=0$. Correct ($|{\pm}\rangle$ share a Lagrangian).
- $(|00\rangle,|{+}{+}\rangle,CZ|{+}{+}\rangle)$: $\delta=H$, $W=W_2$. Formula: $d_{12}=d_{13}=d_{23}=2$. Direct:
  $\langle00|CZ|{+}{+}\rangle=\frac12$ and $\langle{+}{+}|CZ|{+}{+}\rangle=\frac14(1+1+1-1)=\frac12$. Correct.
- $(|00\rangle,|{+i}\rangle|{+i}\rangle,\ CZ|{+}{+}\rangle)$ is not in normal form; Step 3 with $S=I_2$ (two $S^\dagger$ gates)
  maps $s_2\mapsto|{+}{+}\rangle$ and $\beta_3=H\mapsto H+I_2=\begin{pmatrix}1&1\\1&1\end{pmatrix}$, which is not alternating, rank 1,
  so $|W_1|=1$, $|W_0|=1$, and the formula gives $d_{12}=d_{13}=2$, $d_{23}=1$. Direct:
  $\langle{+i}{+i}|CZ|{+}{+}\rangle=\frac14\sum_u(-i)^{|u|}(-1)^{u_1u_2}=\frac14(1-i-i+1)$, of modulus $2^{-1/2}$. Correct.

**Remark N2 (what the theorem says structurally).** At the level of Lagrangians, every triple
splits as an orthogonal direct sum of pieces of symplectic dimension 2 or 4 (one qubit or one
pair), of the six local types $X$, $Y$, $W_0$, $W_1$, $W_2$ and $R$ (the last with $L_1=L_2=L_3$).
This is the symplectic counterpart of the fact that three subspaces form a quiver problem of
finite type. Section 3.4 shows that four Lagrangians do not split into bounded pieces.

**What the normal form does not give.** The fidelity of $f=\sum c_is_i$ still depends on the
block sizes, as already at rank two ($G_d$ of [[S43190]] depends on $d$). The normal form is used
below only through Corollary N1 (qubit count of connected triples) and as the model for the
far-sum construction.

### 2 Fidelity at rank three

<a id="21-far-sums"></a>
#### 2.1 Far sums: an upper bound, $\mu_3\le3/11$

**Lemma I (isotropy).** Let $\phi$ be a stabilizer state on $A\sqcup B$, $|B|=D$, and put
$\nu_0=\|(I_A\otimes\langle0^D|)\phi\|$, $\nu_+=\|(I_A\otimes\langle{+}^D|)\phi\|$. Then each of $\nu_0^2,\nu_+^2$ is $0$ or a power
$2^{-e_0}$, $2^{-e_+}$ of two, and $e_0+e_+\ge D$ when both are nonzero.

*Proof.* By (P), $e_0=D-\dim(L(\phi)\cap Z_B)$ and $e_+=D-\dim(L(\phi)\cap X_B)$, with $Z_B,X_B$ the $Z$- and
$X$-type Paulis on $B$. The sum $(L(\phi)\cap Z_B)+(L(\phi)\cap X_B)$ is direct ($Z_B\cap X_B=0$) and is an
isotropic subspace of the Paulis supported on $B$, a nondegenerate symplectic space of dimension
$2D$. So its dimension is at most $D$. $\square$

*Check ($D=1,2$).* $\phi=|0\rangle$: $(\nu_0^2,\nu_+^2)=(1,\frac12)$, $e_0+e_+=1$. $\phi=|{+i}\rangle$: $(\frac12,\frac12)$, sum $2\ge1$.
$\phi$ the Bell state on $D=2$: $\nu_0^2=\nu_+^2=\frac12$, sum $2=D$ (stabilizers $ZZ\in Z_B$, $XX\in X_B$). Tight.

<a id="proposition-u"></a>
**Proposition U (far sums).** Let $g,h$ be unit vectors on $n$ qubits, $0<q<1$, $D\ge1$, and
$$f_D=\sqrt{1-q}\;g\otimes|0^D\rangle+\sqrt q\;h\otimes|{+}^D\rangle .$$
Then $\chi(f_D)\le\chi(g)+\chi(h)$, $\|f_D\|^2\ge1-2^{-D/2}$, and for every stabilizer state $\phi$
$$|\langle\phi|f_D\rangle|\ \le\ \max\big(\sqrt{(1-q)F(g)},\sqrt{qF(h)}\big)+2^{-D/2}.$$
Consequently $\frac1{\mu_{k+l}}\ge\frac1{\mu_k}+\frac1{\mu_l}$ for all $k,l\ge1$; in particular $\mu_3\le\frac3{11}$.

*Proof.* Rank: expand $g$ and $h$. Norm: the cross term is $2\sqrt{q(1-q)}\,\mathrm{Re}\langle g|h\rangle\,2^{-D/2}\ge-2^{-D/2}$.
Overlap: $\langle\phi|f_D\rangle=\sqrt{1-q}\langle\phi_0|g\rangle+\sqrt q\langle\phi_+|h\rangle$ with $\phi_0=(I\otimes\langle0^D|)\phi$, $\phi_+=(I\otimes\langle{+}^D|)\phi$.
By (P), $\phi_0=\nu_0\phi_0'$ with $\phi_0'$ a stabilizer state, so $|\langle\phi_0|g\rangle|\le\nu_0\sqrt{F(g)}$; likewise for $h$. With
$a=\sqrt{(1-q)F(g)}$, $b=\sqrt{qF(h)}$ (both $\le1$) we get $|\langle\phi|f_D\rangle|\le a\nu_0+b\nu_+$. If one $\nu$ vanishes the
bound is $\max(a,b)$. Otherwise, by Lemma I, for $E=e_0+e_+\ge D$ the function $e\mapsto a2^{-e/2}+b2^{-(E-e)/2}$ is
convex on $[0,E]$, so it is at most $\max(a+b2^{-E/2},\,a2^{-E/2}+b)\le\max(a,b)+2^{-D/2}$.

For the recursion: pad near-minimisers $g$ (rank $\le k$) and $h$ (rank $\le l$) to a common $n$ with
$|0\rangle$'s ((P0)), take $q=F(g)/(F(g)+F(h))$, so $a=b=\sqrt{F(g)F(h)/(F(g)+F(h))}$, and let $D\to\infty$:
$F(f_D)\le(a+2^{-D/2})^2/(1-2^{-D/2})\to F(g)F(h)/(F(g)+F(h))$. $\square$

**The rank-three instance.** $g=w/\|w\|$ with $w=|0^4\rangle-|{+}^4\rangle$ ($F=\frac38$, [[S43190]]), $h=|0^4\rangle$, $q=\frac3{11}$:
$$f_D=\sqrt{\tfrac8{11}}\,\tfrac{w}{\|w\|}\otimes|0^D\rangle+\sqrt{\tfrac3{11}}\,|0^4\rangle\otimes|{+}^D\rangle,\qquad F(f_D)\le\frac{(\sqrt{3/11}+2^{-D/2})^2}{1-2^{-D/2}}.$$
Its three terms $|0^{4+D}\rangle$, $|{+}^40^D\rangle$, $|0^4{+}^D\rangle$ are in normal form with $|X|=4$, $|Y|=D$, $W=\emptyset$.
- $D=9$ (13 qubits): $\sqrt{3/11}=0.522233$, $2^{-4.5}=0.044194$, bound $0.566427^2/0.955806=0.33567<0.349$.
- $D=10$ (14 qubits): bound $0.553483^2/0.96875=0.31623$.
- So the least aligned fidelity $0.349$ of the 5-qubit search is not the rank-three floor; the search
  could not see this family, which needs $4+D\ge13$ qubits to go below $0.349$.

*Consistency check with in-list witnesses.* For $D\to\infty$ the Gram matrix of the three terms tends to
$G=\begin{pmatrix}1&\frac14&0\\\frac14&1&0\\0&0&1\end{pmatrix}$ (up to signs), and the in-list witness bound
$1/\max_{|y_i|\le1}y^*G^{-1}y$ equals $1/(\frac{16}{15}\cdot\frac52+1)=1/(\frac83+1)=\frac3{11}$. So in the limit the three terms
themselves are optimal witnesses, and $F(f_D)\to\frac3{11}$ (the lower bound is Theorem PS in Section 3).

*Degree.* $\log_2(11/3)/\log_23=1.18<\log_2(8/3)=1.415$: far sums give only degree 1
($1/\mu_k$ grows at least linearly), less than products ([[S43191]]). At rank 4 products are better:
$1/\mu_4\ge\max(\frac{16}3,\frac{64}9)=\frac{64}9$.

<a id="22-reduction"></a>
#### 2.2 Rank three reduces to a bounded number of qubits

**Theorem R3D.** Let $D,D'\ge1$ be integers, $\epsilon_1=3\cdot2^{-D/2}$ and $\epsilon_2=3\cdot2^{D-1}2^{-D'/2}$, and assume
$3\epsilon_1<1$ and $\frac{11}3\epsilon_2<1$ (standing hypotheses; referee fix 1 of `05-referee-S46823`). Let $f$ be
a unit vector with $\chi(f)=3$, $f=\sum_{i\le3}c_is_i$ minimal, labelled so that $d_{12}=\min_{i<j}d_{ij}$. Then:
1. if $d_{12}\ge D$ and $3\epsilon_1<1$: $F(f)\ge\dfrac{(1-3\epsilon_1)^2}{3(1+\epsilon_1)}$;
2. if $d_{12}\le D-1$, $d_{13},d_{23}\ge D'$ and $\frac{11}3\epsilon_2<1$: $F(f)\ge\dfrac3{11}\cdot\dfrac{(1-\frac{11}3\epsilon_2)^2}{1+\epsilon_2}$;
3. otherwise $f$ is Clifford equivalent to $g\otimes|0^{n-N}\rangle$ with $N\le D+D'$, so $F(f)=F(g)$.

*Proof.* (1) Theorem PS (Section 3) with singleton clusters, centres $L_i$, $R=0$, separation $D$:
$K=3$, $\epsilon=\epsilon_1$, each $F_a=1$, $h=\frac13$. (2) Theorem PS with clusters $\{1,2\}$ (centre $L_1$, radius
$d_{12}\le D-1$) and $\{3\}$ (centre $L_3$), separation $d_{13}\ge D'$: $K\le3\cdot2^{D-1}$, $\epsilon\le\epsilon_2$. The cluster
vector $c_1s_1+c_2s_2$ is nonzero (minimality) and has rank $\le2$, so its fidelity is $\ge\frac38$ by [[S43190]];
hence $h=(F_{12}^{-1}+1)^{-1}\ge\frac3{11}$, and the bound of PS, $h(1-\epsilon/h)^2/(1+\epsilon)$, increases with $h$ for $h>\epsilon$.
(3) Now $d_{12}\le D-1$ and $d_{13}\le D'-1$ or $d_{23}\le D'-1$. Apply Corollary N1 with base $s_1$ in the
first case and base $s_2$ in the second: $N\le(D-1)+(D'-1)+2$. $\square$

**Corollary R3D' (dichotomy for the rank-three floor).**
1. Every unit $f$ with $\chi(f)\le3$ and $F(f)\le0.27$ is Clifford equivalent to $g\otimes|0\rangle^{\otimes(n-64)}$
   with $g$ on $64$ qubits.
2. Either $\mu_3=\frac3{11}$, or $\mu_3<\frac3{11}$ and it is attained: some unit vector of rank $\le3$ on a
   bounded number of qubits has $F=\mu_3$.

*Proof.* (1) Rank $\le2$ gives $F\ge\frac38$. Take $D=14$, $D'=50$. Then $\epsilon_1=3\cdot2^{-7}=0.023438$ and case 1
gives $F\ge0.929688^2/(3\cdot1.023438)=0.86432/3.07031=0.28151$. Next $\epsilon_2=3\cdot2^{13-25}=0.00073242$ and case 2
gives $F\ge\frac3{11}\cdot0.99731^2/1.00073=\frac3{11}\cdot0.99391=0.27107$. Both exceed $0.27$, so case 3 holds, with $N\le64$.
(2) If $\mu_3<\frac3{11}$, pick $D=14$ and $D'$ so large that both case bounds exceed $\frac12(\mu_3+\frac3{11})$. Every
rank-$\le3$ vector below that value then lives, up to Clifford and padding, on $N=D+D'$ qubits. On
$N$ qubits the unit vectors of rank $\le3$ form a finite union of unit spheres of spans, a compact
set, and $F$ is continuous; so the infimum is a minimum. $\square$

**What this leaves (rank three).**
- *Exact floor.* Open whether $\mu_3=\frac3{11}$. A negative answer is a vector on at most 64 qubits
  (part 1 with any threshold in $(\mu_3,0.27]$); by Theorem N it is described by block sizes
  $(|X|,|Y|,|W_0|,|W_1|,|W_2|)$, sign vectors and three coefficients. Settling it needs exact
  fidelities of such block vectors, which I could not do by hand (no computation in this run).
- *Uniform constant.* The explicit uniform floor is still $1/22$ ([[S46502]]). Theorem R3D does not
  improve it: case 3 at small $D,D'$ has only the support witness $1/(1+2^{d_{12}}+2^{d_{13}})$, and the
  error terms of cases 1 and 2 are useless below $D\approx12$.
- *Regime picture.* Separated triples are governed exactly by the parallel sum: the floor in
  case 2 is $\frac3{11}$ up to $O(2^{D}2^{-D'/2})$, and Proposition U shows it is approached. What is not
  controlled is the "connected" case 3, where all pairwise distances are moderate.

### 3 Separated and clustered decompositions

<a id="theorem-ps"></a>
#### 3.1 The parallel-sum theorem

**Theorem PS.** Let $f=\sum_{i\le k}c_is_i$ be a unit vector, $s_i$ stabilizer states with Lagrangians $L_i$.
Let $\{1,\dots,k\}=C_1\sqcup\dots\sqcup C_p$ with centre Lagrangians $\Lambda_a$ such that $d(\Lambda_a,L_i)\le R$ for $i\in C_a$
and $d(\Lambda_a,\Lambda_b)\ge D$ for $a\ne b$. Put $f_a=\sum_{i\in C_a}c_is_i$ (empty or zero clusters are
dropped from $h$, while $\epsilon$ keeps the total number $k$ of terms), $F_a=F(f_a/\|f_a\|)$,
$$h=\Big(\sum_a\frac1{F_a}\Big)^{-1},\qquad \epsilon=k\,2^R\,2^{-D/2}.$$
If $\epsilon<h$, then
$$F(f)\ \ge\ \frac{h\,(1-\epsilon/h)^2}{1+\epsilon}.$$
For $p=2$ the bound is sharp as $D\to\infty$: Proposition U gives vectors with $F\to h$.

*Proof.* **Frames** (as in [[S46501]]). $T_a=\bigcup_{i\in C_a}\mathrm{supp}_{B_{\Lambda_a}}s_i$ is orthonormal by (F2), $|T_a|\le|C_a|2^R$ by
(F4), and $f_a=\sum_{t\in T_a}a_tt$ with $\sum_{t\in T_a}|a_t|^2=\|f_a\|^2$. For $t\in T_a$, $t'\in T_b$, $a\ne b$: $|\langle t|t'\rangle|\le2^{-D/2}$ by
(F1). Put $K=k2^R\ge\sum_a|T_a|$ and $m^2=\sum_a\|f_a\|^2$.

**Norm.** $\big|1-m^2\big|\le\sum_{a\ne b}|\langle f_a|f_b\rangle|\le2^{-D/2}\big(\sum_a\sum_{t\in T_a}|a_t|\big)^2\le2^{-D/2}\big(\sum_a\sqrt{|T_a|}\,\|f_a\|\big)^2\le\epsilon m^2$
(Cauchy–Schwarz twice). Hence $m^2\ge1/(1+\epsilon)$.

**Witness localisation.** Let $\phi_a$ attain $F_a$: $|\langle\phi_a|f_a\rangle|^2=F_a\|f_a\|^2$, and $e_a=d(L(\phi_a),\Lambda_a)$. Every $t\in T_a$
has Lagrangian $\Lambda_a$, so $|\langle\phi_a|t\rangle|\le2^{-e_a/2}$ and $\sqrt{F_a}\|f_a\|\le2^{-e_a/2}\sum_{t\in T_a}|a_t|\le2^{-e_a/2}\sqrt{|T_a|}\|f_a\|$. So
$$2^{e_a/2}\le\sqrt{|T_a|/F_a}.$$
**Cross terms.** For $b\ne a$ and $t\in T_b$, the triangle inequality gives $d(L(\phi_a),\Lambda_b)\ge D-e_a$, so
$|\langle\phi_a|t\rangle|\le2^{-(D-e_a)/2}$ and
$$\sum_{b\ne a}|\langle\phi_a|f_b\rangle|\le2^{-D/2}2^{e_a/2}\sum_b\sqrt{|T_b|}\,\|f_b\|\le2^{-D/2}\sqrt{|T_a|/F_a}\,\sqrt K\,m\le\epsilon m/\sqrt{F_a}.$$
**Choice of cluster.** $m^2=\sum_a(F_a\|f_a\|^2)/F_a\le\max_a(F_a\|f_a\|^2)\cdot h^{-1}$; take $a$ attaining the maximum, so
$\sqrt{F_a}\|f_a\|\ge m\sqrt h$; also $F_a\ge h$. Then
$$|\langle\phi_a|f\rangle|\ge\sqrt{F_a}\|f_a\|-\epsilon m/\sqrt{F_a}\ge m\sqrt h-\epsilon m/\sqrt h=m\sqrt h\,(1-\epsilon/h)>0.$$
Square and use $m^2\ge1/(1+\epsilon)$. $\square$

*Checks.* (a) Rank two, $s_1,s_2$ at distance $d$, singletons, $R=0$, $k=2$: $h=\frac12$, $\epsilon=2^{1-d/2}$, bound
$\frac12(1-2^{2-d/2})^2/(1+2^{1-d/2})\to\frac12$, consistent with the exact $\min_zG_d(z)=\frac{1-2^{-d/2}}2$ of
[[S43190]] (Lemma 1.4) and below it for every $d$ (at $d=8$: $0.5\cdot0.5625/1.125=0.25\le0.469$). (b) One qubit: no
two distinct Lagrangians are at distance $\ge2$, so the theorem is vacuous there, as it should be.

**Corollary NO (near-orthogonality).** If all pairwise distances of a $k$-term decomposition are at
least $D$ and $k^22^{-D/2}<1$, then (singletons, $R=0$; PS gives $h=1/p'\ge1/k$ with $p'$ the number of
nonzero $c_i$, and its bound increases in $h$ for $h>\epsilon$; referee fix of `04-referee-S46822`)
$$F(f)\ \ge\ \frac1k\cdot\frac{(1-k^22^{-D/2})^2}{1+k2^{-D/2}},$$
and also $\sqrt{F(f)}\ge\|c\|_\infty-\sqrt k\,2^{-D/2}(1-k2^{-D/2})^{-1/2}$ (from $|\langle s_i|f\rangle|\ge|c_i|-2^{-D/2}\|c\|_1$ and
$\|c\|_2^2\le\lambda_{\min}(G)^{-1}\le(1-k2^{-D/2})^{-1}$ by Gershgorin). The leading constant $\frac1k$ is sharp (iterate
Proposition U with singletons). This is the $R=0$ case of [[S46501]] (which gives $\frac1{2k}$) with the sharp
constant; the $\|c\|_\infty$ form is the remark of the [[S42229]] proof file made explicit.

<a id="32-transfer"></a>
#### 3.2 Transfer from clusters to separated sums

**Corollary TR.** Let $A\ge1$, $C\ge1$. In the setting of Theorem PS, suppose each cluster vector satisfies
$F(f_a/\|f_a\|)\ge A^{-1}|C_a|^{-C}$, and $2^{D/2}\ge2A\,k^{C+1}2^R$. Then $F(f)\ge(6A)^{-1}k^{-C}$.

*Proof.* $\sum_a|C_a|^C\le k^C$ (as $C\ge1$), so $h\ge(Ak^C)^{-1}$. The separation gives $\epsilon\le(2Ak^C)^{-1}\le h/2\le\frac12$.
Theorem PS: $F\ge h\cdot\frac14/\frac32=h/6$. $\square$

So, for the degree question, a separated sum costs only the constant $6$: FID_poly with degree
$C\ge1$ on the pieces gives it on the separated union, read with $k=\chi(f)$ for a minimal
decomposition. Unconditional instances:
- clusters of at most two terms: $F_a\ge\frac38$, so $F(f)\ge\frac1{16k}$ when $2^{D/2}\ge\frac{16}3k^22^R$;
- clusters of at most three terms: $F_a>\frac1{22}$ ([[S46502]]), so $F(f)\ge\frac1{132k}$ when $2^{D/2}\ge44k^22^R$.

(Both: $h\ge F_{\min}/k$ and $\epsilon\le h/2$, then $h/6$; for two terms $h\ge\frac3{8k}$ and $\frac{3}{8\cdot6}=\frac1{16}$.) The
cluster radius $R$ may be as large as the separation allows, so this covers clusters whose own
terms are far apart, as long as the clusters are much farther apart.

<a id="33-what-remains"></a>
#### 3.3 What remains at general rank

- *Clustered at one scale:* done by PS up to the cluster fidelities, which are bounded rank
  problems when the clusters are small (rank $\le3$: [[S46502]] and Theorem R3D).
- *Several scales.* PS can be applied level by level (the cluster fidelities at one level are
  bounded by PS inside each cluster), at a cost of the factor $6$ of Corollary TR per level. So a
  decomposition with $\ell$ nested, well-separated levels has $F\ge(6^\ell A)^{-1}k^{-C}$-type bounds. But each
  level needs its own separation $2^{D_j/2}\gtrsim k^{C+1}2^{R_j}$, and a level-$(j+1)$ cluster contains two
  level-$j$ centres $D_j$ apart, so $R_{j+1}\ge D_j/2$ and $D_{j+1}\ge D_j+\Omega(\log k)$. The number of levels is
  not bounded in terms of $k$, so this gives no polynomial bound in general. This is the
  multi-scale stall of [[S46501]] and [[S43742]], seen from the fidelity side; I have no new idea for it.
- *Chains.* Decompositions in which consecutive terms are close and far terms are far, with no
  gap in the distance profile (the open core named in [[S42229]]), have no separated clustering
  at any scale. PS and NO say nothing about them, and Corollary N1 bounds the qubit count only
  in terms of the largest distance. This is where FID_poly is open.
- *Does the rank-three method extend to clusters of bounded size?* Its two halves behave
  differently. The parallel-sum half (PS) works for clusters of any size. The normal-form half
  (Theorem N: every triple is a product of bounded local pieces) fails already for four terms:

<a id="34-four-lagrangians"></a>
#### 3.4 Four Lagrangians do not split (barrier for the normal-form method)

Call a tuple of Lagrangians $(L_1,\dots,L_m)$ in $V=\mathbb F_2^{2n}$ *split* if $V=V'\oplus V''$ with $V'\perp_\omega V''$,
both nonzero, and $L_j=(L_j\cap V')\oplus(L_j\cap V'')$ for all $j$. Theorem N says every triple is a sum of
pieces of dimension 2 or 4 ($m=3$). A tensor-product splitting of states over a qubit partition
(after a Clifford) gives a splitting of their Lagrangians.

**Proposition Q4.** For every $n\ge2$ let $J$ be the reversal matrix ($Je_j=e_{n+1-j}$) and $N$ the shift
($Ne_j=e_{j+1}$, $Ne_n=0$) over $\mathbb F_2$. The four Lagrangians
$$L_1=\{(0|z)\},\quad L_2=\{(x|0)\},\quad L_3=\{(x|Jx)\},\quad L_4=\{(x|JNx)\}$$
(Lagrangians of $|0^n\rangle$, $|{+}^n\rangle$, and two graph states with local $S$ gates) do not split. So the four
states $|0^n\rangle,|{+}^n\rangle,s_3,s_4$ are not Clifford equivalent to a tensor product over any nontrivial
partition of the qubits, for every $n$.

*Proof.* $J$ and $JN$ are symmetric ($JN$ has its ones at the positions $(i,j)$ with $i+j=n$), so $L_3,L_4$
are Lagrangian. Suppose $V=V'\oplus V''$ splits them.
- $V''=V'^{\perp}$ (it is contained in it and has the right dimension), so $V'$ and $V''$ are nondegenerate,
  and an isotropic subspace of $V'$ has dimension at most $\frac12\dim V'$. Since $n=\dim(L_j\cap V')+\dim(L_j\cap V'')$,
  both are exactly half. As $L_1\cap L_2=0$, $V'=(L_1\cap V')\oplus(L_2\cap V')=\{(u|z):u\in U',z\in Z'\}$ for subspaces
  $U',Z'\subseteq\mathbb F_2^n$; likewise $V''$ with $U'',Z''$; and $U'\oplus U''=Z'\oplus Z''=\mathbb F_2^n$.
- For $x\in U'$ write $(x|Jx)=(y'|Jy')+(y''|Jy'')$ with the summands in $L_3\cap V'$ and $L_3\cap V''$. Then $y'\in U'$,
  $y''\in U''$ and $x=y'+y''$, so $y''=0$ and $Jx\in Z'$. Thus $JU'\subseteq Z'$, $JU''\subseteq Z''$, and by dimensions
  $JU'=Z'$, $JU''=Z''$.
- The same argument for $L_4$ gives $JNU'\subseteq Z'=JU'$, so $NU'\subseteq U'$, and $NU''\subseteq U''$.
- Every nonzero $N$-invariant subspace contains $e_n$: iterate $N$ on a nonzero vector until the next
  iterate is $0$; the last nonzero iterate lies in $\ker N=\mathrm{span}(e_n)$. Since $U'\cap U''=0$, one of them, say
  $U''$, is $0$; then $Z''=JU''=0$ and $V''=0$, a contradiction.

For the state version: a Clifford $C$ acts on Paulis by a symplectic map $M$, and if all $Cs_j$ are
products over $P\sqcup Q$, then $V'=M^{-1}(\text{Paulis on }P)$, $V''=M^{-1}(\text{Paulis on }Q)$ split the $L_j$. $\square$

*Checks.* $n=2$: $J=\begin{pmatrix}0&1\\1&0\end{pmatrix}$ gives $s_3=CZ|{+}{+}\rangle$ (stabilizers $X_1Z_2$, $Z_1X_2$), and
$JN=\begin{pmatrix}1&0\\0&0\end{pmatrix}$ gives $s_4=|{+i}\rangle|{+}\rangle$ (stabilizers $Y_1$, $X_2$). The triple $(L_1,L_2,L_3)$ alone
already does not split here ($L_3$ is the $W_2$ pair of Theorem N, a piece of size 2), consistent
with Theorem N. For $n=3$, $J$ is $H$ on qubits $\{1,3\}$ plus $(1)$ on qubit 2, so the triple
$(L_1,L_2,L_3)$ splits as a $W_2$ pair and a $W_1$ qubit, as Theorem N says; adding $L_4$ glues all
three qubits. For general $n$ the triple splits into pieces of size $\le2$ and the quadruple does not
split at all: this is the rank-4 phenomenon.

**Scope of the barrier.** All pairwise distances in this family are at least $n-1$
($d_{24}=\mathrm{rank}(JN)=n-1$, $d_{34}=\mathrm{rank}(J(I-N))=n$, the others $n$), so for large $n$ the span of these
four states is covered by Corollary NO. Proposition Q4 rules out the *method* (a bounded block
normal form at rank 4, which would make rank 4 a finite problem as Theorem R3D does for rank
three); it is not evidence against FID_poly. I did not determine whether non-split quadruples of
unbounded size can have all pairwise distances small; such quadruples, if they exist, would be
the rank-4 analogue of the chains of Section 3.3.

### 4 What is proved / what is not

S43021 itself is not settled. Nothing here moves [[S41800]] or [[S43105]]. Provisional ids from the
run's block S46820-S46859; the coordinator assigns the final ones.

**Candidate cards (all proved in this file, NORM-BASED).**
- **S46820 (theorem) triple normal form** ([Theorem N](#theorem-n), Corollary N1). Any three $n$-qubit
  stabilizer states are, after one Clifford, $|0^n\rangle$ and two states that are tensor products over
  single qubits and disjoint qubit pairs of six local types ($X$, $Y$, $W_0$, $W_1$, $W_2$, $R$), with Pauli
  signs, at most two sign-carrying $R$ qubits, and $d_{12}=|X|+|W|$, $d_{13}=|Y|+|W|$,
  $d_{23}=|X|+|Y|+|W_1|+|W_2|$. Hence every vector in the span of three stabilizer states is Clifford
  equivalent to $g\otimes|0\rangle^{\otimes(n-N)}$ with $N\le d_{12}+d_{13}+2$. Uses: S44620, S43190 (Lemma 1.3), S0001.
- **S46821 (theorem) far sums; $1/\mu_k$ superadditive; $\mu_3\le3/11$** ([Proposition U](#proposition-u), Lemma I).
  For unit $g,h$ and $f_D=\sqrt{1-q}\,g\otimes|0^D\rangle+\sqrt q\,h\otimes|{+}^D\rangle$: $\chi(f_D)\le\chi(g)+\chi(h)$ and
  $F(f_D)\le(\max(\sqrt{(1-q)F(g)},\sqrt{qF(h)})+2^{-D/2})^2/(1-2^{-D/2})$. Hence $\mu_{k+l}^{-1}\ge\mu_k^{-1}+\mu_l^{-1}$, where $\mu_k$
  is the least fidelity of rank-$\le k$ vectors over all $n$; $\mu_3\le\frac3{11}$; explicitly a rank-3 vector on 13
  qubits has $F<0.3357$ and one on 14 qubits $F<0.3163$. Uses: S43190, S0040, S0001. Related: S43021,
  S43191, S46502.
- **S46822 (theorem) parallel-sum bound for separated clusters** ([Theorem PS](#theorem-ps), Corollaries NO, TR).
  Clusters of radius $R$ around centres at mutual distance $\ge D$, $\epsilon=k2^R2^{-D/2}<h=(\sum_aF_a^{-1})^{-1}$:
  $F(f)\ge h(1-\epsilon/h)^2/(1+\epsilon)$, sharp as $D\to\infty$ by S46821. Consequences: near-orthogonality with
  the sharp constant $\frac1k$; FID with degree $C\ge1$ on the clusters transfers to the separated sum
  with constant $6A$ when $2^{D/2}\ge2Ak^{C+1}2^R$; unconditionally $F\ge\frac1{132k}$ for separated clusters of
  at most three terms. Uses: S46501, S44620, S0040, S43190, S46502.
- **S46823 (theorem) rank three is a bounded problem** ([Theorem R3D](#22-reduction), Corollary R3D').
  Every vector of rank $\le3$ with $F\le0.27$ is Clifford equivalent to $g\otimes|0\rangle^{\otimes(n-64)}$; and either
  $\mu_3=\frac3{11}$ or $\mu_3$ is attained on a bounded number of qubits. Uses: S46820, S46822, S43190, S46821.
- **S46824 (proposition) four Lagrangians need not split** ([Proposition Q4](#34-four-lagrangians)). For every
  $n\ge2$ the Lagrangians of $|0^n\rangle$, $|{+}^n\rangle$ and the graph-type states of $J$ (reversal) and $JN$ (reversal
  times shift) admit no nontrivial orthogonal splitting; so no bounded block normal form exists for
  four stabilizer states. A barrier to the method of S46820 at rank 4, not to S43021 (the family is
  pairwise far, covered by S46822). Uses: S0001. Related: S46820, S43021.

**Methods tried (one line each, for `ledger/attempts/S43021-2026-12-07-rank-three-triples.md`).**
- partial: triple normal form (S46820) and reduction of rank three to at most 64 qubits below $F=0.27$ (S46823); exact floor not computed.
- partial: far-sum adversary: $\mu_3\le3/11<0.349$, $1/\mu_k$ superadditive (S46821); degree only 1, below the product floor $\log_2(8/3)$.
- partial: parallel-sum theorem for separated clusters (S46822): sharp, transfers FID_poly with $C\ge1$ from clusters to separated sums.
- stalled: exact rank-three floor by hand from the normal form: needs exact fidelities of block vectors on up to 64 qubits.
- stalled: improving the uniform constant $1/22$ of S46502: the connected case at small distances has only the support witness.
- stalled: iterating PS over scales: levels are not bounded in terms of $k$ (same stall as S46501, S43742).
- barrier (method only): no bounded normal form for four stabilizer states (S46824).
- not attempted: chains (locally close, globally far decompositions), the open core of S42229.
