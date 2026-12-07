# Referee report: S46860

Referee of S46860 (independent of the prover). Proof read: `attacks/auto-S43108-separated-renyi/01-agent-renyi.md`, Section 0 and Sections 1.1-1.2.

## Summary

The card has four parts. Part 1 is a Clifford normal form for two stabilizer codes, Part 2 is the far-sum bound (Theorem F), Part 3 is the corollary for $g\in\mathcal C_A$, $h\in\mathcal C_B$, and Part 4 is the limit $a\to\infty$ together with the weight minimisation. I re-derived each step independently. All four parts are proved as stated. The only issues are an implicit hypothesis in Part 3 ($g,h\ne0$; $\rho\ge1$ or the trivial case $\rho=0$) and some minor normalisation remarks. The normalisation of $\Psi_2$ ($2^{-n}\sum_P x_P^4$ over the $4^n$ Hermitian Paulis) agrees with S41400.

## Checks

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

## Problems

1. Part 3 does not repeat the hypotheses $g,h\ne0$ (needed for $\psi_g,\psi_h$ to be defined) and $a=\rho\ge1$ from Part 2. Both are harmless. If $g=0$ or $h=0$ there is nothing to prove, and at $\rho=0$ the bound reads $\Psi_2\ge0$. They are still implicit.
2. In the sharpness paragraph, "$B=I$ term at most $2^{-a}$" is a statement about the normalised vector, while $f_a$ is not normalised. This is immaterial because $\|f_a\|\to1$.

## Required fixes

None that affect the statement's truth. For the record (successor card or History line, not a Statement edit): Part 3 should read "with $g,h\ne0$", and either add $\rho\ge1$ or note that the bound is trivial at $\rho=0$.

## Optional fixes

- In the proof of Theorem F, say explicitly that $\Lambda\le0$ makes the bound trivial and that $\Lambda>0$ rules out $u,v<0$ simultaneously.
- In Lemma 1.1, state that the signed group is a direct product over $\mathrm{span}(z)\oplus(K_A\cap V^\perp)$ because it has one element per unsigned vector. This is the step that makes $\mathcal C_A'$ a stabilizer code with group of dimension $\dim K_A-\rho$, so that $\dim\mathcal C_A'=\dim\mathcal C_A$.
- In Part 4, write $\Psi_2(f_a/\|f_a\|)=\Psi_2(f_a)\|f_a\|^{-8}$.

## Novelty

- Part 1 is a standard symplectic normal form for a pair of isotropic subspaces, essentially folklore (it is the mechanism behind the canonical form for pairs of stabilizer groups and stabilizer inner products). It needs no novelty claim.
- Parts 2 and 4 are elementary: a Pauli expansion, Minkowski and Holder. I do not know this exact two-cluster inequality for the stabilizer 2-Renyi moment in the literature, nor the cube-root parallel-sum formulation. Novelty was not checked against the literature.

## Verdict

All four parts are proved as stated, modulo the implicit nonvanishing of $g,h$ in Part 3.

Verdict: Correct
