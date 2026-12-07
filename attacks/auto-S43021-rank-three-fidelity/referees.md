# Referee reports

Each section below is one referee's report, moved here unchanged by `scripts/consolidate_round.py` (only the heading levels were shifted).

# 02-referee-s46820

## Referee report: S46820

Referee: independent agent, 2026-12-07. Proof read: `attacks/auto-S43021-rank-three-fidelity/README.md#01-agent-triples`, Sections 0 and 1.

### Summary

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

### Checks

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

### Problems

No mathematical error found. Presentation points only:

1. Step 3 says "a complement $Y'$ in $U_3$"; it must be a complement of $W'$ in $U_3$ (otherwise the
   list is not a basis of $U_2+U_3$). The intended meaning is clear from the dimensions.
2. Step 5 derives the distances "from (F4) blockwise" by listing overlap moduli. Overlaps can
   vanish because of signs (example B: $\langle s_1|s_3\rangle=0$), and the list does not show the $X$ and $Y$
   blocks' contribution to $d_{23}$. The clean argument is Step 1 for $d_{12},d_{13}$ and the blockwise
   count $\dim(L_2\cap L_3)=|W_0|+|R|$ for $d_{23}$ (as in Checks above).
3. Card file not opened by this referee (no directory listing available); statement checked
   against the candidate text in Section 4 of the proof file.

### Required fixes

None for the mathematics. Coordinator: confirm the card's `## Statement` is the Section 4
candidate text (normal form with six local types, at most two sign-carrying $R$ qubits, the
three distance formulas, and $N\le d_{12}+d_{13}+2$); if it says more (for example uniqueness of
block sizes), that part is not proved: $W_1$ and $W_2$ are not unique since $\langle1\rangle\oplus H\cong I_3$.

### Optional fixes

- Fix the complement wording in Step 3 and replace the distance sentence of Step 5 by the
  Lagrangian-intersection count.
- Note that one of $W_1,W_2$ can be taken empty, and that $N\le d_{12}+d_{13}-|W|+2$.
- The `uses` list: Theorem N needs none of S44620, S43190, S0001; Corollary N1 uses (P0)
  (S43190 Lemma 1.3, or the file's own (P)); S0001 only names $\chi$. Harmless.
- A precise reference for the form classification: Albert, Trans. AMS 43 (1938); or
  Milnor-Husemoller, Symmetric Bilinear Forms, Ch. III (alternating vs non-alternating
  nondegenerate forms over a field of characteristic 2).

### Novelty

At the Lagrangian level this is the classical normal form of a triple of Lagrangian subspaces of
a symplectic space: relative to one of them the other two are described by symmetric forms, and
the invariant of a triple is a symmetric form on the common part (the setting of the Kashiwara /
Maslov triple index), here over $\mathbb F_2$ where symmetric forms split as $0\oplus I_r$ or $0\oplus\bigoplus H$.
The stabilizer-state version (Pauli signs, compression of the common $Z$-part $R$ to two qubits)
is a routine consequence and is likely folklore in the stabilizer-geometry literature (e.g. work
on inner products and triple products of stabilizer states), though I know no paper stating it
in this form. Not a research-level novelty; useful as a ledger lemma.

### Verdict

The statement (as in the Section 4 candidate text) is proved; the fixes are presentational.

Verdict: Correct

# 03-referee-s46821

## Referee report: S46821

Referee: independent agent, 2026-12-07. Proof: `attacks/auto-S43021-rank-three-fidelity/README.md#01-agent-triples`, Sections 0 and 2.1.

### Summary

The card claims: far sums $f_D=\sqrt{1-q}\,g\otimes|0^D\rangle+\sqrt q\,h\otimes|{+}^D\rangle$ have rank at most
$\chi(g)+\chi(h)$ and $F(f_D)\le(\max(\sqrt{(1-q)F(g)},\sqrt{qF(h)})+2^{-D/2})^2/(1-2^{-D/2})$; hence
$1/\mu_{k+l}\ge1/\mu_k+1/\mu_l$, $\mu_3\le3/11$, and explicit rank-3 vectors on 13 and 14 qubits with
$F<0.3357$ and $F<0.3163$. Every step checks. The argument is short and elementary.

Caveat on what I read: my tools could not list `ledger/cards/` (no Glob, no shell allowed), and the
card is not yet in the generated `INDEX.md` or `dossiers/`. I could not open the card file itself.
I checked the statement against the candidate text for S46821 in Section 4 of the proof file
(lines 359-364). The coordinator must confirm the card's `## Statement` says the same thing (see
Required fixes).

### Checks

**Fact (P).** $\Pi=I_A\otimes|\beta\rangle\langle\beta|=I_A\otimes2^{-m}\sum_{g\in S_\beta}g$. So $\|\phi_\beta\|^2=\langle\phi|\Pi|\phi\rangle=2^{-m}\sum_g\langle\phi|g|\phi\rangle$.
Each term is $\pm1$ when $g$ is, up to sign, in the stabilizer group of $\phi$, and $0$ otherwise. On the
subgroup $H$ of such $g$ the map $g\mapsto\langle\phi|g|\phi\rangle$ is multiplicative ($\phi$ is an eigenvector of each
$g\in H$), so it is a character, and the sum is $|H|$ or $0$. Here $|H|=2^{\dim(L(\phi)\cap(0_A\oplus L(\beta)))}$. This gives
$\nu^2=2^{-e}$ with $e$ as stated. $\Pi\phi$ is a post-measurement stabilizer state lying in $\mathcal H_A\otimes\beta$, so it equals
$\phi'\otimes\beta$ with $\phi'$ a stabilizer state on $A$. Correct; $\nu$ may carry a phase, which is harmless. The one-qubit
check is right. (P0): $\ge$ is trivial (take $\phi\otimes|0^m\rangle$) and $\le$ follows from (P). Correct.

**Lemma I.** $L(\phi)\cap Z_B$ and $L(\phi)\cap X_B$ are subspaces of $L(\phi)$ made of Paulis supported on $B$. They meet
only in $0$, and their sum lies in $L(\phi)$, so it is isotropic. It sits inside the $2D$-dimensional
nondegenerate space of Paulis on $B$, so it has dimension at most $D$. So $e_0+e_+=2D-\dim(\cdot)-\dim(\cdot)\ge D$.
Correct, and it holds even when a $\nu$ vanishes. The Bell example ($e_0=e_+=1$, $D=2$) shows the bound is tight.

**Overlap bound (Proposition U).** $\langle\phi|g\otimes0^D\rangle=\langle\phi_0|g\rangle$ with $\phi_0=(I\otimes\langle0^D|)\phi=\nu_0\phi_0'$. So
$|\langle\phi_0|g\rangle|\le\nu_0\sqrt{F(g)}$, and likewise for $h$, which gives $|\langle\phi|f_D\rangle|\le a\nu_0+b\nu_+$ with $a,b\in[0,1]$. If one $\nu$
vanishes, the other is at most $1$ and the bound is $\max(a,b)$. Otherwise put $E=e_0+e_+\ge D$, with $e_0\in[0,E]$
an integer. $e\mapsto a2^{-e/2}+b2^{-(E-e)/2}$ is a sum of convex functions, so its maximum is at an endpoint:
$a+b2^{-E/2}\le\max(a,b)+2^{-D/2}$ (using $b\le1$, $E\ge D$), and symmetrically. Correct. A sharper bound,
$\max(a,b)(1+2^{-D/2})$, also follows but is not needed.

**Norm.** $\|f_D\|^2=1+2\sqrt{q(1-q)}\,\mathrm{Re}\langle g|h\rangle\,2^{-D/2}$, since $\langle0^D|{+}^D\rangle=2^{-D/2}$. As $2\sqrt{q(1-q)}\le1$
and $|\langle g|h\rangle|\le1$, this is at least $1-2^{-D/2}$, which is positive for $D\ge1$. Correct.

**Rank.** $g=\sum c_is_i$ gives $g\otimes|0^D\rangle=\sum c_i(s_i\otimes|0^D\rangle)$, and likewise for $h$. Correct.

**Recursion $1/\mu_{k+l}\ge1/\mu_k+1/\mu_l$.** Fix $\epsilon>0$. Take unit $g$ ($\chi\le k$, $n_1$ qubits) and $h$ ($\chi\le l$, $n_2$
qubits) with $F(g)\le\mu_k+\epsilon$ and $F(h)\le\mu_l+\epsilon$. Padding with $|0\rangle$ to $n=\max(n_1,n_2)$ keeps the rank bound
(append $|0\rangle$ to each term) and keeps $F$ by (P0). $F(g),F(h)>0$, since some computational basis state
has nonzero overlap, so $q=F(g)/(F(g)+F(h))\in(0,1)$. Then $a^2=(1-q)F(g)=F(g)F(h)/(F(g)+F(h))=qF(h)=b^2$.
Each $f_D$ is nonzero with $\chi\le k+l$ on $n+D$ qubits, so $\mu_{k+l}\le F(f_D)\le(a+2^{-D/2})^2/(1-2^{-D/2})$ for every $D$.
Letting $D\to\infty$ gives $\mu_{k+l}\le a^2$, that is $1/\mu_{k+l}\ge1/F(g)+1/F(h)\ge1/(\mu_k+\epsilon)+1/(\mu_l+\epsilon)$. Then
let $\epsilon\to0$. This handles the infimum correctly. The proof says "near-minimisers" and leaves out the
$\epsilon$; that is fine, but see Optional fixes. If some $\mu_k$ were $0$ (not known to be false for $k\ge4$),
the same argument gives $\mu_{k+l}\le\min(F(g),F(h))\to0$, so the inequality holds with the convention
$1/0=\infty$. The card should state that convention or restrict to the case $\mu_k,\mu_l>0$.

**$\mu_3\le3/11$.** $\mu_1=1$ (rank-1 vectors are multiples of stabilizer states) and $\mu_2\le3/8$ ([[S43190]], attained),
so $1/\mu_3\ge1+8/3=11/3$. Correct.

**Part 3 (the explicit numbers).** $w=|0^4\rangle-|{+}^4\rangle$ has $\|w\|^2=2-2\cdot\frac14=\frac32$, and
$|\langle0^4|w\rangle|^2/\|w\|^2=(\frac34)^2/\frac32=\frac38$, so $F(w/\|w\|)\ge3/8$. [[S43190]] gives $\ge3/8$, and its equality clause names
exactly this vector. So $F=3/8$. With $h=|0^4\rangle$ ($F=1$) and $q=3/11$: $a=\sqrt{\frac8{11}\cdot\frac38}=\sqrt{3/11}=b$.
The three terms $|0^{4+D}\rangle$, $|{+}^40^D\rangle$, $|0^4{+}^D\rangle$ are stabilizer states, so $\chi(f_D)\le3$, on $4+D$ qubits.
- $D=9$: $\sqrt{3/11}=0.5222330$, $2^{-4.5}=0.0441942$, sum $0.5664272$, square $0.3208397$, denominator $0.9558058$,
  ratio $0.335674<0.3357$. Confirmed. The margin is about $3\times10^{-5}$: the stated bound holds but is tight.
- $D=10$: $2^{-5}=0.03125$, sum $0.5534830$, square $0.3063434$, divided by $0.96875$ gives $0.316225<0.3163$. Confirmed.

I also checked the in-list consistency remark (not part of the card). The limiting Gram block $\begin{pmatrix}1&1/4\\1/4&1\end{pmatrix}$
has inverse $\frac{16}{15}\begin{pmatrix}1&-1/4\\-1/4&1\end{pmatrix}$, whose maximum over the $\pm1$ cube is $\frac{16}{15}\cdot\frac52=\frac83$; plus $1$ gives $\frac{11}3$.

### Problems

None in the mathematics. The only issue is procedural: I could not read the card file (see Summary).

### Required fixes

1. Before setting `refereed`, the coordinator must confirm that the card's `## Statement` matches the
   candidate text checked here (proof file, Section 4, S46821). That text says: $0<q<1$; $D\ge1$; $g,h$ unit vectors
   on the same $n$; $\mu_k$ defined as the infimum over all $n$; the three conclusions. If the statement
   says more than this (for example $\mu_3=3/11$, or $F(f_D)\to3/11$ as a proved limit: the matching
   lower bound is S46822, not this card), that part is not proved here.
2. State the convention $1/0=\infty$ for the recursion, or note that it is applied only where $\mu_k,\mu_l>0$
   ($k,l\le3$ by [[S43190]] and [[S46502]]). As written, $1/\mu_k$ is undefined if some $\mu_k=0$.

### Optional fixes

- In the recursion, write out the $\epsilon$-near-minimisers and the two limits ($D\to\infty$, then $\epsilon\to0$).
  Also note $F>0$ for every nonzero vector, so that $q\in(0,1)$.
- In (P), say that $\nu$ is taken $\ge0$, with the phase absorbed into $\phi'$.
- The overlap bound can be stated as $\max(a,b)(1+2^{-D/2})$, which is slightly sharper.
- The $D=9$ figure $0.3357$ has a margin of only $3\times10^{-5}$ ($0.335674$). Quoting $0.33568$ would be safer.
- Uses: (P0) cites Lemma 1.3 of the S43190 proof file, which is fine. Fact (F1)/(P) relies on standard
  Gottesman-Knill, which needs no card. S44620 is used in Section 0 but not in Proposition U, so it is
  correctly left out of `uses`.

### Novelty

The construction is elementary: two far-apart blocks in superposition, with the isotropy bound
$e_0+e_+\ge D$ controlling cross witnesses. It is the fidelity analogue of the familiar fact that
nearly orthogonal pieces add their $1/F$ (dual to the additivity of extent on far pieces). I know of no
published statement of $\mu_3\le3/11$ or of superadditivity of $1/\mu_k$ in the rank. Its value is as an
adversary for S43021: it shows the 5-qubit search floor $0.349$ is not the rank-three floor. It does not
bear on the degree $C$, since far sums give degree $1$, below the product bound $\log_2(8/3)$ of [[S43191]].
Low technical novelty, but correct and useful as a sharpness example for S46822.

### Verdict

The mathematics of Lemma I, Proposition U, the recursion and the explicit numbers is correct, and
the candidate statement is proved. The verdict is conditional on Required fix 1: the card text must
match that candidate statement.

Verdict: Correct

# 04-referee-s46822

## Referee report: S46822

Referee: independent agent, 2026-12-07. Proof read: `attacks/auto-S43021-rank-three-fidelity/README.md#01-agent-triples`, Section 0 (F1, F2, F4) and Sections 3.1-3.2.

### Summary

**Access note.** This session had no Glob tool and no shell, and the card file `ledger/cards/S46822-*.md`
is not yet in the generated `INDEX.md`. So I could not open the card itself. I checked the
statement as given in the proof file's candidate card (Section 4, item S46822) and as the brief
quotes it, including the near-orthogonality formula. The coordinator must check that the card
text matches. See the required fix about the hypothesis of part 2.

Theorem PS is correct, and I re-derived every inequality. Corollaries NO and TR and both
unconditional instances follow, with the stated constants. One hypothesis is missing in the
proof file: Corollary NO needs $k^22^{-D/2}<1$ (that is, $\epsilon<h$ with $h=1/k$). Without it the
displayed inequality is false, since the right side can exceed $1$. If the card states part 2
with this hypothesis (or with $\epsilon<h$), the card is proved.

### Checks

Notation: $S_a=\sum_{t\in T_a}|a_t|$, $K'=\sum_a|T_a|$, $K=k2^R$, $\epsilon=K2^{-D/2}$.

1. **Frame expansion.** $B_{\Lambda_a}$ is an orthonormal basis (F2). For $i\in C_a$, $d_i=d(\Lambda_a,L_i)\le R$. By (F1)
   every basis state $t$ has $|\langle t|s_i\rangle|\in\{0,2^{-d_i/2}\}$, and Parseval forces exactly $2^{d_i}$ nonzero
   coefficients. This is (F4), which is therefore a consequence of F1 and F2. So $|T_a|\le\sum_{i\in C_a}2^{d_i}\le|C_a|2^R$.
   Since $f_a\in\mathrm{span}\,T_a\subseteq\mathrm{span}\,B_{\Lambda_a}$, we get $f_a=\sum_{t\in T_a}a_tt$ with $\sum|a_t|^2=\|f_a\|^2$. Correct.
   Cross overlaps: $t\in T_a$ has Lagrangian $\Lambda_a$ and $t'\in T_b$ has $\Lambda_b$, so by (F1) $|\langle t|t'\rangle|\le2^{-d(\Lambda_a,\Lambda_b)/2}\le2^{-D/2}$.
   (Strictly, F1 gives $|\langle t|t'\rangle|$ as $0$ or exactly $2^{-d/2}$; the inequality is all that is used.)
2. **$K$ dominates.** The clusters partition $\{1,\dots,k\}$, so $K'\le\sum_a|C_a|2^R\le k2^R=K$. Dropping zero
   clusters only lowers $K'$. Correct.
3. **Norm.** $1=\|f\|^2=m^2+\sum_{a\ne b}\langle f_a|f_b\rangle$, so $|1-m^2|\le\sum_{a\ne b}|\langle f_a|f_b\rangle|\le2^{-D/2}\sum_{a\ne b}S_aS_b\le2^{-D/2}(\sum_aS_a)^2$.
   First Cauchy-Schwarz: $S_a\le\sqrt{|T_a|}\|f_a\|$. Second: $\sum_a\sqrt{|T_a|}\|f_a\|\le\sqrt{K'}\,m\le\sqrt K\,m$. So $|1-m^2|\le\epsilon m^2$,
   hence $1\le m^2(1+\epsilon)$. Correct.
4. **Witness localisation.** $\phi_a$ exists because the set of stabilizer states is finite. Each $t\in T_a$ has
   Lagrangian $\Lambda_a$, so $|\langle\phi_a|t\rangle|\le2^{-e_a/2}$ by (F1). Then $\sqrt{F_a}\|f_a\|=|\langle\phi_a|f_a\rangle|\le2^{-e_a/2}S_a\le2^{-e_a/2}\sqrt{|T_a|}\|f_a\|$.
   Divide by $\|f_a\|>0$ (zero clusters are dropped): $2^{e_a/2}\le\sqrt{|T_a|/F_a}$. Correct. Also $F_a\ge1/|T_a|>0$.
5. **Cross terms.** The triangle inequality for $d$ (S44620(1)) gives $d(L(\phi_a),\Lambda_b)\ge d(\Lambda_a,\Lambda_b)-e_a\ge D-e_a$.
   When $D-e_a<0$ the bound $2^{-(D-e_a)/2}>1$ is trivially true. So $|\langle\phi_a|f_b\rangle|\le2^{-(D-e_a)/2}S_b$, and
   $\sum_{b\ne a}|\langle\phi_a|f_b\rangle|\le2^{-D/2}2^{e_a/2}\sum_bS_b\le2^{-D/2}\sqrt{|T_a|/F_a}\sqrt{K'}\,m$. The last step to $\epsilon m/\sqrt{F_a}$
   uses $\sqrt{|T_a|K'}\le K$, which holds since $|T_a|\le K'\le K$. The proof file writes only "$\sqrt K\,m$" in the middle
   and leaves $|T_a|\le K$ implicit. Correct.
6. **Choice of cluster and final bound.** $m^2=\sum_a(F_a\|f_a\|^2)F_a^{-1}\le\max_a(F_a\|f_a\|^2)/h$. Take $a$ attaining the
   maximum: $\sqrt{F_a}\|f_a\|\ge m\sqrt h$. Also $F_a^{-1}\le\sum_bF_b^{-1}=h^{-1}$, so $F_a\ge h$ and $\epsilon m/\sqrt{F_a}\le\epsilon m/\sqrt h$.
   Hence $|\langle\phi_a|f\rangle|\ge m\sqrt h(1-\epsilon/h)>0$ when $\epsilon<h$. Squaring and using $m^2\ge(1+\epsilon)^{-1}$ gives
   $F(f)\ge|\langle\phi_a|f\rangle|^2\ge h(1-\epsilon/h)^2/(1+\epsilon)$ ($f$ is a unit vector). Correct.
7. **Degenerate cases.** If $p=1$ the separation condition is vacuous and $D$ can be taken as large as
   we like; the bound tends to $F_1=F(f)$, which is consistent. If $k\ge1$ and $p\ge2$, then $\epsilon<h\le1$ forces
   $2^{D/2}>k2^R\ge1$, so $D\ge1$ and the centres are distinct, which the frame step needs. Consistent.
8. **Sharpness ($p=2$).** In Proposition U take clusters $g\otimes|0^D\rangle$ and $h\otimes|{+}^D\rangle$ with centres
   $\Lambda_g\oplus Z_D$ and $\Lambda_h\oplus X_D$. Their distance is at least $D$, the radius is at most $n$ (fixed), and the cluster
   fidelities are $F(g)$ and $F(h)$ by (P0). With $q=F(g)/(F(g)+F(h))$, U gives $F(f_D)\to h$. So the leading term $h$
   cannot be improved. Correct. I did not re-referee U itself (card S46821).

9. **Part 2 (near-orthogonality).** Use singletons $C_i=\{i\}$ with centres $\Lambda_i=L_i$, so $R=0$, $K=k$ and
   $\epsilon=k2^{-D/2}$. The hypothesis "pairwise $d(L_i,L_j)\ge D$" is exactly the centre separation. Each nonzero
   cluster vector is $c_is_i$, with $F_i=1$, so $h=1/p'$, where $p'\le k$ is the number of nonzero $c_i$. The PS bound
   is $(h-\epsilon)^2/(h(1+\epsilon))$. Its derivative in $h$ is $(h-\epsilon)(h+\epsilon)/(h^2(1+\epsilon))>0$ for $h>\epsilon$, so we may
   replace $h$ by $1/k\le h$ provided $\epsilon<1/k$. With $h=1/k$: $\frac1k(1-k\epsilon)^2/(1+\epsilon)=\frac1k(1-k^22^{-D/2})^2/(1+k2^{-D/2})$.
   This matches the formula. The **hypothesis needed is $k^22^{-D/2}<1$**. The proof file's Corollary NO does not
   state it, and it does not state the monotonicity step (which appears only in the proof of R3D(2)).
   Without the hypothesis the inequality is false. Take the 9 product states on 3 qubits with letters
   $|0\rangle,|{+}\rangle,|{+i}\rangle$ indexed by the ternary code $\{(x,y,x+y\bmod3)\}$, so the Lagrangians are pairwise at
   distance $\ge2$. With $k=9$ and $D=2$ the right side is $\frac19(40.5-1)^2/5.5\approx31.5>1\ge F(f)$ for every
   $f$ in the span.
   The $\|c\|_\infty$ form: $|\langle s_i|f\rangle|\ge|c_i|-2^{-D/2}\|c\|_1$; $\|c\|_1\le\sqrt k\|c\|_2$; $1=c^*Gc\ge\lambda_{\min}\|c\|_2^2$, and
   Gershgorin gives $\lambda_{\min}\ge1-(k-1)2^{-D/2}$. This is correct whenever $k2^{-D/2}<1$, which the expression
   itself presupposes. The constant $1/k$ is sharp: iterating U with singletons keeps all pairwise
   distances $\ge D$ and makes $1/F$ additive.
10. **Part 3 (transfer).** For nonzero clusters, $1/F_a\le A|C_a|^C$. Since $C\ge1$, $x\mapsto x^C$ is superadditive on
    $\mathbb N$, so $\sum_a|C_a|^C\le(\sum_a|C_a|)^C\le k^C$ and $h\ge(Ak^C)^{-1}$. Then $2^{D/2}\ge2Ak^{C+1}2^R$ gives
    $\epsilon\le(2Ak^C)^{-1}\le h/2<h$. Also $h\le F_a\le1$, so $\epsilon\le\frac12$. PS gives
    $F\ge h(1-\frac12)^2/(1+\frac12)=h/6\ge(6Ak^C)^{-1}$. Correct. ($A\ge1$ is not needed.)
11. **Part 4 (instances).**
    - Two terms: rank $\le2$ gives $F_a\ge\frac38$ (S43190; rank one gives $1$). So $h\ge\frac3{8p}\ge\frac3{8k}$, and
      $\epsilon\le\frac h2$ is implied by $\epsilon\le\frac3{16k}$, which is $2^{D/2}\ge\frac{16}3k^22^R$. Then $F\ge\frac h6\ge\frac3{48k}=\frac1{16k}$. Correct.
    - Three terms: $F_a>0.0466>\frac1{22}$ (S46502). So $h>\frac1{22k}$, and $\epsilon\le\frac1{44k}$ is $2^{D/2}\ge44k^22^R$.
      Then $F\ge\frac1{132k}$. Correct.
    - Both are also exactly part 3 with $C=1$: $A=\frac83$ gives the condition $2^{D/2}\ge\frac{16}3k^22^R$ and $6A=16$, and
      $A=22$ gives $2^{D/2}\ge44k^22^R$ and $6A=132$, since $F_a\ge A^{-1}\ge A^{-1}|C_a|^{-1}$. The constants agree.
12. **Vanishing cluster vectors.** If $f_a=0$ for some $a$ (cancellation inside a cluster), $F_a$ is undefined.
    The proof drops such clusters: $h$ runs over nonzero clusters only, while $\epsilon$ keeps the total $k$,
    which is still an upper bound for $K'/2^R$. Every step above survives. Not all clusters can vanish, since
    $f$ is a unit vector. The card should say this explicitly (the candidate card text does not).

### Problems

1. Corollary NO (part 2) is stated in the proof file without the hypothesis $k^22^{-D/2}<1$, and is false
   without it (check 9). It also uses the monotonicity of the PS bound in $h$ silently, because
   $h=1/p'$ with $p'$ the number of nonzero coefficients, not $1/k$.
2. The treatment of zero cluster vectors (check 12) is a parenthesis in the proof and absent from the
   candidate card text.
3. Minor: the middle expression of the cross-term display drops the factor that becomes $\sqrt{|T_a|}\le\sqrt K$.

### Required fixes

1. **Card, part 2.** The near-orthogonality bound must carry the hypothesis $k^22^{-D/2}<1$ (equivalently
   $\epsilon<1/k$). I could not open the card file. If its part 2 already states this hypothesis, or states
   the bound "under $\epsilon<h$", nothing changes. If it does not, part 2 is false as written (check 9), and
   the card must be deprecated with `superseded_by` and rewritten with the hypothesis. Everything else
   stands.
2. **Proof file, Corollary NO.** Add "$k^22^{-D/2}<1$" and one line: PS gives $h=1/p'\ge1/k$ ($p'$ = number of
   nonzero $c_i$), and the bound $(h-\epsilon)^2/(h(1+\epsilon))$ increases in $h$ on $h>\epsilon$.
3. **Card (or History, if the Statement is already fixed): zero clusters.** Say that clusters with $f_a=0$
   are dropped from $h$, while $\epsilon$ keeps the total $k$.

### Optional fixes

- In the cross-term display, write $\sqrt{|T_a|K'}\le K$ explicitly.
- Note that (F4) follows from (F1), (F2) and Parseval, so it needs no separate citation.
- Corollary TR does not need $A\ge1$. The two instances are exactly TR with $C=1$ and $A=\frac83$, $A=22$;
  saying so makes the constants $16$ and $132$ self-evident.
- "Sharp as $D\to\infty$" is proved for $p=2$ through S46821, and for singletons with any $p$ by iterating it;
  general $p$ with arbitrary cluster fidelities follows the same way, but the proof file does not say so.

### Novelty

S46501 uses the same frame (the supports of the terms in the eigenbases of their centres) and the
same far-pair estimate. It gets the cluster-blind bound $F\ge1/(2k2^R)$ under $2^{D/2}\ge2k2^R$, which
decays with the radius. PS adds one new step, the witness localisation: the optimal witness of
a cluster lies within $\log_2(|T_a|/F_a)$ of its centre, so it sees the other clusters only at overlap
$2^{-D/2}\sqrt{|T_a|/F_a}$. That replaces $1/(k2^R)$ by the harmonic combination $h$ of the true cluster
fidelities, with the sharp leading constant ($1/k$ instead of $1/(2k)$ at $R=0$, and $1/(16k)$, $1/(132k)$
independent of $R$ for small clusters). This is a modest but genuine strengthening, and the citation
of S46501 is appropriate. I know of no published parallel-sum statement for stabilizer fidelity. The
mechanism (a dominant witness for nearly orthogonal pieces) is standard in spirit.

### Verdict

Theorem PS (part 1), Corollary TR (part 3) and the instances with constants $16$ and $132$ (part 4)
are proved, with the constants and separation conditions exactly as stated. Part 2 is proved under
$k^22^{-D/2}<1$, which the brief's reading of the card presupposes ("check that the hypothesis is right").
That hypothesis is necessary. The verdict below is for a card whose part 2 includes it (required
fix 1). If the card's part 2 lacks it, read this verdict as Wrong for part 2 and supersede the card.

Verdict: Correct

# 05-referee-s46823

## Referee report on S46823

Referee: independent agent, 2026-12-07. Proof checked: `attacks/auto-S43021-rank-three-fidelity/README.md#01-agent-triples`, Section 2.2 (Theorem R3D, Corollary R3D'), with Corollary N1, Proposition U, Theorem PS.

### Summary

The card (rank three is a bounded problem) rests on Corollary R3D': (1) every unit $f$ with $\chi(f)\le3$ and $F(f)\le0.27$ is Clifford equivalent to $g\otimes|0\rangle^{\otimes(n-64)}$; (2) either $\mu_3=3/11$ or $\mu_3$ is attained on a bounded number of qubits. Taking S46820 (Corollary N1), S46822 (Theorem PS) and S43190 as given, I find both parts proved. Theorem R3D as literally stated has a defect in its "otherwise" clause (it also catches the cases where the smallness hypotheses $3\epsilon_1<1$ or $\frac{11}3\epsilon_2<1$ fail, which case 3 does not cover); this does not affect the corollary, where both hypotheses hold, but the proof file should be fixed. All constants recompute.

Caveat on the card text: this session had no file-listing tool and the card file name could not be guessed, so I checked the statement against the candidate text in Section 4 of `README.md#01-agent-triples` and the phrase "on $n\ge64$ qubits" quoted in my brief. The coordinator should confirm the card's Statement says the same (see Required fixes).

### Checks

**C1. Exhaustiveness of the three cases.** Label so that $d_{12}=\min_{i<j}d_{ij}$. If $d_{12}\ge D$: case 1. If $d_{12}\le D-1$ and $d_{13},d_{23}\ge D'$: case 2. Otherwise, *provided the smallness hypotheses hold*, $d_{12}\le D-1$ and $\min(d_{13},d_{23})\le D'-1$, which is exactly what the proof of case 3 uses. So the cases are exhaustive in the geometric sense. But "otherwise" in the statement also contains (a) $d_{12}\ge D$ with $3\epsilon_1\ge1$ and (b) case 2 geometry with $\frac{11}3\epsilon_2\ge1$. In (a) the conclusion $N\le D+D'$ is not covered by the proof, and is not expected to hold (e.g. $D=D'=1$ and three pairwise far states such as $|0^m\rangle,|{+}^m\rangle,|{+i}^m\rangle$, where Corollary N1 gives only $N\le 2m+2$ and nothing forces $N\le2$). Fix: make $3\epsilon_1<1$ and $\frac{11}3\epsilon_2<1$ standing hypotheses of the theorem. Harmless for Corollary R3D' (both hold at $D=14$, $D'=50$, and part 2 uses $D=14$ with $D'$ large).

**C2. Case 1 via PS.** Clusters are singletons $\{i\}$ with centre $\Lambda_i=L_i$, so $R=0$. Mutual centre distance $d_{ij}\ge d_{12}\ge D$ by minimality of $d_{12}$. Minimality of the decomposition gives $c_i\ne0$, so each $f_a=c_is_i\ne0$ and $F_a=1$. Then $k=3$, $K=k2^R=3$, $\epsilon=3\cdot2^{-D/2}=\epsilon_1$, $h=(1+1+1)^{-1}=\frac13$. PS needs $\epsilon<h$, i.e. $3\epsilon_1<1$, assumed. Bound $h(1-\epsilon/h)^2/(1+\epsilon)=\frac{(1-3\epsilon_1)^2}{3(1+\epsilon_1)}$. Matches.

**C3. Case 2 via PS.** Clusters $C_1=\{1,2\}$ with centre $\Lambda_1=L_1$ and $C_2=\{3\}$ with centre $L_3$. Radius: $d(L_1,L_1)=0$, $d(L_1,L_2)=d_{12}\le D-1$, so $R=D-1$ is an admissible radius (PS only needs an upper bound). Separation: $d(\Lambda_1,\Lambda_2)=d_{13}\ge D'$ (only $d_{13}$ is used; $d_{23}\ge D'$ is needed only so that case 3 is the complement). $K=3\cdot2^{D-1}$, $\epsilon=3\cdot2^{D-1}2^{-D'/2}=\epsilon_2$. Cluster vectors: $c_1s_1+c_2s_2\ne0$, since otherwise $f=c_3s_3$ has rank $1<3$; it has rank $\le2$, so $F_{12}\ge\frac38$ by S43190 (which holds for every nonzero rank-$\le2$ vector on any $n$). $c_3s_3\ne0$ and $F=1$. So $h=(F_{12}^{-1}+1)^{-1}\ge(\frac83+1)^{-1}=\frac3{11}$. Monotonicity: $h(1-\epsilon/h)^2/(1+\epsilon)=\frac{(h-\epsilon)^2}{h(1+\epsilon)}$ and $\frac{d}{dh}\frac{(h-\epsilon)^2}h=\frac{(h-\epsilon)(h+\epsilon)}{h^2}>0$ for $h>\epsilon$. The PS hypothesis $\epsilon<h$ follows from $\epsilon_2<\frac3{11}\le h$. Hence $F\ge\frac3{11}\frac{(1-\frac{11}3\epsilon_2)^2}{1+\epsilon_2}$. Matches.

**C4. Constants at $D=14$, $D'=50$ (exact arithmetic).** $\epsilon_1=3\cdot2^{-7}=\frac3{128}$, $3\epsilon_1=\frac9{128}<1$. Case 1 bound $=\frac{(119/128)^2}{3\cdot131/128}=\frac{14161}{128\cdot393}=\frac{14161}{50304}=0.281509\ldots$ Matches $0.28151$. $\epsilon_2=3\cdot2^{13}\cdot2^{-25}=\frac3{4096}=0.000732$, $\frac{11}3\epsilon_2=\frac{11}{4096}<1$. Case 2 bound $=\frac3{11}\cdot\frac{(4085/4096)^2}{4099/4096}=\frac3{11}\cdot\frac{4085^2}{4096\cdot4099}=\frac3{11}\cdot0.993908\ldots=0.271066\ldots$ Matches $0.27107$ (the file's intermediate $0.99731=4085/4096$ and $0.99391$ also match). Both strictly exceed $0.27$, so a vector with $F\le0.27$ is in neither case 1 nor case 2.

**C5. Case 3 and the qubit count.** In case 3, $d_{12}\le D-1$ and $d_{13}\le D'-1$ or $d_{23}\le D'-1$. Corollary N1 (S46820) applied to the triple with base $s_1$ gives $N\le d_{12}+d_{13}+2$; applied with base $s_2$ (i.e. to the relabelled triple $(s_2,s_1,s_3)$, which S46820 allows since it holds for any ordered triple) gives $N\le d_{21}+d_{23}+2$. In both, $N\le(D-1)+(D'-1)+2=D+D'$, so $N\le64$. Consistency with N1's formula: $N=|X|+|Y|+|W|+\min(|R|,2)\le d_{12}+d_{13}+2$ since $d_{12}+d_{13}=|X|+|Y|+2|W|$. The reduced vector $g$ is a combination of the three restricted stabilizer states (all three states carry $|0\rangle$ on the discarded qubits), so $\chi(g)\le3$ and $\|g\|=\|f\|$; $F(f)=F(g)$ by (P0).

**C6. Part 1 of the corollary.** Unit $f$ with $\chi(f)\le3$ and $F(f)\le0.27$: $\chi(f)\ne0$ (unit), $\chi(f)\notin\{1,2\}$ since then $F\ge\frac38$ (S43190), so $\chi(f)=3$; take a minimal decomposition and label it. Cases 1 and 2 are excluded by C4, so case 3 holds with $N\le64$. To write $f\sim g\otimes|0\rangle^{\otimes(n-64)}$ with $g$ on exactly 64 qubits one moves $64-N$ of the padding qubits into $g$, which needs $n\ge64$. For $n<64$ the claim is vacuous in content ($f$ already lives on fewer than 64 qubits) but the displayed formula is meaningless; the card's phrase "on $n\ge64$ qubits" (as quoted in my brief) handles this correctly. If the card instead says "$g$ on at most $\min(n,64)$ qubits" that is also correct.

**C7. Part 2 of the corollary.** Suppose $\mu_3<\frac3{11}$ and set $\theta=\frac12(\mu_3+\frac3{11})\in(\mu_3,\frac3{11})$. At $D=14$ the case 1 bound is $0.2815>\frac3{11}>\theta$ (and $3\epsilon_1<1$). The case 2 bound tends to $\frac3{11}>\theta$ as $D'\to\infty$, so some finite $D'$ makes it exceed $\theta$ (with $\frac{11}3\epsilon_2<1$). Then every unit $f$ with $\chi(f)\le3$ and $F(f)<\theta$ has $\chi(f)=3$ and is in case 3, so $F(f)=F(g)$ with $g$ a unit vector of rank $\le3$ on $N_0:=D+D'$ qubits (padding by $|0\rangle$ when $n<N_0$ or $N<N_0$; (P0) keeps $F$, and rank does not increase). Since $\mu_3<\theta$, $\mu_3=\inf\{F(g):g\in\mathcal S_{N_0}\}$, where $\mathcal S_{N_0}$ is the set of unit vectors of rank $\le3$ on $N_0$ qubits ($\ge$ because $\mathcal S_{N_0}$ is part of the set defining $\mu_3$, $\le$ by the reduction).
- Compactness: on $N_0$ qubits there are finitely many stabilizer states up to phase, and phases are absorbed into coefficients, so $\mathcal S_{N_0}=\bigcup_{\{s_1,s_2,s_3\}}\{v\in\mathrm{span}(s_1,s_2,s_3):\|v\|=1\}$, a finite union of unit spheres of subspaces of dimension $\le3$, hence compact. (Rank $\le3$ allows repeated or fewer terms; these are the spans of fewer states, included in the union.)
- Continuity: on unit vectors $F(v)=\max_\phi|\langle\phi|v\rangle|^2$ is a maximum of finitely many continuous functions, so continuous.
- Hence the infimum over $\mathcal S_{N_0}$ is attained at some $g^*$ with $F(g^*)=\mu_3$. The infimum over all $n$ is attained because it equals the infimum over the single compact set $\mathcal S_{N_0}$. Correct. ("Bounded number of qubits" here means $N_0=14+D'(\mu_3)$, which depends on the unknown $\mu_3$; the statement says only "bounded", which is accurate. By part 1 one can in fact take $N_0=64$ whenever $\mu_3<0.27$, but not for $\mu_3\in[0.27,\frac3{11})$.)


### Problems

- P1 (minor, proof file only). Theorem R3D's "otherwise" clause includes the cases where $3\epsilon_1\ge1$ or $\frac{11}3\epsilon_2\ge1$; the proof of case 3 does not cover them (C1). The corollary never uses those cases, so the card statement is unaffected.
- P2 (minor). Part 1's display $g\otimes|0\rangle^{\otimes(n-64)}$ needs $n\ge64$ (C6). Fine if the card says "on $n\ge64$ qubits", as my brief quotes it.
- P3 (presentation). The proof of part 2 does not say why $g$ has rank $\le3$ or how vectors on $n<N_0$ qubits are handled; both are one line (C5, C7).
- P4 (process). I could not open the card file itself (no file-listing tool in this session); my comparison is against the candidate statement in Section 4 of `README.md#01-agent-triples` and the phrase quoted in the brief.

### Required fixes

1. In `README.md#01-agent-triples`, Theorem R3D: make $3\epsilon_1<1$ and $\frac{11}3\epsilon_2<1$ standing hypotheses (or restrict "otherwise" to "$d_{12}\le D-1$ and $\min(d_{13},d_{23})\le D'-1$"). If the card's Statement quotes Theorem R3D with the same "otherwise", it must be superseded; if it states only Corollary R3D' (as the Section 4 candidate does), no card change.
2. Coordinator: confirm the card's Statement restricts part 1 to $n\ge64$ (or says "$g$ on at most $\min(n,64)$ qubits").

### Optional fixes

- Part 2: add "the reduced $g$ is a combination of the three restricted states, so $\chi(g)\le3$; vectors on fewer than $N_0$ qubits are padded by (P0)".
- Case 2 needs only $d_{13}\ge D'$ for PS; say that $d_{23}\ge D'$ is there so that case 3 is the complement.
- Note that part 2 can take $N_0=64$ when $\mu_3<0.27$ (from part 1), and that otherwise $N_0$ depends on $\frac3{11}-\mu_3$.
- Cite PS's radius as an upper bound ($R=D-1$, not $R=d_{12}$), to match $\epsilon_2$.

### Novelty

I know of no published fidelity floor or finiteness reduction for stabilizer rank three; the literature (Bravyi et al. on extent and fidelity, the aligned-state multiplicativity results) treats products and alignment, not low-rank floors. The result is a straightforward combination of the triple normal form (S46820), the parallel-sum bound (S46822) and the rank-two floor (S43190); its content is that the only infinite family is the separated one, whose limit is $\frac3{11}$. Modest but genuinely new as far as I can tell; it settles nothing about $\mu_3$ itself.

### Verdict

The card statement (Corollary R3D': part 1 with $D=14$, $D'=50$, $N\le64$ on $n\ge64$ qubits; part 2 the dichotomy with attainment) is proved, given S46820, S46822 and S43190. The defect of Theorem R3D's "otherwise" clause is fixable and is not used.

Verdict: Correct

# 06-referee-s46824

## Referee report: S46824

Referee of card S46824 against `attacks/auto-S43021-rank-three-fidelity/README.md#01-agent-triples`, Section 3.4 (Proposition Q4).

### Summary

The proof of Proposition Q4 is correct and complete up to two places where a short step is
left implicit (the dimension count behind the product form of $V'$, and the passage from a
product of stabilizer states to a split of Lagrangians). Both are routine and I fill them in
below. The $n=2,3$ checks and the distances in the Scope paragraph are right. The card
statement matches what is proved.

### Checks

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

### Problems

None that affect correctness. Two steps are compressed (C3, C7). The Description of the card
says the spans are "covered by the near-orthogonality bound of S46822" (Corollary NO of the
proof file); that is outside the Statement and I did not referee S46822 or Corollary NO.

### Required fixes

None.

### Optional fixes

- O1. In the first bullet of the proof, write the dimension count: "the sum
  $(L_1\cap V')+(L_2\cap V')$ is direct since $L_1\cap L_2=0$ and has dimension $\frac12\dim V'+\frac12\dim V'=\dim V'$,
  so it equals $V'$". As written, "As $L_1\cap L_2=0$" reads as if that alone sufficed.
- O2. In the state-version paragraph, add that the factors of a product stabilizer state are
  stabilizer states and that the Lagrangian of a product is the direct sum of the factors'
  Lagrangians (one line, e.g. via (P)).
- O3. Remark that orthogonality of $V',V''$ enters only through the half-dimension step; the
  $J$- and $N$-invariance steps use only the direct-sum decompositions. (This is why the
  quadruple fails to split for every $V'$, not only for qubit-coordinate splits.)

### Novelty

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

### Verdict

The statement on the card is proved. Optional fixes O1-O3 improve exposition only.

Verdict: Correct
