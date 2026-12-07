# Referee report: S46820

Referee: independent agent, 2026-12-07. Proof read: `attacks/auto-S43021-rank-three-fidelity/01-agent-triples.md`, Sections 0 and 1.

## Summary

Theorem N (triple normal form) and Corollary N1 are correct. Every step was re-derived
independently below; the Lagrangian part is a standard argument (coordinates relative to
$L_1$, then congruence classification of one symmetric form over $\mathbb F_2$), the sign and
$R$-compression steps are right, and the three distance formulas hold. Two presentation
points (a mis-worded complement in Step 3, and a loose justification of the distances in
Step 5) are listed as fixes; neither affects the statement.

Limitation: without a directory listing I could not open the card file
`ledger/cards/S46820-*.md`; I checked the statement against the candidate card text in
Section 4 of the proof file (lines 353-358). The coordinator should confirm that the card's
`## Statement` is that text.

## Checks

**(P) and (P0).** $\Pi=I_A\otimes|\beta\rangle\langle\beta|=2^{-m}\sum_{g\in S_\beta}1_A\otimes g$, and
$\langle\phi|1_A\otimes g|\phi\rangle\in\{0,\pm1\}$, nonzero iff the binary vector of $g$ lies in $L(\phi)$; the signs are a
character of $L(\phi)\cap(0_A\oplus L(\beta))$, so $\|\Pi\phi\|^2\in\{0,2^{-m}2^{\dim}\}$. Correct. (P0): $\le$ is (P) with
$\beta=|0^m\rangle$, $\ge$ is padding the witness. So Corollary N1 is self-contained.

**Step 1.** For $(0|z)\in L$ and $(u|z_u)\in L$: $\omega=z\cdot u=0$, so $L\cap L_1\subseteq\{(0|z):z\in U^\perp\}$; the
kernel of $\pi_x|_L$ has dimension $n-\dim U=\dim U^\perp$, so equality, and $d(L_1,L)=\dim U$. $z_u$ is
affine-linear in $u$ modulo $U^\perp$, so $\beta(u,u')=z_u\cdot u'$ is well defined and bilinear on $U$; isotropy
$u\cdot z_{u'}+z_u\cdot u'=0$ gives symmetry. $L=\{(u|\tilde\beta u+v):v\in U^\perp\}$ has dimension $n$. Correct.

**Step 2.** $(x|z)\mapsto(Ax|A^{-T}z)$ preserves $\omega$; new form $\beta'(Au,Au')=A^{-T}z_u\cdot Au'=\beta(u,u')$, i.e.
$\beta\circ A^{-1}$. $(x|z)\mapsto(x|z+Sx)$ is symplectic iff $S$ is symmetric; $S$-gate gives $(1|0)\mapsto(1|1)$,
$CZ$ gives $X_1\mapsto X_1Z_2$, so every symmetric $S$ is realised; $\beta'=\beta+S|_{U\times U}$. Both fix $L_1$ and
fix $|0^n\rangle$ up to phase. Correct.

**Step 3.** Basis of $W'$, then a complement of $W'$ in $U_2$, then a complement of $W'$ in $U_3$: these
$w+x+y=\dim(U_2+U_3)$ vectors span $U_2+U_3$, hence are a basis. After $A$, $U_2,U_3$ are the
coordinate subspaces on $W\cup X$, $W\cup Y$. $S=\beta_2\oplus0$ kills $\beta_2$ and changes $\beta_3$ only on
$W\times W$. $S'$ (blocks $(W,Y),(Y,W),(Y,Y)$ of $\beta_3$) is symmetric, vanishes on $(W\cup X)^2$, and
leaves $\beta_3=\delta\oplus0_Y$. A $GL(W)$ change of coordinates preserves both coordinate
subspaces, $\beta_2=0$, the zero $Y$-blocks, and acts on $\delta$ by congruence. Classification: split
off the radical ($\delta\cong0_{w_0}\oplus N$, $N$ nondegenerate); a nondegenerate symmetric form over
$\mathbb F_2$ with zero diagonal is alternating, hence hyperbolic $\bigoplus H$; otherwise it is congruent to
$I_r$ (standard; note $\langle1\rangle\oplus H\cong I_3$, so one of $W_1,W_2$ can always be taken empty).
Reading off: $L_2=\{(u|v):u\in\mathbb F_2^{X\cup W},v\in\mathbb F_2^{Y\cup R}\}$, the Lagrangian of $|{+}\rangle^{X\cup W}|0\rangle^{Y\cup R}$;
$L_3$ has $Y$ on $W_1$ ($|{+i}\rangle$) and $X_1Z_2,Z_1X_2$ on each $W_2$ pair ($CZ|{+}{+}\rangle$). Correct.

**Step 4 (signs).** States with a given Lagrangian differ by a character of $L$, and every character
is $\omega(p,\cdot)$ for a Pauli $p$ (nondegeneracy), so $s=P\,|\psi_L\rangle$ up to phase. $X|{+}\rangle=|{+}\rangle$, $Z|0\rangle=|0\rangle$, so
on $|{+}\rangle$-qubits only $Z$-signs and on $|0\rangle$-qubits only $X$-flips survive. On $W_1$: $X|{+i}\rangle=iZ|{+i}\rangle$. On a
$W_2$ pair: $X_1CZ=CZ\,X_1Z_2$, so $X_1CZ|{+}{+}\rangle=Z_2CZ|{+}{+}\rangle$. The general identity
$Q(u\oplus a)\equiv Q(u)+Q(a)+2\delta(u,a)\pmod4$, $Q(u)=\sum_i\delta_{ii}u_i+2\sum_{i<j}\delta_{ij}u_iu_j$, holds: on the
diagonal $u_i\oplus a_i=u_i+a_i-2u_ia_i$; off the diagonal the factor $2$ kills the parity correction.
So $\gamma$ lives on $Y\cup W$, $\gamma'$ on $X\cup R$, $\alpha$ on $X\cup W$, $\alpha'$ on $Y\cup R$. Correct. The Cliffords of
Steps 1-3 already send $s_1$ to $|0^n\rangle$ exactly (CNOTs and diagonal gates fix it up to phase).

**Step 5 ($R$).** On $R$ all three states are computational basis vectors $|0\rangle,|\alpha'_R\rangle,|\gamma'_R\rangle$.
Pick $M\in GL(R)$ sending $\mathrm{span}(\alpha'_R,\gamma'_R)$ (dimension $\le2$) into $\mathrm{span}(e_1,e_2)$; the CNOT
circuit $|v\rangle\mapsto|Mv\rangle$ acts on the $R$ tensor factor only, fixes $|0\rangle^R$ and the $Z$-type Lagrangian on
$R$. Correct.

**Distances.** $d_{12}=\dim U_2=|X|+|W|$, $d_{13}=\dim U_3=|Y|+|W|$ by Step 1. For $d_{23}$, all three
Lagrangians split along the blocks, and $\dim(L_2\cap L_3)$ per block is: $X$, $Y$: $0$ ($X$- vs $Z$-type);
$W_0$: $1$; $W_1$: $0$ ($X$ vs $Y$); $W_2$ pair: $0$ ($aX_1Z_2+bZ_1X_2$ is $X$-type only for $a=b=0$); $R$: $1$.
So $d_{23}=n-|W_0|-|R|=|X|+|Y|+|W_1|+|W_2|$. Correct (counting $|W_2|$ in qubits).

**Corollary N1.** After $U$ and a qubit permutation, every qubit of $R$ beyond the first two carries
$|0\rangle$ in all three states, so $Uf=g\otimes|0^{n-N}\rangle$ with $N=|X|+|Y|+|W|+\min(|R|,2)\le(|X|+|W|)+(|Y|+|W|)+2$.
$F(f)=F(g)$ by Clifford invariance and (P0). Correct (and in fact $N\le d_{12}+d_{13}-|W|+2$).

**File's own checks.** Re-did $(|00\rangle,|{+i}{+i}\rangle,CZ|{+}{+}\rangle)$: $L_2=\{(x|x)\}$, $L_3=\{(x|Hx)\}$, intersection
$\{x_1=x_2\}$ of dimension 1, so $d_{23}=1$, as the normal form ($|W_1|=|W_0|=1$) predicts. Correct.

**New example A ($X$, $Y$, $W_2$ all nonempty, 4 qubits).** $s_1=|0^4\rangle$;
$L_2=\langle X_1X_2,\ X_3Z_4,\ Z_3X_4,\ Z_1Z_2\rangle$ (Bell pair on 12, $CZ|{+}{+}\rangle$ on 34), so $U_2=\{x_1=x_2\}$,
$\beta_2$ on the basis $(e_1+e_2,e_3,e_4)$ is $0\oplus H$. $L_3=\langle X_2Z_3,\ Z_2X_3,\ X_4,\ Z_1\rangle$, so $U_3=\{x_1=0\}$,
$\beta_3$ on $(e_2,e_3,e_4)$ has only the $(e_2,e_3)$ entry. $W'=\mathrm{span}(e_3,e_4)$, $X'=e_1+e_2$, $Y'=e_2$, $R=\emptyset$.
Procedure: killing $\beta_2$ adds $H$ on $W\times W$; $S'$ kills the $(W,Y)$ entry; $\delta=H$. Prediction:
$|X|=|Y|=1$, $W=W_2$, $d_{12}=d_{13}=3$, $d_{23}=4$. Direct: an element of $L_3$ is $x=(0,a,b,c)$,
$z=(d,b,a,0)$; membership in $L_2$ needs $a=0$ and $z=(e,e,c,b)$, forcing $b=c=d=e=0$. So
$L_2\cap L_3=0$, $d_{23}=4$. Matches. Variant: adding the $(e_3,e_4)$ entry to $\beta_3$ (generators
$X_2Z_3$, $Z_2X_3Z_4$, $Z_3X_4$, $Z_1$) makes $\delta=0$, so $W=W_0$ and the prediction is $d_{23}=2$; directly
$z=(d,b,c,b)=(e,e,c,b)$ leaves $b,c$ free, $\dim(L_2\cap L_3)=2$, $d_{23}=2$. Matches.

**New example B ($|R|=3$ with signs, mixed with an $X$ block).** $s_1=|0000\rangle$, $s_2=|{-}\rangle|110\rangle$,
$s_3=|1\rangle|011\rangle$. Normal form: $X=\{1\}$ with $\alpha_1=1$, $\gamma'_1=1$; $R=\{2,3,4\}$, $\alpha'_R=110$, $\gamma'_R=011$.
$M$ on $R=(r_1,r_2,r_3)$: CNOT($r_1\to r_2$) maps $110\mapsto100$ and fixes $011$; CNOT($r_3\to r_2$) maps
$011\mapsto001$ and fixes $100$; SWAP($r_2,r_3$) gives $R$ parts $000,100,010$; the third $R$ qubit is $|0\rangle$ in all three.
So $f\in\mathrm{span}$ equals $g\otimes|0\rangle$ with $g$ on $N=3$ qubits, $N\le d_{12}+d_{13}+2=1+0+2$. Distances:
$d_{13}=0$ ($s_1\perp s_3$, same Lagrangian), $d_{12}=1$, $d_{23}=1$ ($L_2\cap L_3$ = the $Z$-type part on $R$, dim 3).
Formula: $|X|+|W|=1$, $|Y|+|W|=0$, $|X|+|Y|=1$. Matches.

## Problems

No mathematical error found. Presentation points only:

1. Step 3 says "a complement $Y'$ in $U_3$"; it must be a complement of $W'$ in $U_3$ (otherwise the
   list is not a basis of $U_2+U_3$). The intended meaning is clear from the dimensions.
2. Step 5 derives the distances "from (F4) blockwise" by listing overlap moduli. Overlaps can
   vanish because of signs (example B: $\langle s_1|s_3\rangle=0$), and the list does not show the $X$ and $Y$
   blocks' contribution to $d_{23}$. The clean argument is Step 1 for $d_{12},d_{13}$ and the blockwise
   count $\dim(L_2\cap L_3)=|W_0|+|R|$ for $d_{23}$ (as in Checks above).
3. Card file not opened by this referee (no directory listing available); statement checked
   against the candidate text in Section 4 of the proof file.

## Required fixes

None for the mathematics. Coordinator: confirm the card's `## Statement` is the Section 4
candidate text (normal form with six local types, at most two sign-carrying $R$ qubits, the
three distance formulas, and $N\le d_{12}+d_{13}+2$); if it says more (for example uniqueness of
block sizes), that part is not proved: $W_1$ and $W_2$ are not unique since $\langle1\rangle\oplus H\cong I_3$.

## Optional fixes

- Fix the complement wording in Step 3 and replace the distance sentence of Step 5 by the
  Lagrangian-intersection count.
- Note that one of $W_1,W_2$ can be taken empty, and that $N\le d_{12}+d_{13}-|W|+2$.
- The `uses` list: Theorem N needs none of S44620, S43190, S0001; Corollary N1 uses (P0)
  (S43190 Lemma 1.3, or the file's own (P)); S0001 only names $\chi$. Harmless.
- A precise reference for the form classification: Albert, Trans. AMS 43 (1938); or
  Milnor-Husemoller, Symmetric Bilinear Forms, Ch. III (alternating vs non-alternating
  nondegenerate forms over a field of characteristic 2).

## Novelty

At the Lagrangian level this is the classical normal form of a triple of Lagrangian subspaces of
a symplectic space: relative to one of them the other two are described by symmetric forms, and
the invariant of a triple is a symmetric form on the common part (the setting of the Kashiwara /
Maslov triple index), here over $\mathbb F_2$ where symmetric forms split as $0\oplus I_r$ or $0\oplus\bigoplus H$.
The stabilizer-state version (Pauli signs, compression of the common $Z$-part $R$ to two qubits)
is a routine consequence and is likely folklore in the stabilizer-geometry literature (e.g. work
on inner products and triple products of stabilizer states), though I know no paper stating it
in this form. Not a research-level novelty; useful as a ledger lemma.

## Verdict

The statement (as in the Section 4 candidate text) is proved; the fixes are presentational.

Verdict: Correct
