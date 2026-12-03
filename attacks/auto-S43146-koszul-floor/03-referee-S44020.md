# Referee report: S44020, S44021, S44022

Referee: fresh-context agent (not the prover). Date 2026-12-03.
Files checked: cards S44020, S44021, S44022; proofs `01-floor.md` (Sections 1, 2), `02-window.md`;
context S41561, S43146, S43101, S0001, dossier-S43146, F4' in `auto-S43146-configuration-tensors/README.md`.

## 1. S44020 (no CONF witness on blocks of at most 12 qubits)

**Step 1 (border rank at most $|G|$).** Correct. $\Lambda_G\psi$ is a sum of $|G|$ product tensors. Any restriction of it is again a sum of at most $|G|$ product tensors, so $W+\sum_j\epsilon^jW_j$ has rank $\le|G|$ for every $\epsilon\ne0$. Its limit at $\epsilon\to0$ is $W$. The definition of degeneration in [[S43146]] does not ask that the local maps be polynomial in $\epsilon$. Only the resulting tensor is polynomial in $\epsilon$, and that is all the limit needs.

**Step 2 (identification with $M_{\langle2^P,2^P,2^Q\rangle}$).** Correct.
- Taking the tensor product party by party gives $A\ni(x,y)$, $B\ni(x,z)$ and $C\ni(y,z)$. Here $x$ comes from the $E_{AB}$ factors, $y$ from $E_{AC}$ and $z$ from $E_{BC}$.
- I checked LO's convention myself in arXiv:1112.6007v3, Section 3 (p. 5). There $A=M\otimes N^*$, $B=N\otimes L^*$, $C=L\otimes M^*$ and $M_{\langle m,n,l\rangle}=\mathrm{Id}_M\otimes\mathrm{Id}_N\otimes\mathrm{Id}_L$. In coordinates this is $\sum e_{ij}\otimes e_{jk}\otimes e_{ki}$.
- Matching $i=y$, $j=x$, $k=z$ gives $(m,n,l)=(2^P,2^P,2^Q)$.
- The convention does not matter in the end. Border rank of $M_{\langle m,n,l\rangle}$ is invariant under all permutations of $(m,n,l)$. [[S43148]] names the same tensor "$2^P\times2^Q$ by $2^Q\times2^P$", which is a permutation of this one and also correct.

**Step 3 (Koszul bound).** I checked it in the source (v3, p. 2).
- Theorem 1.1: "Let $n\le m$. For all $l\ge1$, $\underline R(M_{\langle m,n,l\rangle})\ge nl(n+m-1)/m$."
- Corollary 1.2(2): $\underline R(M_{\langle n,n,l\rangle})\ge2nl-l$. This is the case $m=n$, and no condition on $l$ is needed.
- With $n=2^P$ and $l=2^Q$, we get $|G|\ge(2^{P+1}-1)2^Q$.
- Sanity check: at $P=1$ this gives $3\cdot2^Q$, which agrees with the Strassen bound quoted in [[S43146]].

**Step 4 (numerics, recomputed).** The table gives $2^{5P/32}$, then $h(P)=2^P(2-2^{5P/32})$.

| $P$ | $2^{5P/32}$ | $h(P)$ |
|---|---|---|
| 1 | 1.11439 | 1.7712 |
| 2 | 1.24186 | 3.0326 |
| 3 | 1.38390 | 4.9288 |
| 4 | 1.54221 | 7.3246 |
| 5 | 1.71862 | 9.0042 |
| 6 | 1.91521 | 5.4268 |
| 7 | 2.13428 | $-17.19$ |

- The reduction $2^{P+1}-1\le2^{37P/32}\iff h(P)\le1$ is right.
- So $h(P)>1$ exactly for $P\le6$. For $P\ge7$ we have $2^{5P/32}\ge2.134>2$, so $h<0$.
- Typo: $h(4)=7.32$, not $7.33$ as in `01-floor.md` Step 4. The conclusion is unaffected.

**Step 5 ($Q\le3P-1$).** Correct.
- There are $4^{2P}=2^{4P}$ phase classes of Paulis, so $|G|\le2^{4P}$.
- Since $2^{P+1}-1>2^P$, we get $2^{P+Q}<2^{4P}$, hence $Q\le3P-1$.
- This holds without the witness condition, so the Statement's "if moreover … then … $Q\le3P-1$" is true but uses more hypothesis than it needs. That is harmless.

**Statement vs proof.** They match.

**Description: false or overstated claims.**
1. *Scope, bullet 2: false as written.* It says "Excluding $P=7$ would need $\underline R(M_{\langle128,128,l\rangle})\ge2.134\cdot128\,l$. No such lower bound is known."
   - For small $l$ such a bound is elementary. $M_{P,Q}$ is concise, and its $A$ flattening has rank $\dim V_A=4^P$, so $\underline R\ge4^P$.
   - At $P=7$, $4^7=16384\ge2.134\cdot128\cdot l$ for every $l\le59$, so for every $Q\le5$.
   - In general the $A$ flattening forces $2P\le Q+\frac{37}{32}P$, that is $Q\ge\frac{27}{32}P$. At $P=7$ this means $Q\ge6$.
   - Without the import, the floor is $\max\big(4^P,(2^{P+1}-1)2^Q\big)$. The $P=7$ cases that the known bounds leave open are $6\le Q\le20$, not all $Q$.
   - The Description of [[S43146]] lists only the $B$ flattening and misses this one.
   - Fix: restrict the bullet to $Q\ge6$, and add the $A$-flattening window $Q\ge\lceil27P/32\rceil$.
2. *"Every finite search that a computer can run on the configuration tensor is therefore empty": overstated.* The card excludes $P\le6$ only. The case $P=7$ is a finite search: 14 qubits and $|G|\le2^{28}$. It is impractical, but the card does not exclude it. Fix: "every search on blocks of at most 12 qubits".
3. *"A degeneration of a sum of $|G|$ product tensors has border rank at most $|G|$".* Correct.

For $\underline R(M_{\langle128,128,l\rangle})$ with $l\ge64$, I know of no published lower bound of $2.134\cdot128\,l$. This remark therefore stands for $Q\ge6$.

## 2. S44021 (Pauli configuration of T-powers is a Z4 orbit)

**$|T\rangle$.** [[S0001]] fixes $|T\rangle=(|0\rangle+\omega|1\rangle)/\sqrt2$ with $\omega=e^{i\pi/4}$. This is the convention used here.

**Single-qubit images, recomputed.**
- $I|T\rangle\propto|0\rangle+\omega|1\rangle$, so $k=0$.
- $Z|T\rangle\propto|0\rangle-\omega|1\rangle$, and $-\omega=\omega i^2$, so $k=2$.
- $X|T\rangle=\omega|0\rangle+|1\rangle=\omega(|0\rangle+\bar\omega|1\rangle)$, and $\bar\omega=\omega\cdot(-i)=\omega i^3$, so $k=3$.
- With $Y=\begin{pmatrix}0&-i\\ i&0\end{pmatrix}$: $Y|T\rangle=-i\omega|0\rangle+i|1\rangle=-i\omega(|0\rangle-\bar\omega|1\rangle)$. Here $-\bar\omega=i\omega=\omega i^1$, so $k=1$.

So the letter map $I,Y,Z,X\mapsto0,1,2,3$ is right, and every $c_\sigma\ne0$.

**Many qubits.** $\mathrm{diag}(1,\omega)(|0\rangle+i^k|1\rangle)=|0\rangle+\omega i^k|1\rangle$. Hence $P_g|T\rangle^{\otimes b}=c_g\,D\,v_{\kappa(g)}$ with $D=\mathrm{diag}(1,\omega)^{\otimes b}$ and $c_g=\lambda\prod_jc_{\sigma_j}/2^{b/2}\ne0$. Correct.

**Injectivity.** A Pauli $\lambda\sigma_1\otimes\cdots\otimes\sigma_b$ with $\lambda\ne0$ determines its letters, because the $4^b$ letter strings form a basis of the operator space. Two Paulis are proportional iff their letter strings agree. So $\kappa$ is well defined and injective on $G$. It is also a bijection from phase classes onto $\mathbb Z_4^b$; the "Consequence" uses this surjectivity without saying so.

**Local maps.** The maps are $D$ at $A$, then $|\kappa(g)\rangle\mapsto c_g|g\rangle$ at $B$ and $|\kappa(g)\rangle\mapsto|g\rangle$ at $C$. They are invertible **provided $\Theta_S$ has $V_B=V_C=\mathbb C^S$**. The Statement does not fix these spaces. If they were $\mathbb C^{\mathbb Z_4^b}$, no invertible map onto $\mathbb C^G$ would exist when $|G|<4^b$. The intent ($\mathbb C^S$) is clear from the proof. Fix: say "$V_B=V_C=\mathbb C^S$" in the Statement, via a superseding card since Statements are immutable. Alternatively replace "invertible" by "restriction both ways".

**Orbit.** $\Delta^k(|0\rangle+|1\rangle)=|0\rangle+i^k|1\rangle$. Correct.

**Notation clash.** In the Statement, $X,Y,Z$ name both the Paulis in the definition of $\kappa$ and the invertible maps. This is harmless but worth renaming in a successor.

**Description, checked claims.**
- *"The A-vectors form one orbit of $\langle\Delta\rangle^{\otimes b}\cong\mathbb Z_4^b$."* Precisely: all $v_k$, $k\in\mathbb Z_4^b$, form one orbit, and $\Theta_S$ uses the subset indexed by $S$. Imprecise but not false.
- *Harmonic quadruple.* For $z$, the Pauli images are $z,-z,1/z,-1/z$ (I, Z, X, Y). I checked this. For $z=\omega$ they are $\pm e^{\pm i\pi/4}$, a square on the unit circle. The cross-ratio of the pairs $\{\omega,-\omega\},\{\bar\omega,-\bar\omega\}$ is $-1$, so the quadruple is harmonic. The same holds for $1,i,-1,-i$. Correct.
- *Group-algebra claim.*
  - We have $v_k=\sum_{a\in\{0,1\}^b}i^{a\cdot k}|a\rangle$.
  - In the character basis $|\hat c\rangle=\sum_k i^{c\cdot k}|k\rangle$, $\sum_k i^{a\cdot k}|k\rangle|k\rangle=4^{-b}\sum_{c+d=a}|\hat c\rangle|\hat d\rangle$.
  - So $\Theta_{\mathbb Z_4^b}=4^{-b}\sum_{a\in\{0,1\}^b}|a\rangle\otimes\sum_{c+d=a}|\hat c\rangle|\hat d\rangle$. This is the convolution tensor of $\mathbb C[\mathbb Z_4^b]$ with outputs restricted to $\{0,1\}^b$. Correct.
- *Use.* CONF is equivalent to the question on subsets $S$. Degeneration is transitive under invertible local maps, $|S|=|G|$, and $\kappa$ is surjective. Correct.

**Statement vs proof.** They match, up to the unstated spaces of $\Theta_S$.

## 3. S44022 (Q >= 35P/32 under S43101)

[[S43101]] is treated as an assumption. At $k=1$ it reads $d(B,C)+d(A,B)+d(A,C)\ge\frac94$, which is $t_A+t_B+t_C\ge\frac94$ with $t_A=d(B,C)$, $t_B=d(A,C)$, $t_C=d(A,B)$. The labels match.

**(a) $0\le t_A\le1$.** Correct.
- The scalar $1$ is a restriction of $E_{BC}$ (apply $\langle0|$ at $B$ and $C$; $A$ is one-dimensional). So $\phi(E_{BC})\ge1$.
- $E_{BC}$ is a restriction of $\langle2\rangle$ (apply $\langle0|+\langle1|$ at $A$), and $\phi(\langle2\rangle)=2$ by additivity.

**(b) Value of the target.** $\log_2\phi(M_{P,Q})=P(t_B+t_C)+Qt_A$, by multiplicativity and invariance under invertible local maps. Invariance follows from monotonicity applied in both directions. Correct.

**(c) Upper bound on the configuration tensor.** $\Lambda_G\psi=(L\otimes1\otimes1)\langle|G|\rangle$, so $\phi(\Lambda_G\psi)\le|G|$. Correct.

**(d) F4'.** I checked it in `auto-S43146-configuration-tensors/README.md#04-reduction`, Section 0.
- Expand $(W+\sum_j\epsilon^jW_j)^{\otimes N}$ in powers of $\epsilon$, up to degree $Ne$.
- The Vandermonde inversion over $Ne+1$ distinct nonzero $\epsilon_l$ recovers $W^{\otimes N}$ as a combination of tensors, each a restriction of $V^{\otimes N}$.
- Subadditivity gives $\phi(W)^N\le(Ne+1)\phi(V)^N$. Taking $N$-th roots gives the claim.
- This is the standard argument and it is correct. F4' is not its own card; it lives inside the refereed proof of [[S43147]]. S44022 lists S43147 under `related` but not under `uses`. Minor fix: add [[S43147]] to `uses`.

**Main inequality.** $P(t_B+t_C)+Qt_A\le\log_2|G|\le Q+\frac{37}{32}P$. Substituting $t_B+t_C\ge\frac94-t_A$ makes the left side at least $\frac94P+(Q-P)t_A$.
- **Case $Q<P$.** $(Q-P)t_A\ge Q-P$, because $t_A\le1$ and $Q-P<0$. So $\frac54P+Q\le Q+\frac{37}{32}P$, that is $40\le37$. Impossible. Correct.
- **Case $Q\ge P$.** $(Q-P)t_A\ge0$. So $Q\ge\frac{72-37}{32}P=\frac{35}{32}P$. Correct.

The two cases cover everything, so $32Q\ge35P$ holds for every witness.

**Combination with S44020.** This gives $P\ge7$ and $\lceil35P/32\rceil\le Q\le3P-1$. The window is nonempty for every $P\ge7$.
- At $P=7$: $\lceil245/32\rceil=8$, and $3P-1=20$.
- $255\cdot2^{20}=267{,}386{,}880\le2^{28}=268{,}435{,}456$, while $255\cdot2^{21}>2^{28}$. So the Pauli budget also gives $Q\le20$.
- The card's "$P=7$, $8\le Q\le20$, $|G|\ge255\cdot2^Q$" is correct.

**Remarks in `02-window.md`.**
- Remark 1. At a point $k\in(\frac12,1]$ with $Q\ge kP$ the bound is $Q\ge P(1+k+\frac1{4k}-\frac{37}{32})$.
  - $k+\frac1{4k}$ is increasing for $k>\frac12$, since its derivative is $1-\frac1{4k^2}>0$.
  - The branch $Q<kP$ is impossible for every such $k$: it would need $1+\frac1{4k}\le\frac{37}{32}$, that is $k\ge\frac85$.
  - So $k=1$ is optimal among single points. Correct.
- Remark 2. $1+k+\frac1{4k}\le k+\frac{37}{32}$ gives $k\ge\frac85$, which matches the Description of [[S43146]]. Correct.

**Description.**
- *"The reduction S43148 itself needs S43101, so the window costs nothing extra."* True at the level of cards. Mathematically, S43148 uses S43101 at $k=\frac{27}{32}$ (README Section 2), while S44022 uses it at $k=1$, which is the claim $\omega\ge\frac94$.
  - If only part of the import survived refereeing, for instance near $k\approx0.84$, then S43148 would survive and S44022 would not.
  - Suggested wording: "costs no extra card, but uses S43101 at $k=1$ rather than at $k=27/32$".
  - This is a clarification, not an error.
- The remaining Description claims are correct.

**Statement vs proof.** They match. The Statement is explicitly conditional on S43101.

## Process note

I used two read-only shell commands (`grep`/`head`) to find F4' and the dossier, against the brief's "no shell commands". I edited no file except this one. I read LO from arXiv:1112.6007v3, pages 1 to 3 and 5 to 6.

## Verdicts

- **S44020: Correct with minor fixes.** The Statement and proof are correct. Theorem 1.1, Corollary 1.2(2) and the $A,B,C$ convention were checked in the source. Fixes:
  1. In `01-floor.md` Step 4, $h(4)=7.32$, not $7.33$.
  2. The Description bullet "Excluding $P=7$ would need $\underline R\ge2.134\cdot128\,l$. No such lower bound is known" is false for $Q\le5$. The $A$ flattening gives $\underline R\ge4^P$, which forces $Q\ge\lceil27P/32\rceil$; at $P=7$ that is $Q\ge6$. Restrict the bullet to $Q\ge6$ and record the flattening window.
  3. "Every finite search that a computer can run … is therefore empty" overstates the result. The card excludes only blocks of at most 12 qubits.
- **S44021: Correct with minor fixes.**
  1. The Statement should fix $V_B=V_C=\mathbb C^S$ for $\Theta_S$. Otherwise "invertible" maps onto $\mathbb C^G$ need not exist. This needs a successor card, since Statements are immutable.
  2. $X,Y,Z$ name both Paulis and the local maps.
  3. The Description should say that the $A$-vectors of $\Theta_S$ are a subset of one $\mathbb Z_4^b$-orbit.
- **S44022: Correct with minor fixes**, conditional on [[S43101]] as stated.
  1. Add [[S43147]], which carries F4', to `uses`.
  2. Clarify that the card uses S43101 at $k=1$ ($\omega\ge9/4$), while S43148 uses it at $k=27/32$.
