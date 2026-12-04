# Referee reports

Each section below is one referee's report, moved here unchanged by `scripts/consolidate_round.py` (only the heading levels were shifted).

# 03-referee-s46340

Verdict: Correct

## Referee report on S46340

Referee: fresh-context agent, 2026-12-04. Proof checked: `attacks/auto-S44540-subcube-lists/README.md#02-three-missing-points`.

### Required fixes

None.

### Optional fixes

1. Corollary proof: the chain $1=\sum_ic_i\langle u|b_i\rangle\le\dots$ compares a complex sum with a real number. Write $1=|\sum_ic_i\langle u|b_i\rangle|\le\dots$ (the sum equals $1$, so this is only notation).
2. Card Description, item 2: "Its support is affine, so it contains $e_1+e_2$" is right (an affine subspace is closed under $x+y+z$, and $0+e_1+e_2=e_1+e_2$), but the README argues via "contains $0$, so linear", which is also what makes the step $e_1+e_2,\ e_1+e_2+e_j\Rightarrow e_j$ work. Saying "linear" in the Description as well would match the proof.
3. Item 3 is vacuous-looking for small $n$ ($3k2^{-n}=3/2$ at $n=2$), since $\lambda_{\min}\le1$ always. Not wrong; the content is asymptotic.
4. "Consequently ... once $k$ is large": $k$ runs only over $k\equiv2\pmod 3$. Harmless for both questions, which quantify over all lists; "for $k=3n-4$ large" would be more exact.
5. Description, last bullet ("Two letters per qubit do not suffice ... [[S44380]]"): I did not open S44380 and did not check this claim.

### What I checked

**Item 1 (partition, count, letters).** $A_i$ ($i\ge3$) forces $x_1=x_2=0$; $B_j$ forces $x_1=1$; $C_j$ forces $x_1=0,x_2=1$. So the three families are disjoint. Inside a family the piece is fixed by the least index ($\ge3$ for $A,C$, $\ge2$ for $B$) of a coordinate equal to $1$, so pieces are disjoint. Every $x\notin\{0,e_1,e_2\}$ falls in exactly one piece by the three cases of Lemma 1, and $0,e_1,e_2$ lie in none. Counts: $(n-2)+(n-1)+(n-2)=3n-5$ pieces, all nonempty proper subcubes, so $k=3n-4$ states with pairwise distinct supports, hence distinct rays. A coordinate fixed to $a$ contributes $|a\rangle$, a free one $|{+}\rangle$, and the normalisation is $2^{-f/2}=|Q|^{-1/2}$: the letter description is right. Hand check: $n=2$ gives the single piece $B_2=\{11\}$; $n=3$ gives $A_3=\{001\}$, $B_2=\{110,111\}$, $B_3=\{101\}$, $C_3=\{011\}$, complement $\{000,100,010\}$.

**$u\in W$ and $\dim W$.** $\mathbf 1_{\mathbb F_2^n}=\sum_P\mathbf 1_P+g$, so $W=\mathrm{span}\{\mathbf 1_P\}\oplus\mathbb Cg$, orthogonal, with $3n-5+1=3n-4=k$ nonzero orthogonal generators. So $\dim W=k$ and the list is a basis. $u=g/\sqrt3$ is a unit vector.

**Item 2 (support argument).** Elements of $W$ are exactly the functions constant on each piece and on $\{0,e_1,e_2\}$, so a state $s\in W$ takes one value $c$ on $\{0,e_1,e_2\}$, and $\langle u|s\rangle=\sqrt3\,c$. The standard form (Dehaene–De Moor; also the S0001 Description) applies to all complex stabilizer states: support an affine subspace, amplitude $\text{const}\cdot i^{\ell(x)}(-1)^{q(x)}$ on it, so constant modulus. With $c\ne0$ the support contains $0$, hence is linear, contains $e_1+e_2\in B_2$, hence (constancy on $B_2$) all of $B_2\ni e_1+e_2+e_j$, hence every $e_j$ ($j\ge3$), hence $\mathbb F_2^n$. Then $|c|=2^{-n/2}$ and $|\langle s|u\rangle|^2=3\cdot2^{-n}$. The set of values is $\{0,3\cdot2^{-n}\}$, and $|{+}\rangle^{\otimes n}\in L\subseteq W$ gives $|\langle{+}^n|u\rangle|^2=(3\cdot2^{-n/2})^2/3=3\cdot2^{-n}$, so the max exists and equals $3\cdot2^{-n}$. With $n=(k+4)/3$ this is $3\cdot2^{-(k+4)/3}$.

**Hand enumeration at $n=2,3$.** $n=2$: $W=\mathrm{span}\{|11\rangle,g\}$; states $a|11\rangle+bg$ need $a=0$ or $a=\pm b$ (phases constant on $00,10,01$ kill the linear $\mathbb Z_4$ terms), giving $|11\rangle$, $|{+}{+}\rangle$, $\mathrm{CZ}|{+}{+}\rangle$: 3 states, max overlap $3/4$. $n=3$: 3 point states, $|11{+}\rangle$, $3\times4$ two-point states on pairs of singletons, no size-4 affine unions of blocks, and 8 full-support states (phase $i^{a_3x_3}(-1)^{b_{12}x_1x_2+b_{13}x_1x_3+b_{23}x_2x_3}$ with $a_3$ forced by constancy on $B_2$): 24 states, max overlap $3/8$. Both agree with the Evidence ($3$, $24$; $0.75$, $0.375$). I did not check $n=4,5$.

**Item 3.** For a basis $b_1,\dots,b_D$ of unit in-span stabilizer states, $u=\sum c_ib_i$, $1=c^*Gc\ge\lambda_{\min}\|c\|^2$, and by Cauchy–Schwarz with item 2, $1\le\|c\|^2\cdot3D2^{-n}$. So $\lambda_{\min}\le3D2^{-n}$ with $D=\dim W=k$. Correct; such bases exist (the list itself).

**The two questions.** IN-FID ([[S44540]]): $k$ unit stabilizer states with span $W$, every unit $u\in W$ needs an in-span stabilizer state with fidelity $\ge A^{-1}k^{-C}$. Here $k=3n-4$, the states are product (hence stabilizer) states, and $F_W(u)=3\cdot2^{-(k+4)/3}<A^{-1}k^{-C}$ for large $k$, for every $A,C$. IN-SPAN ([[S43822]]): $W$ is spanned by $k$ stabilizer states (and by no fewer, as $\dim W=k$), and every in-span stabilizer basis has $\lambda_{\min}\le3k2^{-(k+4)/3}<A^{-1}k^{-C}$ for large $k$. "Lying in $W$" is used in the same sense as the questions (element of the subspace). Both negative answers follow.

**Description claims.** Extent of $u$: $u=3^{-1/2}(|0\rangle+|e_1\rangle+|e_2\rangle)$, so $\xi(u)\le(3/\sqrt3)^2=3$. Correct. $\{\psi_P\}\cup\{|0\rangle,|e_1\rangle,|e_2\rangle\}$ has $3n-5+3=3n-2$ orthonormal stabilizer states whose span contains $W$, matching the frame notion of HF ([[S43742]]: a superspace spanned by a well-conditioned stabilizer list). By Cauchy–Schwarz every $v\in W$ then has extent at most $(3n-2)\|v\|^2$, so the example indeed says nothing against [[S42120]] or HF. The reductions listed as having false hypotheses each assume IN-SPAN or IN-FID: S43823 and S44222 assume IN-SPAN, S44541 and S45381 assume IN-FID, S44542 assumes IN-SPAN (per the S44540 dossier). Correct. That cheap decompositions of $u$ need states outside $W$ also holds quantitatively: by [[S45380]] the in-span extent of $u$ is $1/F_W(u)=2^n/3$.
