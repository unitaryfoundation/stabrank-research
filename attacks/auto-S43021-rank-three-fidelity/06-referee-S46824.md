# Referee report: S46824

Referee of card S46824 against `attacks/auto-S43021-rank-three-fidelity/01-agent-triples.md`, Section 3.4 (Proposition Q4).

## Summary

The proof of Proposition Q4 is correct and complete up to two places where a short step is
left implicit (the dimension count behind the product form of $V'$, and the passage from a
product of stabilizer states to a split of Lagrangians). Both are routine and I fill them in
below. The $n=2,3$ checks and the distances in the Scope paragraph are right. The card
statement matches what is proved.

## Checks

**C1 (symmetry).** $J_{ij}=1$ iff $i+j=n+1$: symmetric. $JNe_j=Je_{j+1}=e_{n-j}$ for $j<n$ and
$JNe_n=0$, so $(JN)_{ij}=1$ iff $i+j=n$ ($1\le i,j\le n-1$): symmetric. For symmetric $S$,
$\omega((x|Sx),(x'|Sx'))=x^TSx'+x'^TSx=2x^TSx'=0$, and $\{(x|Sx)\}$ has dimension $n$. So
$L_3,L_4$ are Lagrangian. $L_1,L_2$ are Lagrangian trivially.

**C2 (halves).** $V''\subseteq V'^\perp$ and $\dim V'^\perp=2n-\dim V'=\dim V''$, so $V''=V'^\perp$ and
$V'\cap V'^\perp=V'\cap V''=0$: $V'$ and $V''$ are nondegenerate. $L_j\cap V'$ is isotropic in $V'$, so
$\dim(L_j\cap V')\le\frac12\dim V'$, likewise for $V''$; the two dimensions add to $n=\frac12(\dim V'+\dim V'')$,
so both are exactly half. Correct.

**C3 (product form; the point the brief asks about).** $L_1\cap L_2=0$ alone gives only that the
sum $(L_1\cap V')+(L_2\cap V')$ is direct and contained in $V'$. Equality needs the dimension count
of C2: the sum has dimension $\frac12\dim V'+\frac12\dim V'=\dim V'$. So
$V'=(L_1\cap V')\oplus(L_2\cap V')$ does follow, but from C2 plus $L_1\cap L_2=0$, not from the latter
alone. The proof file places the sentence right after the half-dimension claim, so the
argument is there; it is just not spelled out (optional fix O1). Writing
$L_2\cap V'=\{(u|0):u\in U'\}$, $L_1\cap V'=\{(0|z):z\in Z'\}$ gives $V'=\{(u|z):u\in U',z\in Z'\}$, and the
same for $V''$. From $V=V'\oplus V''$, $U'+U''=\mathbb F_2^n$, and $\dim U'+\dim U''=\dim(L_2\cap V')+\dim(L_2\cap V'')=n$,
so $U'\oplus U''=\mathbb F_2^n$; likewise $Z'\oplus Z''=\mathbb F_2^n$. Correct.

**C4 ($JU'=Z'$).** For $x\in U'$: $(x|Jx)=(y'|Jy')+(y''|Jy'')$ with $(y'|Jy')\in V'$ (so $y'\in U'$,
$Jy'\in Z'$) and $(y''|Jy'')\in V''$ (so $y''\in U''$). Then $y''=x+y'\in U'\cap U''=0$, and $Jx=Jy'\in Z'$.
$\dim JU'=\dim U'=\frac12\dim V'=\dim Z'$, so $JU'=Z'$; symmetric for $U''$. Correct.

**C5 ($NU'\subseteq U'$).** The same argument with $JN$ in place of $J$ gives $JNU'\subseteq Z'=JU'$.
$J^2=I$, so $NU'\subseteq U'$. Correct. (Orthogonality of $V',V''$ is used only through C2.)

**C6 (invariant subspaces).** $Nx=\sum_{j<n}x_je_{j+1}$, so $\ker N=\mathrm{span}(e_n)$. $N$ is nilpotent; for
$v\ne0$ take $k$ maximal with $N^kv\ne0$, then $N^kv\in\ker N$, i.e. $N^kv=e_n$. So every nonzero
$N$-invariant subspace contains $e_n$. Two such with $U'\cap U''=0$ cannot both be nonzero; if
$U''=0$ then $Z''=JU''=0$ and $V''=0$, contradiction. Correct.

**C7 (states to Lagrangians).** If $C$ is a Clifford with symplectic action $M$, then
$L(Cs)=ML(s)$. If $Cs_j=a_j\otimes b_j$ over $P\sqcup Q$ with $Cs_j$ a stabilizer state, then $a_j,b_j$
are stabilizer states (e.g. by (P) of Section 0: contract $Cs_j$ with a computational basis state
$\beta$ on $Q$ with $\langle\beta|b_j\rangle\ne0$), and $L(Cs_j)=L(a_j)\oplus L(b_j)\subseteq W_P\oplus W_Q$, with
$W_P,W_Q$ the Paulis supported on $P$, $Q$: orthogonal, nonzero when $P,Q\ne\emptyset$. So
$ML_j=(ML_j\cap W_P)\oplus(ML_j\cap W_Q)$, and pulling back by the symplectic $M^{-1}$ splits the $L_j$.
The proof file states this in one line without the remark that the factors are stabilizer
states (optional fix O2). Correct.

**C8 ($n=2$).** $J=\begin{pmatrix}0&1\\1&0\end{pmatrix}$: $L_3=\langle X_1Z_2,Z_1X_2\rangle$, $CZ|{+}{+}\rangle$. $JN$: $JNe_1=Je_2=e_1$,
$JNe_2=0$, so $JN=\mathrm{diag}(1,0)$, $L_4=\langle Y_1,X_2\rangle$, $|{+i}\rangle|{+}\rangle$. Claim that $(L_1,L_2,L_3)$
already does not split: a split needs $U'=\langle a\rangle$, $U''=\langle b\rangle$ independent with
$Z''=JU''$ and $U'\perp Z''$ (from $V'\perp V''$), i.e. $a^TJb=a_1b_2+a_2b_1=0$; this is the symplectic
form on $\mathbb F_2^2$, nonzero on independent vectors. So no split. Correct.

**C9 ($n=3$).** $J$ swaps $e_1,e_3$ and fixes $e_2$: as a symmetric form, $H$ on $\{1,3\}$ plus $(1)$ on
qubit 2, so $(L_1,L_2,L_3)$ splits along $\{1,3\}\sqcup\{2\}$ ($W_2$ pair plus $W_1$ qubit). $JN$ has ones
at $(1,2),(2,1)$: $CZ$ on $\{1,2\}$, $|{+}\rangle$ on qubit 3. The $N$-invariant subspaces are
$0,\langle e_3\rangle,\langle e_2,e_3\rangle,\mathbb F_2^3$, no two complementary and nonzero. Correct.

**C10 (distances).** $d(L,L')=n-\dim(L\cap L')$. $L_1\cap L_2$, $L_1\cap L_3$, $L_1\cap L_4$, $L_2\cap L_3$ are $0$
(the last since $J$ is invertible): $d=n$. $L_2\cap L_4=\{(x|0):JNx=0\}=\{(x|0):x\in\langle e_n\rangle\}$:
$d_{24}=n-1=\mathrm{rank}(JN)$. $L_3\cap L_4$: $Jx=JNx$ iff $(I+N)x=0$ iff $x=0$ ($I+N$ unipotent): $d_{34}=n$.
All as claimed.

**C11 (card vs proof).** The card statement (definition of split, $n\ge2$, the four Lagrangians,
the state corollary for any states with these Lagrangians) is exactly Proposition Q4 with its
last paragraph. The proof bullets on the card match C3-C7.

## Problems

None that affect correctness. Two steps are compressed (C3, C7). The Description of the card
says the spans are "covered by the near-orthogonality bound of S46822" (Corollary NO of the
proof file); that is outside the Statement and I did not referee S46822 or Corollary NO.

## Required fixes

None.

## Optional fixes

- O1. In the first bullet of the proof, write the dimension count: "the sum
  $(L_1\cap V')+(L_2\cap V')$ is direct since $L_1\cap L_2=0$ and has dimension $\frac12\dim V'+\frac12\dim V'=\dim V'$,
  so it equals $V'$". As written, "As $L_1\cap L_2=0$" reads as if that alone sufficed.
- O2. In the state-version paragraph, add that the factors of a product stabilizer state are
  stabilizer states and that the Lagrangian of a product is the direct sum of the factors'
  Lagrangians (one line, e.g. via (P)).
- O3. Remark that orthogonality of $V',V''$ enters only through the half-dimension step; the
  $J$- and $N$-invariance steps use only the direct-sum decompositions. (This is why the
  quadruple fails to split for every $V'$, not only for qubit-coordinate splits.)

## Novelty

Mathematically standard. After a Clifford fixing $L_1,L_2$, a split quadruple
$(L_1,L_2,\mathrm{graph}(S),\mathrm{graph}(T))$ with $S$ invertible is a decomposition of the pair of
symmetric forms $(S,T)$, equivalently of the operator $S^{-1}T$ compatible with the form; the
example takes $S^{-1}T=N$, a single nilpotent Jordan block, which is indecomposable already as a
module over $\mathbb F_2[t]$. This is the orthogonal (symplectic) version of the classical fact that
the four-subspace problem (Gelfand-Ponomarev 1970) has indecomposables of every dimension, and of
the classification of pencils of symmetric forms (Kronecker-Weierstrass; in characteristic 2,
e.g. Waterhouse). The contrast with triples (Remark N2: finite type) is the expected one. As a
statement about Clifford equivalence of four stabilizer states it is a correct and useful
barrier card for the method of S46820, not a new theorem.

## Verdict

The statement on the card is proved. Optional fixes O1-O3 improve exposition only.

Verdict: Correct
