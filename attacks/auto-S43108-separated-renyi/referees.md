# Referee reports

Each section below is one referee's report, moved here unchanged by `scripts/consolidate_round.py` (only the heading levels were shifted).

# 02-referee-s46860

## Referee report: S46860

Referee of S46860 (independent of the prover). Proof read: `attacks/auto-S43108-separated-renyi/README.md#01-agent-renyi`, Section 0 and Sections 1.1-1.2.

### Summary

The card has four parts. Part 1 is a Clifford normal form for two stabilizer codes, Part 2 is the far-sum bound (Theorem F), Part 3 is the corollary for $g\in\mathcal C_A$, $h\in\mathcal C_B$, and Part 4 is the limit $a\to\infty$ together with the weight minimisation. I re-derived each step independently. All four parts are proved as stated. The only issues are an implicit hypothesis in Part 3 ($g,h\ne0$; $\rho\ge1$ or the trivial case $\rho=0$) and some minor normalisation remarks. The normalisation of $\Psi_2$ ($2^{-n}\sum_P x_P^4$ over the $4^n$ Hermitian Paulis) agrees with S41400.

### Checks

**Part 1 (Lemma 1.1).**
- Dual families. A bilinear map $K_A\times K_B\to\mathbb F_2$ of rank $\rho$ has $z_1..z_\rho\in K_A$ and $x_1..x_\rho\in K_B$ with $\omega(z_i,x_j)=\delta_{ij}$ (take a $\rho\times\rho$ invertible minor and change basis). The $z_i$ span an isotropic space, the $x_j$ do too, and the cross Gram matrix is the identity. So $V=\mathrm{span}(z,x)$ has dimension $2\rho$, the form on it is the standard symplectic form, and $\mathbb F_2^{2n}=V\oplus V^\perp$.
- Splitting. $K_A\cap V$ is isotropic in $V$ and contains the Lagrangian $\mathrm{span}(z)$ of $V$, so the two are equal. For $u\in K_A$ we have $\omega(u,z_i)=0$ automatically. So $u\in V^\perp$ iff $\omega(u,x_j)=0$ for all $j$. The map $u\mapsto(\omega(u,x_j))_j$ restricted to $\mathrm{span}(z)$ is a bijection onto $\mathbb F_2^\rho$, which gives $K_A=\mathrm{span}(z)\oplus(K_A\cap V^\perp)$. The same argument gives $K_B$. Both checked.
- Clifford. By Witt, a symplectic basis of $V^\perp$ together with $(z_i,x_i)$ is a symplectic basis of $\mathbb F_2^{2n}$, and every symplectic map lifts to a Clifford up to Pauli signs. The complement of the last-register Paulis is the set of Paulis supported on the first $n-\rho$ qubits, so $K_A\cap V^\perp$ and $K_B\cap V^\perp$ go to the first register.
- Codes, not just states. The signed group $S_A$ has exactly one element over each $u\in K_A$, since $-I\notin S_A$. The element over $u_1+u_2$, with $u_1\in K_A\cap V^\perp$ and $u_2\in\mathrm{span}(z)$, is the product of the elements over $u_1$ and $u_2$. After $U_0$ the group is therefore a direct product $S_A'\times\langle\pm Z_{n-\rho+1},..,\pm Z_n\rangle$. Here $S_A'$ is a signed abelian group on the first $n-\rho$ qubits that does not contain $-I$, and its unsigned part has dimension $\dim K_A-\rho$. Its joint $+1$ space is $\mathcal C_A'\otimes|b\rangle$ with $b\in\mathbb F_2^\rho$ read off from the $Z$-signs. So $\mathcal C_A'$ is a stabilizer code with the right group, and $\dim\mathcal C_A'=\dim\mathcal C_A$. The same holds for $B$ with $X$-signs.
- Sign fixes. Applying $X$'s on the last register flips $Z$-signs, commutes with every $\pm X_j$, and does not touch the first register. Applying $Z$'s then fixes the $X$-signs without disturbing the $Z$-signs. A Clifford followed by a Pauli is a Clifford, and one $U$ serves both codes. Correct.

**Part 2 (Theorem F).**
- Matrix elements: $\langle0|I|{+}\rangle=\langle0|X|{+}\rangle=\langle0|{+}\rangle=2^{-1/2}$, $\langle0|Z|{+}\rangle=\langle0|{-}\rangle=2^{-1/2}$, and $\langle0|Y|{+}\rangle=-i2^{-1/2}$. So $\langle0^a|B|{+}^a\rangle=2^{-a/2}(-i)^{\#Y(B)}$. Since $B$ and $A$ are Hermitian, the two cross terms are complex conjugates of each other, and their sum is $2^{1-a/2}\mathrm{Re}((-i)^{\#Y}\gamma_A)$. The diagonal factors are $[B\in\{I,Z\}^a]$ and $[B\in\{I,X\}^a]$. The phase convention $i^{a\cdot b}X^aZ^b$ factorises over the split, and fourth powers kill signs anyway. Correct.
- Restriction. The sets $\{I,Z\}^a\setminus\{I\}$ and $\{I,X\}^a\setminus\{I\}$ are disjoint, each of size $2^a-1$, which gives $2(2^a-1)$ strings. On them $\#Y=0$, so $x=\alpha_A+\varepsilon_A$ or $x=\beta_A+\varepsilon_A$, real. The prefactor is $2^{-n_c-a}(2^a-1)=(1-2^{-a})2^{-n_c}$. Correct.
- $N_4(\varepsilon)$. We have $|\varepsilon_A|\le2^{1-a/2}|\gamma_A|$. By (P), $2^{-n_c}\sum_A|\gamma_A|^2=w_gw_h$, and $|\gamma_A|\le\sqrt{w_gw_h}$. So $N_4(\gamma)\le\sqrt{w_gw_h}$ and $N_4(\varepsilon)\le2\epsilon\sqrt{w_gw_h}\le\epsilon W$ by AM-GM. Correct.
- Minkowski. $N_4(\alpha)=w_g\psi_g^{1/4}$ because $\alpha_A=w_gx_A(\hat g)$. The reverse triangle inequality gives $N_4(\alpha+\varepsilon)^4\ge(w_gc_g-\epsilon W)_+^4$. Correct.
- Holder. With $t=w_g/W$: $u/c_g+v/c_h=1-\epsilon(c_g^{-1}+c_h^{-1})=\Lambda$, and $c^{-4/3}=\psi^{-1/3}$, $c^{-1}=\psi^{-1/4}$. Suppose $\Lambda\le0$: the right side is $0$. Suppose $\Lambda>0$: then $u$ and $v$ cannot both be negative. If $u,v\ge0$, Holder with exponents $(4,4/3)$ gives $u^4+v^4\ge\Lambda^4(\psi_g^{-1/3}+\psi_h^{-1/3})^{-3}$. If $u<0$, then $v>c_h\Lambda>0$ and $v^4\ge c_h^4\Lambda^4=\Lambda^4(\psi_h^{-1/3})^{-3}\ge\Lambda^4(\psi_g^{-1/3}+\psi_h^{-1/3})^{-3}$. The case $v<0$ is symmetric. Correct.
- $W$. $\|f\|^2=W+2^{1-a/2}\mathrm{Re}\langle g|h\rangle$ and $|2^{1-a/2}\langle g|h\rangle|\le2\epsilon\sqrt{w_gw_h}\le\epsilon W$. So $1\le(1+\epsilon)W$. Correct.

**Part 3.** $Ug=g'\otimes|0^\rho\rangle$ with $\|g'\|=\|g\|$, and similarly for $h$. $\Psi_2$ is Clifford invariant and multiplicative, and $\Psi_2(|0^\rho\rangle)=1$ (S41400(1)). So $\Psi_2(g/\|g\|)=\Psi_2(\hat g')$, the same holds for $h$, and $\Psi_2(f)=\Psi_2(Uf)$. Part 2 then applies to $Uf$ with $n_c=n-\rho$, $a=\rho$, and the same $W$, $\psi_g$, $\psi_h$. This needs $g,h\ne0$, so that $\psi$ is defined, and $\rho\ge1$. At $\rho=0$ the bound still holds but is trivial: the factor $1-2^0=0$, and $W\ge\frac12$ by the same Cauchy-Schwarz argument.

**Part 4.**
- Limit. Split the strings $B$ into three groups.
  - $B=I$: at most $2^{-a}$ for a unit vector, since $2^{-n_c}\sum_A\mathrm{tr}(A\rho_c)^2=\mathrm{tr}\rho_c^2\le1$ and $|x|\le1$.
  - $B$ outside $\{I,Z\}^a\cup\{I,X\}^a$: at most $2^{-n_c-a}\cdot4^a\cdot16\cdot2^{-2a}\sum_A|\gamma_A|^4\le16w_g^2w_h^2 2^{-a}$.
  - The kept strings: exactly $(1-2^{-a})[N_4(\alpha+\varepsilon)^4+N_4(\beta+\varepsilon)^4]\to w_g^4\psi_g+w_h^4\psi_h$, because $N_4(\varepsilon)\le\epsilon\to0$ and Minkowski holds in both directions.

  Normalising multiplies by $\|f_a\|^{-8}$, and $\|f_a\|^{-8}\to1$. Correct.
- Minimisation. $F(w)=w_g^4\psi_g+w_h^4\psi_h$ is convex. Its stationary point is $w\propto\psi^{-1/3}$, $w_g=\psi_g^{-1/3}/S$, $S=\psi_g^{-1/3}+\psi_h^{-1/3}$. The value there is $S^{-4}(\psi_g^{-1/3}+\psi_h^{-1/3})=S^{-3}$. This is an interior global minimum. Correct.
- Sharpness. Choosing these weights with $\hat g,\hat h$ fixed, the family attains $S^{-3}$ in the limit. The right side of Part 2 also tends to $S^{-3}$.

**Check (ii), recomputed.** $f_6^-\propto|0^6\rangle-|{+}^6\rangle$, $c^2=1/(2-2/8)=4/7$, $W=8/7$.
- Bound: $\epsilon=\frac18$, $\Lambda=\frac34$, and $\frac{63}{64}\cdot\frac{4096}{2401}\cdot\frac{81}{256}\cdot\frac18=0.06642$.
- Exact value: $x_I=1$; $x=\frac37$ on the 126 kept strings; $x=\pm\frac17$ on the strings with $\#Y$ even outside the two sets, of which there are $(4^6+2^6)/2-127=1953$; $x=0$ on the rest. So $\Psi_2=2^{-6}(2401+126\cdot81+1953)/2401=227.5/2401=65/686=0.09475$.

So $0.0664\le0.0948$ is confirmed, and so is the S41480 value itself. Check (i) also recomputed: $x_Z=w+\sqrt{2ww'}$ and $x_Y=0$.

**Statement versus proof.** Parts 1, 2 and 4 match Lemma 1.1, Theorem F and the sharpness paragraph word for word. Part 3 is the composition checked above.

### Problems

1. Part 3 does not repeat the hypotheses $g,h\ne0$ (needed for $\psi_g,\psi_h$ to be defined) and $a=\rho\ge1$ from Part 2. Both are harmless. If $g=0$ or $h=0$ there is nothing to prove, and at $\rho=0$ the bound reads $\Psi_2\ge0$. They are still implicit.
2. In the sharpness paragraph, "$B=I$ term at most $2^{-a}$" is a statement about the normalised vector, while $f_a$ is not normalised. This is immaterial because $\|f_a\|\to1$.

### Required fixes

None that affect the statement's truth. For the record (successor card or History line, not a Statement edit): Part 3 should read "with $g,h\ne0$", and either add $\rho\ge1$ or note that the bound is trivial at $\rho=0$.

### Optional fixes

- In the proof of Theorem F, say explicitly that $\Lambda\le0$ makes the bound trivial and that $\Lambda>0$ rules out $u,v<0$ simultaneously.
- In Lemma 1.1, state that the signed group is a direct product over $\mathrm{span}(z)\oplus(K_A\cap V^\perp)$ because it has one element per unsigned vector. This is the step that makes $\mathcal C_A'$ a stabilizer code with group of dimension $\dim K_A-\rho$, so that $\dim\mathcal C_A'=\dim\mathcal C_A$.
- In Part 4, write $\Psi_2(f_a/\|f_a\|)=\Psi_2(f_a)\|f_a\|^{-8}$.

### Novelty

- Part 1 is a standard symplectic normal form for a pair of isotropic subspaces, essentially folklore (it is the mechanism behind the canonical form for pairs of stabilizer groups and stabilizer inner products). It needs no novelty claim.
- Parts 2 and 4 are elementary: a Pauli expansion, Minkowski and Holder. I do not know this exact two-cluster inequality for the stabilizer 2-Renyi moment in the literature, nor the cube-root parallel-sum formulation. Novelty was not checked against the literature.

### Verdict

All four parts are proved as stated, modulo the implicit nonvanishing of $g,h$ in Part 3.

Verdict: Correct

# 03-referee-s46861

## Referee report on S46861

Card: `ledger/cards/S46861-separated-induction-...md`
Proof: `attacks/auto-S43108-separated-renyi/README.md#01-agent-renyi`, Section 1.3 (definitions in Section 0).
Uses: S46860 (statement taken as given, refereed separately). Referee: independent, 2026-12-07.

### Summary

The card is a short and correct combination of S46860(3) with the induction hypothesis. I re-derived every
inequality in the proof of Theorem T. They hold in the right direction, and the choice of $a^*(k)$ is exact.
The Consequence about minimal counterexamples follows directly: at the least failing rank the hypothesis of
Theorem T holds exactly. The statement matches what is proved. I found no gaps. Two optional wording fixes follow.

### Checks

1. *Superadditivity.* For $p=C/3\ge1$ and $s,t\ge0$, $s^p+t^p\le(s+t)^p$ (the function $t^p/t$ is nondecreasing). So
   $\psi_g^{-1/3}+\psi_h^{-1/3}\le A^{1/3}(k_1^p+k_2^p)=A^{1/3}k^p\phi(x)$, and cubing and inverting gives
   $(\psi_g^{-1/3}+\psi_h^{-1/3})^{-3}\ge A^{-1}k^{-C}\phi(x)^{-3}$. This uses $\psi_g\ge A^{-1}\chi(\hat g)^{-C}\ge A^{-1}k_1^{-C}$, which
   needs $1\le\chi(\hat g)\le k_1<k$. That holds because $g\ne0$ and both parts are nonempty (see check 4).
2. *Convexity.* $\phi(x)=(1-x)^p+x^p$ is convex on $[0,1]$ for $p\ge1$. On $[0,\frac12]$ it therefore lies below the chord from
   $\phi(0)=1$ to $\phi(\frac12)=2^{1-p}$, and that chord is $1-2(1-2^{1-p})x=1-c_Cx$. This is the correct direction:
   convex means below the chord. At $x=\frac12$ the bound is an equality. For example $c_5=2(1-2^{-2/3})=0.7401$, as stated.
   $\phi$ is symmetric under $x\mapsto1-x$, so the WLOG $k_2\le k_1$ is harmless.
3. *$\phi^3\le\phi$.* On $[0,\frac12]$, $2^{1-p}\le\phi\le1$ (by convexity and symmetry), so $0<\phi\le1$ and $\phi^3\le\phi$.
   The goal $E\ge\phi^3$, where $E=(1-2^{-\rho})W^4\Lambda_+^4$, therefore follows from $E\ge1-c_Cx$.
4. *Reduction to S46860.* Put $g=\sum_{i\in I}c_is_i$ and $h=\sum_{j\in J}c_js_j$. Each $s_i$ is fixed by every element
   of the common signed group of $\{s_i\}_I$, so $s_i\in\mathcal C_I$ and $g\in\mathcal C_I$. Likewise $h\in\mathcal C_J$. The common
   signed group is an intersection of subgroups that do not contain $-I$, so it is a stabilizer group and the hull is
   a code. S46860(3) applies with $a=\rho$ once $g,h\ne0$ and $\rho\ge1$.
   - $\rho\ge a^*(k)>2\log_2(13/2)>5$, since $c_C<2$.
   - A bipartition with an empty part has hull the whole space ($K=0$), so its pairing rank is $0<a^*$. Both parts
     are therefore nonempty.
   - If $g=0$, then $f=h$ and $\chi(f)\le|J|<k$, so the hypothesis gives $\Psi_2(f)\ge A^{-1}\chi(f)^{-C}\ge A^{-1}k^{-C}$.
     The case $h=0$ is the same.
   - $\chi(\hat g)\le|I|$ because $\hat g$ is a combination of $|I|$ stabilizer states.
   - Here $\psi_g=\Psi_2(\hat g)$. $\Psi_2$ is Clifford invariant and multiplicative under $\otimes$, and $\Psi_2(|0^a\rangle)=1$, so it does
     not matter whether $\psi_g$ is read before or after the Clifford of part 1.
5. *Monotonicity in $\psi$.* The bound of S46860(2) increases in $\psi_g$ and $\psi_h$ in both factors. The proof uses lower
   bounds on $\psi$ in the parallel sum and upper bounds on $\psi^{-1/4}$ in $\Lambda$, so both substitutions are legitimate.
6. *Error estimate.* Put $B=A^{1/4}k^{C/4}\ge1$. Since $\psi\ge A^{-1}k_i^{-C}\ge A^{-1}k^{-C}$, we have $\psi^{-1/4}\le B$ and
   $\Lambda\ge1-2\epsilon B$. Under $\rho\ge a^*$ (check 7), $2\epsilon B<1$, so $\Lambda_+^4\ge(1-2\epsilon B)^4\ge1-8\epsilon B$ by Bernoulli.
   - $W^4\ge(1+\epsilon)^{-4}\ge1-4\epsilon$: the left side is convex in $\epsilon$ and its tangent line at $0$ is $1-4\epsilon$.
   - $1-2^{-\rho}=1-\epsilon^2$.
   - All three factors lie in $[0,1]$, so their product is at least $1-\epsilon^2-4\epsilon-8\epsilon B$.
   - $\epsilon^2+4\epsilon+8\epsilon B\le13\epsilon B$, using $\epsilon\le1\le B$.

   So $E\ge1-13\epsilon B$. The proof's own intermediate factors $1-4\epsilon$ and $1-8\epsilon B$ are also positive, so
   multiplying lower bounds is valid.
7. *Choice of $a^*$.* $2^{-a^*/2}=k^{-(2+C/2)/2}A^{-1/4}(13/c_C)^{-1}=k^{-1-C/4}A^{-1/4}c_C/13$. Hence
   $13\epsilon B\le13\cdot k^{-1-C/4}A^{-1/4}(c_C/13)\cdot A^{1/4}k^{C/4}=c_C/k$. Since $k_2\ge1$, $x\ge1/k$ and $c_C/k\le c_Cx$.
   So $E\ge1-c_Cx\ge\phi\ge\phi^3$, and $\Psi_2(f)\ge A^{-1}k^{-C}$. The constant $A$ is unchanged. (As a side effect $13\epsilon B<1$,
   which check 6 uses.)
8. *Consequence.* Let $k$ be least such that some unit $f$ has $\Psi_2(f)<A^{-1}\chi(f)^{-C}$ with $\chi(f)=k$. By minimality,
   every unit $u$ with $\chi(u)<k$ satisfies the bound. This is exactly the hypothesis of Theorem T, and it holds for
   all qubit numbers. If a length-$k$ decomposition of $f$ had a bipartition with pairing rank $\ge a^*(k)$, Theorem T would
   give $\Psi_2(f)\ge A^{-1}k^{-C}=A^{-1}\chi(f)^{-C}$, a contradiction. Bipartitions with an empty part are trivially tight.
   This proves the Consequence as stated.
9. *Statement against proof.* The hypotheses, the constant $c_C$, the formula $a^*(k)$, the conclusion and the Consequence
   in the card all match Section 1.3. If $\chi(f)<k$, the conclusion is weaker than the hypothesis and still true.

### Problems

None that affect correctness.

### Required fixes

None.

### Optional fixes

- The proof should state explicitly that the bipartition has both parts nonempty, or note that an empty part gives
  pairing rank $0$. Check 4 shows this is automatic.
- The proof should say that $13\epsilon B<1$ makes every factor positive before the lower bounds are multiplied.
- The card's proof sketch cites S46860(1) and (2). The step actually used is S46860(3).

### Novelty

The result is an elementary but clean consequence of S46860: superadditivity plus the chord slack of $t^{C/3}$ absorbs
the far-sum error. I made no literature check. I know of no published lossless induction of this kind for stabilizer
Renyi moments. The underlying mechanism, that the Pauli spectra of far summands are nearly disjoint, is standard.

### Verdict

Verdict: Correct

# 04-referee-s46862

## Referee report on S46862

Referee: independent agent, 2026-12-07. Proof read: `attacks/auto-S43108-separated-renyi/README.md#01-agent-renyi`, Sections 0 and 1.4; cited card S41400.

### Summary

The card states Theorem S of `README.md#01-agent-renyi` Section 1.4: for $f=\sum_{a=1}^mg_a$ unit, $g_a\ne0$ in a stabilizer
code $\mathcal C_a$ of dimension $2^{R_a}$, $R=\max R_a$, $\rho=\min_{a\ne b}\rho_{ab}$, $w_a=\|g_a\|^2$,
$M=\sum_aw_a^4\psi_a$ with $\psi_a=\Psi_2(\hat g_a)$:
$\Psi_2(f)\ge M(1-\theta)_+^4(1+\kappa)^{-3}$, $\theta=m2^{2R-\rho}+m^22^{R-\rho/2}$, $\kappa=m^{4/3}2^{2R-\rho}$;
$|1-W|\le m2^{-\rho/2}W$ with $W=\sum_aw_a$; and at $\rho\ge2R+4\log_2m+10$, $\Psi_2(f)\ge0.77(\sum_a\psi_a^{-1/3})^{-3}$.
I re-derived every step. All of them hold as written, with constants matching the card exactly. The
final constant is right but has little room ($0.7708$ with the stated $\theta,\kappa,W$ bounds), and the
proof leaves out the factor $W^4$ and the arithmetic. Neither is a gap.

### Checks

**Normalisation.** S41400: $\Psi_2(f)=2^{-n}\sum_P|x_P(f)|^4$ over the $4^n$ Hermitian Paulis $P_x$, $x\in\mathbb F_2^{2n}$.
The proof uses the same normalisation. Holder for the measure $2^{-n}\cdot$(counting) on $\mathbb F_2^{2n}$ (it need not be a
probability measure) gives $2^{-n}\sum_Py_Pz_P\le N_{4/3}(y)N_4(z)$ with the stated $N_4,N_{4/3}$, and
$N_4(x(f))=\Psi_2(f)^{1/4}$. Fact (P): $2^{-n}\sum_Px_P(\hat g)^2=1$, and $|x_P(\hat g)|\le1$. Both correct.

**Pairing rank.** $u\mapsto\omega(u,\cdot)|_{K_B}$ has kernel $K_A\cap K_B^\perp$, so
$\rho(\mathcal C_A,\mathcal C_B)=\dim K_A-\dim(K_A\cap K_B^\perp)$ is the rank of the pairing. Row rank equals column rank,
so $\rho_{ab}=\rho_{ba}=\dim K_b-\dim(K_b\cap K_a^\perp)$. Also $\rho_{aa}=0$.

**(F1).** $\|\Pi_aP\Pi_b\|^2=\|\Pi_aP\Pi_bP\Pi_a\|=\|\Pi_a\Pi_b'\Pi_a\|$, where $\Pi_b'=P\Pi_bP=2^{-\dim K_b}\sum_{h\in K_b}\sigma'_hP_h$
is the projector of the re-signed group. If $h\notin K_a^\perp$, pick $k\in K_a$ with $\omega(h,k)=1$ and its signed
element $\tilde k$, $\tilde k\Pi_a=\Pi_a$. Then $\Pi_aP_h\Pi_a=\Pi_aP_h\tilde k\Pi_a=-\Pi_a\tilde kP_h\Pi_a=-\Pi_aP_h\Pi_a$, which is $0$. What remains is
$2^{-\dim K_b}\sum_{h\in J}\sigma'_hP_h=2^{-(\dim K_b-\dim J)}\Pi_J$, $J=K_b\cap K_a^\perp$. $\Pi_J$ is the projector of a signed
subgroup of a stabilizer group, it commutes with $\Pi_a$ ($J\subseteq K_a^\perp$), and $\Pi_J\Pi_a$ is a projector. So
$\|\Pi_a\Pi_b'\Pi_a\|\le2^{-(\dim K_b-\dim J)}=2^{-\rho_{ab}}$, which gives $|\langle u|P|v\rangle|\le2^{-\rho_{ab}/2}\|u\|\|v\|$. Correct.

**(F2).** If $\omega(P,k)=1$ for some $k\in K_a$, with signed $\tilde k$ fixing $g_a$:
$\langle g_a|P|g_a\rangle=\langle g_a|P\tilde k|g_a\rangle=-\langle g_a|\tilde kP|g_a\rangle=-\langle g_a|P|g_a\rangle$. Correct.

**(F3).** $\dim(K_a^\perp\cap K_b^\perp)=2n-\dim(K_a+K_b)=R_a+R_b+\dim(K_a\cap K_b)$. Since $K_b\subseteq K_b^\perp$,
$\dim(K_a\cap K_b)\le\dim(K_a\cap K_b^\perp)=n-R_a-\rho_{ab}$. Hence $\dim\le n+R_b-\rho_{ab}\le n+R-\rho$. So
$2^{-n}|K_a^\perp\cap K_b^\perp|\le2^{R-\rho}$. Correct.

**Holder step.** $y_P=\sum_aw_a^3x_P(\hat g_a)^3$ is real, and $x_P(f)$ is real. If the numerator $\mathcal N:=2^{-n}\sum_Py_Px_P(f)$
is $\ge M(1-\theta)\ge0$, then $\Psi_2(f)\ge\mathcal N^4/N_{4/3}(y)^4$ and $N_{4/3}(y)^4=(N_{4/3}(y)^{4/3})^3$. If $\theta\ge1$, the
claim is trivial. So the theorem follows from the two estimates below.

**Numerator.** $x_P(f)=\sum_bw_bx_P(\hat g_b)+\sum_{b\ne c}\langle g_b|P|g_c\rangle$.
- Diagonal, $a=b$: $\sum_aw_a^4\,2^{-n}\sum_Px_P(\hat g_a)^4=M$.
- Diagonal, $a\ne b$: by (F2) the summand $w_a^3w_bx_P(\hat g_a)^3x_P(\hat g_b)$ lives on $K_a^\perp\cap K_b^\perp$ and has modulus $\le w_a^3w_b$.
  By (F3) the sum is $\le\sum_aw_a^3\sum_{b\ne a}w_b2^{R-\rho}\le2^{R-\rho}W\sum_aw_a^3$.
- Cross terms: $|\langle g_b|P|g_c\rangle|\le2^{-\rho/2}\sqrt{w_bw_c}$ by (F1), and $\sum_{b\ne c}\sqrt{w_bw_c}=(\sum\sqrt{w_b})^2-W\le(m-1)W$.
  With $2^{-n}\sum_P|x_P(\hat g_a)|^3\le2^{-n}\sum_Px_P(\hat g_a)^2=1$, the total is $\le2^{-\rho/2}(m-1)W\sum_aw_a^3$.
So $\mathcal N\ge M-(2^{R-\rho}+m2^{-\rho/2})W\sum_aw_a^3$. Next:
- $\sum_aw_a^3\le m^{1/4}(\sum_aw_a^4)^{3/4}$ is Holder with exponents $4/3$ and $4$;
- $\sum_aw_a^4\le2^RM$, because $\psi_a\ge2^{-R_a}\ge2^{-R}$ by S41400(3) ($\hat g_a$ is a unit vector in a code of dimension $2^{R_a}$);
- $M\ge W^4(\sum_a\psi_a^{-1/3})^{-3}$, by Holder: $W=\sum_a(w_a\psi_a^{1/4})\psi_a^{-1/4}\le M^{1/4}(\sum_a\psi_a^{-1/3})^{3/4}$;
- with $\psi_a^{-1/3}\le2^{R/3}$ this gives $M\ge W^4m^{-3}2^{-R}$, so $M^{-1/4}\le W^{-1}m^{3/4}2^{R/4}$.
Hence $W\sum_aw_a^3\le Wm^{1/4}2^{3R/4}M^{3/4}=M\cdot Wm^{1/4}2^{3R/4}M^{-1/4}\le M\,m\,2^R$. Therefore
$\mathcal N\ge M\big(1-m2^{2R-\rho}-m^22^{R-\rho/2}\big)=M(1-\theta)$, which is exactly the card's $\theta$. Correct.

**Denominator.** Write $t_a=w_a^3x_P(\hat g_a)^3$; it is supported on $K_a^\perp$. If $P$ lies in $j$ supports, then
$|y_P|^{4/3}\le j^{1/3}\sum_a|t_a|^{4/3}$ (power mean). If $j\le1$ this is an equality, with no excess. So
$2^{-n}\sum_P|y_P|^{4/3}\le M+(m^{1/3}-1)\sum_aw_a^4\,2^{-n}\#\{P\in K_a^\perp:P\in K_b^\perp\text{ for some }b\ne a\}$, using $x_P^4\le1$.
By (F3) the count is $\le(m-1)2^{n+R-\rho}$. So the excess is $\le(m^{1/3}-1)(m-1)2^{R-\rho}\cdot2^RM\le m^{4/3}2^{2R-\rho}M=\kappa M$.
Then $N_{4/3}(y)^4\le M^3(1+\kappa)^3$, and $\Psi_2(f)\ge M^4(1-\theta)^4/(M^3(1+\kappa)^3)$. Correct.

**Normalisation claim.** $1=\|f\|^2=W+\sum_{a\ne b}\langle g_a|g_b\rangle$. Apply (F1) at $P=I$: $|1-W|\le2^{-\rho/2}(m-1)W\le m2^{-\rho/2}W$.
Correct. This gives $W\ge(1+m2^{-\rho/2})^{-1}$.

**Numerics at $\rho\ge2R+4\log_2m+10$, $m\ge2$.**
- $2^{2R-\rho}\le m^{-4}2^{-10}$ and $2^{R-\rho/2}\le m^{-2}2^{-5}$.
- $\theta\le m^{-3}2^{-10}+2^{-5}\le2^{-13}+2^{-5}=0.03137\le0.033$.
- $\kappa\le m^{-8/3}2^{-10}\le1.6\cdot10^{-4}\le0.001$.
- $m2^{-\rho/2}\le m^{-1}2^{-5-R}\le2^{-6}$, so $W\ge(1+2^{-6})^{-1}$. The proof's $(1+2^{-5})^{-1}$ is weaker and still valid.

**From $M$ to the cube-root parallel sum (weights do not sum to 1).** This passage is handled correctly, but only
implicitly. The proof's "weights optimised" is the inequality $M\ge W^4(\sum\psi_a^{-1/3})^{-3}$ above, and that inequality keeps
the factor $W^4$. With the proof's numbers:
$\Psi_2(f)\ge(32/33)^4\cdot0.967^4/1.001^3\cdot(\sum\psi_a^{-1/3})^{-3}=0.88419\cdot0.87439/1.00300\cdot(\ldots)=0.7708\,(\sum\psi_a^{-1/3})^{-3}$.
So $0.77$ holds, by a margin of $8\cdot10^{-4}$. With the sharper bounds ($\theta\le0.03137$, $W\ge64/65$) the constant is
about $0.83$. If $W>1$, the factor $W^4\ge1$ only helps, and the bound $W\ge(1+\cdot)^{-1}$ covers both signs of $1-W$.

**Card versus proof.** The card's hypotheses ($m\ge2$, $g_a\ne0$, codes of dimension $2^{R_a}$, $R=\max R_a$, $\rho$
the minimal pairwise pairing rank) and its three conclusions match Section 1.4 exactly. The title's "dimension
at most $2^R$" agrees with $R=\max_aR_a$. Nothing in the card claims more than the proof gives.

### Problems

None that affect correctness. Presentation only:
1. The last paragraph of Section 1.4 asserts the $0.77$ without the computation. It does not say that the
   factor $W^4$ from $M\ge W^4(\sum\psi_a^{-1/3})^{-3}$ is where $\sum w_a\ge(1+2^{-5})^{-1}$ enters. The margin is small
   ($0.7708$), so a reader cannot check the constant without redoing the arithmetic.
2. In (F1), "$\Pi_J$ a projector commuting with $\Pi_a$" should say that $\Pi_J\Pi_a$ is then a projector, so its norm is $\le1$.
   The step is standard but is the only place the norm is actually bounded.
3. The pair bound uses $|x_P(\hat g_a)^3x_P(\hat g_b)|\le1$ and the count (F3) with $\rho_{ab}\ge\rho$. Both are implicit.

### Required fixes

None.

### Optional fixes

- Display the final arithmetic in the proof:
  $\Psi_2(f)\ge W^4\frac{(1-\theta)^4}{(1+\kappa)^3}(\sum\psi_a^{-1/3})^{-3}\ge(\frac{32}{33})^4\frac{0.967^4}{1.001^3}(\ldots)^{-3}=0.7708(\ldots)^{-3}$.
  Note that $W\ge(1+2^{-6})^{-1}$ and $\theta\le2^{-5}+2^{-13}$ actually give about $0.83$.
- Replace $m$ by $m-1$ in the cross-term and normalisation bounds. This is harmless, but it is what is proved.
- In (F1), add one line that $\Pi_J\Pi_a$ is a projector.

### Novelty

The ingredients are standard: Holder duality against a cubed test vector, the anticommutation vanishing of
Pauli expectations on a code, and the overlap bound $\|\Pi_aP\Pi_b\|\le2^{-\rho/2}$ through the commutation-pairing rank.
I know of no published statement of a stabilizer-Renyi ($\Psi_2$, i.e. $M_2$) lower bound for sums over
pairwise-separated stabilizer codes in terms of the cube-root parallel sum. Results on the magic of superpositions
(for example stabilizer-entropy bounds for linear combinations) are related in spirit. A literature check was not
done here. Within the ledger, the card generalises S46860 to $m$ codes at the cost $\rho\gtrsim2R+4\log_2m$, and it
is consistent with the S44140(2) orthogonal value $k^{-3}$ as $\rho\to\infty$.

### Verdict

The statement of S46862 as written is proved by Section 1.4 together with Section 0 and S41400(3). Every
inequality was re-derived independently, and the constants $\theta$, $\kappa$, the normalisation bound and the
numerical constant $0.77$ (actual value $0.7708$ from the proof's bounds) all check out.

Verdict: Correct

# 05-referee-s46863

## Referee: S46863 (explicit rank-two Renyi floor)

Referee file for card S46863. Proof under review: `README.md#01-agent-renyi`, Section 0 (facts C, A, O) and Section 2.1 (Proposition R2).

### Summary

Fresh referee, 2026-12-07, pure reasoning. The Statement of S46863 is proved: every case floor follows from the code floor S41400(3), the frame inequality S44140(1) and the orthogonal bound S44140(2), and the minimum over cases is the $d=5$ non-orthogonal value $0.0539825$. All quoted numbers check except a last-digit rounding at $d=7$ (proof file only). One sentence of the Description ("no tensor power of a rank-2 state refutes S43108") does not follow from the floor and must be reworded.

### Checks

**C1. Hulls.** Let $s_1,s_2$ have Lagrangians $L_1,L_2$, $d=n-\dim(L_1\cap L_2)$. Over each $v\in L_1\cap L_2$ the two groups contain $\epsilon_1(v)P_v$ and $\epsilon_2(v)P_v$; the ratio $\epsilon_1\epsilon_2$ is a character of $L_1\cap L_2$ (the phase cocycles cancel). The common signed group is the lift of its kernel.
- Characters agree (non-orthogonal, by fact (O)): common group has dimension $n-d$, hull has dimension $2^d$. Correct.
- Characters differ (orthogonal): kernel has codimension 1, so dimension $n-d-1$ and hull dimension $2^{d+1}$. Correct. This needs $d<n$, which holds since $d=n$ forces $|\langle s_1|s_2\rangle|^2=2^{-n}>0$.
- Code floor S41400(3) gives $1/D$, so $2^{-d}$ and $2^{-d-1}$. Correct.

**C2. Frame inequality S44140(1).** In S44140, $p_i=|\langle s_i|f\rangle|^2$ and $S=\sum_{i,j}|\langle s_i|s_j\rangle|^2$, for any stabilizer states (not nec. spanning $f$). I re-derived it: with $y_P=\sum_i\langle s_i|P|s_i\rangle$, $\sum_ip_i=2^{-n}\sum_Py_Px_P(f)\le N_{4/3}(y)\Psi_2^{1/4}$; $y$ has support $\le k2^n$ and $\sum_P|y_P|^2=2^nS$, so $N_{4/3}(y)\le k^{1/4}S^{1/2}$. So the form used in fact (A) is exact.
- For $k=2$ non-orthogonal: $S=1+1+2|\langle s_1|s_2\rangle|^2=2+2\cdot2^{-d}=2+2^{1-d}$. Correct.
- $f=c_1s_1+c_2s_2$, Gram $G$, $c^*Gc=1$, $\langle s_i|f\rangle=(Gc)_i$, so $\sum_ip_i=c^*G^2c$. Diagonalising the PSD $G$: $\sum_j\lambda_j^2|b_j|^2\ge\lambda_{\min}\sum_j\lambda_j|b_j|^2$. The eigenvalues of $G$ are $1\pm2^{-d/2}$, so $\sum_ip_i\ge1-2^{-d/2}$ (equality for $\lambda_{\min}$, not just $\ge$). Correct.
- Bound: $\Psi_2\ge(1-2^{-d/2})^4/(2(2+2^{1-d})^2)$. Matches the card.

**C3. Orthogonal span, S44140(2).** Orthonormal $s_1,s_2$: $S=2$, $\sum_ip_i=\|f\|^2=1$, so $1/(2\cdot4)=1/8$. Correct. Sanity check: $f=(|00\rangle+|{+}1\rangle)/\sqrt2$ ($d=1$, orthogonal); direct Pauli sum gives $\sum_Px_P^4=1+4\cdot\frac1{16}+4\cdot\frac14=2.25$, $\Psi_2=0.5625\ge\max(1/8,1/4)$.

**C4. Numbers.**
- $d=5$: $(1-2^{-5/2})^2=0.6776966$, fourth power $0.4592727$; denominator $2(2.0625)^2=8.5078125$; ratio $0.0539825$, $\log_2(1/\cdot)=4.2114$. Correct.
- $d=6$: $0.875^4=0.5861816$; denominator $8.2519531$; ratio $0.0710355$. Correct.
- $d=7$: $(1-2^{-7/2})^4=0.6906205$; denominator $8.1254883$; ratio $0.0849943$, which rounds to $0.084994$, not $0.084995$ (proof file only; not in the card).
- Monotone: numerator increases and denominator decreases in $d$, so the second term increases for all real $d\ge0$, not only $d\ge5$.
- $d\le4$: second term is $0.0350$ at $d=4$, $0.0172$ at $d=3$, below $2^{-d}$; so the max is $2^{-d}\ge1/16=0.0625>0.05398$. For $d\ge5$ the max is $\ge$ the $d=5$ value. Orthogonal: $\ge1/8$. So the global minimum of the case floors is $0.0539825$ at non-orthogonal $d=5$. Correct.

**C5. Rank one and $d=0$.** $\chi(f)=1$: $\Psi_2=1$. Non-orthogonal $d=0$ means $s_2\propto s_1$, rank one; the code floor gives $1$ anyway (the second term is $0$). Orthogonal $d=0$: hull of dimension $2$, floor $1/2$. All covered; the card excludes non-orthogonal $d=0$ from the per-case clause, harmlessly.

**C6. Cross-check with S42225(2)** (case (A), distance $r$, floor $0.05398$ at $r=5$). At $r=5$: $c=-1$ gives $25.4417/(32\cdot7.3484)=0.1082$; $c=i$ gives $85.75/512=0.1675$; $c=-0.9767+0.2144i$ gives $0.1064$; $c=-0.5$ gives $0.3773$. At $r=1$, $c=-1$: $0.75\ge1/2$. No violation; the floor is far from sharp at $r=5$, as the card says.

**C7. Statement versus proof.** The headline floor, the orthogonal clause and the non-orthogonal clause are exactly Proposition R2 and its proof. $d$ ("Lagrangian distance") is defined only in the proof file (fact (O)), not on the card.

### Problems

**P1 (Description, not Statement).** "So no tensor power of a rank-2 state refutes [[S43108]]" (card Description; also proof file after R2) does not follow. A tensor power $f^{\otimes m}$ refutes S43108 iff $\Psi_2(f)^m\chi(f^{\otimes m})^5\to0$. The floor gives $\Psi_2(f)^m\ge2^{-4.211m}$, and the trivial count $\chi(f^{\otimes m})\le2^m$ bounds $\chi^{-5}$ from below, which is the wrong direction for this conclusion. If $\chi(f^{\otimes m})\le2^{\beta m}$ with $\beta<4.211/5=0.842$ (for the true rank-2 minimum $0.0947$: $\beta<0.680$), a refutation is not excluded. What the floor does show: no rank-2 tensor power refutes S43108 *through the count $\chi\le2^m$*, i.e. calibration-style (as in S42225(4)) rank-2 counterexamples are impossible, and a tensor-power refutation would need a nontrivial upper bound on $\chi(f^{\otimes m})$.

**P2 (cosmetic).** $0.084995$ at $d=7$ should be $0.084994$ (proof file).

**P3 (cosmetic).** The card does not define the Lagrangian distance $d=n-\dim(L_1\cap L_2)$; monotonicity holds for all $d$, not only $d\ge5$.

### Required fixes

1. Reword the Description sentence of P1 (mutable section), e.g.: "So no rank-2 state refutes [[S43108]] by tensor powers with the count $\chi(f^{\otimes m})\le2^m$; a tensor-power refutation from rank 2 would need $\chi(f^{\otimes m})\le2^{0.843m}$ eventually." Same wording in the proof file.

### Optional fixes

1. Define $d=n-\dim(L_1\cap L_2)$ in the Statement's successor if one is ever written, or in the Description now.
2. Correct $0.084995$ to $0.084994$ in `README.md#01-agent-renyi`.
3. Mention rank one ($\Psi_2=1$) and non-orthogonal $d=0$ (same state) explicitly in the proof.

### Novelty

Modest. It is a direct corollary of three refereed facts: S41400(3), S44140(1), S44140(2). Relative to S42225: S42225 has the exact closed form and tails ($(1-2^{-r})/8$ for case (B), $\ge0.1032$ for case (A) at $r\ge9$) but no uniform floor stated for all $r$. Combining S42225(3) with the code floor already gives about $0.046=2^{-4.44}$ (the case-(A) tail at $r=5$, with $2^{-r}$ for $r\le4$); S46863 improves this to $0.05398=2^{-4.211}$, without the normal form, and states it as a card, which is the useful part (rank-2 input to S43108, rank-3 theorem of the same run). Sharp value remains about $0.0947$ (numerical, S42225). Literature not checked.

### Verdict

The Statement is proved as written, with the constants. One Description sentence overstates a consequence and must be reworded (required fix 1); this does not affect the Statement.

Verdict: Correct

# 06-referee-s46864

## Referee report: S46864 (rank-three Renyi floor outside a finite residue)

Referee: independent referee agent, 2026-12-07. Proof checked: `README.md#01-agent-renyi`, Sections 2.2-2.3.
S46860 and S46863 taken as given (refereed separately); S41400 and S44140 are refereed cards.

### Summary

The card claims: every unit $f$ with $\chi(f)\le3$ has $\Psi_2(f)\ge0.00444$ unless $f$ is Clifford
equivalent to $f'\otimes|0^{n-N}\rangle$ with $\chi(f')\le3$, $8\le N\le11$; hence
$\Psi_2^{\min}(3)\ge\min(0.00444,\Psi_2^{\min}(3,11))$. I re-derived the hull bound, re-checked the
case split, recomputed every row of the table (both columns), checked the per-pair assignment of
$\psi_{12}$ against S46863, and the residue bounds row by row. Everything checks. Only presentation
issues in the card's Description.

### Checks

**C1. $R_{12}$.** The hull $\mathcal H_{12}$ has signed group $\{\sigma P: P\in L_1\cap L_2,\ \sigma=\epsilon_1(P)=\epsilon_2(P)\}$.
The ratio $\epsilon_1\epsilon_2$ is a character of $L_1\cap L_2$ (both are lifts of the same group), trivial iff
$s_1\not\perp s_2$ by fact (O). So $\dim K_{12}=n-d_{12}$ ($R_{12}=d_{12}$) when $s_1\not\perp s_2$ and
$\dim K_{12}=n-d_{12}-1$ ($R_{12}=d_{12}+1$) when $s_1\perp s_2$. Correct.

**C2. $N\le R_{12}+a+1$.** $a=\rho(\mathcal H_{12},s_3)=\dim K_{12}-\dim(K_{12}\cap L_3^\perp)$ and $L_3^\perp=L_3$, so
$\dim(K_{12}\cap L_3)=n-R_{12}-a$. The two sign assignments on $K_{12}\cap L_3$ differ by a character, so they agree
on a subgroup of codimension $\le1$; the code of that signed group contains $\mathcal H_{12}$ and $s_3$ (a code
defined by a subgroup of a state's group contains the state), hence $f$. Its dimension is $2^N$ with
$N\le n-(n-R_{12}-a-1)=R_{12}+a+1$. Correct. A code of dimension $2^N$ is Clifford equivalent to
$\mathbb C^{2^N}\otimes|0^{n-N}\rangle$, and a stabilizer state inside it has $+Z_j$ ($j>N$) in its group, so it is
$t\otimes|0^{n-N}\rangle$ with $t$ a stabilizer state; hence $\chi(f')\le3$. Correct.

**C3. $a\ge d_{13}-R_{12}$.** $K_{12}\subseteq L_1$ gives $n-R_{12}-a=\dim(K_{12}\cap L_3)\le\dim(L_1\cap L_3)=n-d_{13}$.
Correct (and the same with $d_{23}$). It is not needed for the residue bound or for the card statement.

**C4. Splitting.** S46860(1) with $\mathcal C_A=\mathcal H_{12}$, $\mathcal C_B=\mathbb C s_3$ gives $U$ with
$Us_i=s_i'\otimes|0^a\rangle$ ($i=1,2$; same product argument as in C2) and $Us_3=s_3'\otimes|{+}^a\rangle$. Inner
products are preserved and $L(s_i'\otimes|0^a\rangle)=L(s_i')\oplus\langle Z_j\rangle$, so $s_1',s_2'$ have the same
distance and orthogonality type as $s_1,s_2$. Correct.

**C5. Case 1 (all $d_{ij}\ge5$).** $|G_{ij}|^2\le2^{-d_{ij}}\le2^{-5}$ (fact (O)), so Gershgorin gives
$\lambda_{\min}(G)\ge1-2\cdot2^{-5/2}=0.646447>0$ (terms independent). With $f=\sum c_is_i$, $c^*Gc=1$:
$\sum_ip_i=c^*G^2c\ge\lambda_{\min}c^*Gc=\lambda_{\min}$. $S\le3+6\cdot2^{-5}=3.1875$. S44140(1) at $k=3$:
$0.646447^4/(3\cdot3.1875^2)=0.174635/30.48047=0.0057294$. Correct (card's $0.00573$, proof's $0.005730$ round up in
the 4th digit, harmless).

**C6. Case 2, the function.** With $W\ge(1+\epsilon)^{-1}$, $\psi_h=1$, S46860(2) gives
$B(a,\psi):=(1-2^{-a})(1+2^{-a/2})^{-4}\big(1-2^{-a/2}(\psi^{-1/4}+1)\big)_+^4(\psi^{-1/3}+1)^{-3}$ with $\psi=\psi_g$.
Monotone: every factor is nondecreasing in $a$ (as $2^{-a/2}$ decreases) and in $\psi$ (as $\psi^{-1/4},\psi^{-1/3}$
decrease). So $\psi_g\ge\psi_{12}$, $a\ge a_0$ give $\Psi_2(f)\ge B(a_0,\psi_{12})$. Correct. Degenerate cases ($g=0$:
$f$ stabilizer; $c_3=0$: rank 2) are covered by S46863 or trivially.

**C7. Table, recomputed (all five rows, both columns).**

| $\psi_{12}$ | $a_0$ | $B(a_0)$ mine | card | $B(a_0-1)$ mine | card |
|---|---|---|---|---|---|
| $1/2$ | 5 | $0.0061801$ | $0.006180$ | $0.0013973$ | $0.001397$ |
| $1/4$ | 6 | $0.0084321$ | $0.008432$ | $0.0031488$ | $0.003149$ |
| $1/8$ | 6 | $0.0044452$ | $0.004445$ | $0.0014314$ | $0.001431$ |
| $1/16$ | 7 | $0.0047277$ | $0.004728$ | $0.0021503$ | $0.002150$ |
| $0.053982$ | 8 | $0.006868$ | $0.006870$ | $0.004103$ | $0.004105$ |

E.g. row 3: $0.984375\cdot1.125^{-4}=0.614540$, $(1-0.125(8^{1/4}+1))^4=0.664776^4=0.195300$, $(2+1)^{-3}=1/27$,
product $0.0044452$. Row 5 differs from the proof in the 4th significant digit (I used
$\log_2(1/0.053982)=4.21137$); it is unused for $d_{12}\le4$ and the discrepancy is immaterial. The minimum over
rows 1-4 is $0.0044452>0.00444>3^{-5}=0.0041152$. Correct.

**C8. Assignment of $\psi_{12}$ (S46863).** Orthogonal pair: $\max(\frac18,2^{-d-1})$ = $\frac12,\frac14,\frac18,\frac18,\frac18$ for
$d=0,1,2,3,4$. Non-orthogonal pair ($d\ge1$): $\max(2^{-d},\cdot)$ with the second term $0.0172$ at $d=3$ and
$0.0350$ at $d=4$ (below $2^{-d}$), so $\frac12,\frac14,\frac18,\frac1{16}$ for $d=1..4$. This matches every row,
including the orthogonal ones ($d=0$ in row 1, $d=1$ in row 2, $d=2,3,4$ in row 3). Non-orthogonal $d=0$ means
$s_1=s_2$ up to phase, so $\chi(f)\le2$. All pair types with $d_{12}\le4$ are covered. Correct.

**C9. Case 3.** $f$ in the hull of dimension $2^N\le2^7$; S41400(3) gives $\ge2^{-7}=0.0078$. Correct.

**C10. Residue, row by row.** Residue: $d_{12}\le4$, $a\le a_0-1$, $N\ge8$; then $N\le R_{12}+a_0$.
- Row 1 ($\not\perp$ $d=1$, $\perp$ $d=0$): $R_{12}=1$, $N\le6$: empty.
- Row 2 ($\not\perp$ $d=2$, $\perp$ $d=1$): $R_{12}=2$, $N\le8$.
- Row 3: $\not\perp$ $d=3$ and $\perp$ $d=2$: $R_{12}=3$, $N\le9$; $\perp$ $d=3$: $N\le10$; $\perp$ $d=4$: $R_{12}=5$, $N\le11$.
- Row 4 ($\not\perp$ $d=4$): $R_{12}=4$, $a_0=7$, $N\le11$.
So $8\le N\le11$. Correct.

**C11. Coverage.** $\chi(f)\le2$: S46863 ($\ge0.05398$). $\chi(f)=3$: fix one length-3 decomposition, label so
$d_{12}$ is least. Either all $d_{ij}\ge5$ (case 1), or $d_{12}\le4$ and then $a\ge a_0$ (case 2), or $a<a_0$ and
$N\le7$ (case 3), or $a<a_0$ and $N\ge8$ (residue, C10). This is exhaustive; if $n\le7$ then $N\le n\le7$, so the
residue needs $n\ge8$, consistent with the statement. Correct.

**C12. Final inequality.** In the residue, $\Psi_2(f)=\Psi_2(f'\otimes|0^{n-N}\rangle)=\Psi_2(f')\Psi_2(|0\rangle)^{n-N}=\Psi_2(f')$
by Clifford invariance and multiplicativity (S41400(1)), and $f'$ is a unit vector on $N\le11$ qubits with
$\chi(f')\le3$ (C2), so $\Psi_2(f')\ge\Psi_2^{\min}(3,11)$. The card defines $\Psi_2^{\min}(3,N)$ over "at most $N$"
qubits, which matches (and is padding invariant anyway). The minimum is attained: the rank-$\le3$ unit vectors on
$\le11$ qubits form a finite union of compact sets. Correct.

**C13. Statement versus proof.** The statement is exactly what C1-C12 prove. Note that the exception clause is
mild: for $n\ge8$, any $f$ whose rank-3 hull has dimension $\le2^{11}$ can be written in the excepted form
(pad $f'$ with $|0\rangle$'s), so the clause reads "f lives on at most 11 qubits"; the lower end $8$ is
informative only through the proof. This is a true statement, not an error.

### Problems

No mathematical problem. Presentation issues in the card's Description only:
- P1. "By [[S46860]](1) the hull of all three is a code of dimension $2^N$ with $N\le R_{12}+a+1$": the
  dimension bound is the direct count of 2.2 (C2), not S46860(1); S46860(1) supplies the Clifford splitting
  used in case 2.
- P2. $R_{12}$ and $a$ are used in the Description without definition ($R_{12}=d_{12}$ or $d_{12}+1$ by
  orthogonality; $a$ is the pairing rank of $K_{12}$ with $L_3$).
- P3. The title's "unless the vector lives on 8 to 11 qubits" reads as if those vectors were shown to be
  low; the statement itself is correctly phrased as an exception (C13).

### Required fixes

None.

### Optional fixes

- O1. Fix P1 and P2 in the Description (one clause each).
- O2. Row 5 of the table: recomputed $0.006868$ / $0.004103$ against $0.006870$ / $0.004105$; rounding only,
  and the row is not used for $d_{12}\le4$. Either correct or drop it.
- O3. A successor statement could keep the residue's distance constraints ($d_{12}\le4$, $a<a_0$, the per-row
  bounds on $N$), which shrink the finite computation left open; this would need a new card.

### Novelty

Lemma 1.1 (S46860(1)) is the standard symplectic normal form for a pair of isotropic subspaces, and the code
floor, frame inequality and Gershgorin are routine. The contribution is the bookkeeping: the hull bound
$N\le R_{12}+a+1$ and the threshold table that confine rank-3 vectors with $\Psi_2<0.00444$ to at most 11
qubits with no loss factor. I know of no published explicit rank-3 floor for the second stabilizer Renyi
moment; not checked against the literature (no web access in this run).

### Verdict

The statement of S46864 as written is proved by Sections 2.2-2.3 together with S41400(1),(3), S44140(1),
S46860(1),(2) and S46863. All numbers recomputed; the case analysis is exhaustive.

Verdict: Correct
