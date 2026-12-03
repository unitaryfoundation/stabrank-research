# Referee report on S44620

Fresh-context referee. Checked: the `## Statement` of S44620 (parts 1-3) against `01-floor.md`, Lemma 1 and Lemma 2. The definition of $D$ matches $d$ of [[S42229]]. Everything was re-derived independently.

## Part 1(a): overlap formula

- $\Pi_\phi=2^{-n}\sum_{g\in S_\phi}g$, where $S_\phi$ is the signed stabilizer group ($2^n$ Hermitian Paulis, $-I\notin S_\phi$, so exactly one element $g_P$ above each $P\in L_\phi$).
- $\mathrm{tr}(\Pi_\phi\Pi_\psi)=4^{-n}\sum_{g,h}\mathrm{tr}(gh)$. Here $gh$ is a Pauli up to phase, so $\mathrm{tr}(gh)\ne0$ iff $gh\propto I$, iff $g,h$ lie above the same $P\in L_\phi\cap L_\psi$. Then $h_P=\epsilon(P)g_P$ with $\epsilon(P)=\pm1$, and $\mathrm{tr}(g_Ph_P)=2^n\epsilon(P)$.
- **Why $\epsilon$ is a character.** $g_Pg_Q=g_{P+Q}$ and $h_Ph_Q=h_{P+Q}$, since both signed groups are abelian groups with one element above each point. Hence $\epsilon(P+Q)g_{P+Q}=h_Ph_Q=\epsilon(P)\epsilon(Q)g_Pg_Q$, so $\epsilon$ is a homomorphism $L_\phi\cap L_\psi\to\{\pm1\}$.
- The proof calls $\epsilon$ "the quotient of two sign homomorphisms". Relative to fixed Hermitian representatives $\hat P$, the sign functions $P\mapsto s_\phi(P)$ are *not* homomorphisms in general: they obey $s(P+Q)=c(P,Q)s(P)s(Q)$ for a cocycle $c$ that depends only on the representatives. The cocycle cancels in the quotient, so the conclusion stands. Wording only (optional fix 1).
- Orthogonality of characters: the sum is $4^{-n}2^n|L_\phi\cap L_\psi|=2^{\dim(L_\phi\cap L_\psi)-n}=2^{-D}$ if $\epsilon\equiv1$, and $0$ otherwise. **Correct.**

## Part 1(b): triangle inequality

$(L_1\cap L_2)+(L_2\cap L_3)\subseteq L_2$ gives $\dim(L_1\cap L_2\cap L_3)\ge\dim(L_1\cap L_2)+\dim(L_2\cap L_3)-n$. Since $L_1\cap L_3\supseteq L_1\cap L_2\cap L_3$, $D_{13}\le2n-\dim(L_1\cap L_2)-\dim(L_2\cap L_3)=D_{12}+D_{23}$. **Correct.**

## Part 2: 8th roots of unity

- Dehaene–De Moor (PRA 68, 042318, 2003): every stabilizer state is a phase times $2^{-r/2}\sum_{x\in A}i^{\ell(x)}(-1)^{q(x)}|x\rangle$, with $A$ affine of dimension $r$, $\ell$ linear and $q$ quadratic over $\mathbb F_2$ (lifted to $\{0,1\}$). Equivalently, the amplitudes on the support are equal in modulus and lie in $\{\pm1,\pm i\}$ after one rephasing. This is standard and correct.
- $S=2^{(r+s)/2}\langle\phi|\psi\rangle=\sum_{x\in A\cap B}\overline{c_x}c'_x$ with all $c_x,c'_x\in\{\pm1,\pm i\}$, so $S\in\mathbb Z[i]$. By 1(a), $|S|^2\in\{0,2^{r+s-D}\}$. If $S\ne0$ then $|S|^2\ge1$ is an integer, so $m:=r+s-D\ge0$.
- In the UFD $\mathbb Z[i]$ with $N(S)=2^m$, the prime factors divide $2=-i(1+i)^2$, and $(1+i)$ is the only prime above $2$. So $S=i^a(1+i)^m$, and $\langle\phi|\psi\rangle=2^{-(r+s)/2}i^a2^{m/2}\omega^m=2^{-D/2}\omega^{2a+m}$. **Correct.**
- **One phase per state for all pairs.** The phase of each state is fixed once, by choosing one standard-form representation for it, independently of any partner. The argument uses only that both states of a pair are in some standard form. So the same rephasing works for all pairs at once, as the Statement says. If a ray admits several standard forms, any fixed choice works.
- Rephasing conjugates $G$ by a diagonal unitary, so the spectrum is unchanged and $D$ is phase-independent. **Correct.**

## Part 3: algebraic floor

- **Entries of $M=2^{\Delta/2}G$.** The diagonal is $(\sqrt2)^\Delta$. Off the diagonal, an entry is $0$ or $(\sqrt2)^{\Delta-D_{ij}}\omega^{e_{ij}}$ with $\Delta-D_{ij}\in\mathbb Z_{\ge0}$. Since $\omega+\omega^7=2\cos(\pi/4)=\sqrt2$, all entries lie in $\mathbb Z[\omega]$, the ring of integers of $\mathbb Q(\omega)$. **Correct.**
- **Galois/norm.** $[\mathbb Q(\omega):\mathbb Q]=\varphi(8)=4$. The embeddings are $\sigma_a:\omega\mapsto\omega^a$, $a\in\{1,3,5,7\}$, and $\sigma_1$ is the given embedding in $\mathbb C$. $\det M\in\mathbb Z[\omega]$ is nonzero, since $\det G\ne0$ by independence. So $N(\det M)=\prod_a\sigma_a(\det M)$ is a nonzero rational integer. **Correct.**
- **Moduli.** $\sigma_a(\sqrt2)=\omega^a+\omega^{-a}=2\cos(a\pi/4)$. This is $+\sqrt2$ for $a=1,7$ and $-\sqrt2$ for $a=3,5$. Also $|\sigma_a(\omega^e)|=1$. So $|\sigma_a(M_{ij})|=|M_{ij}|$ entrywise. Moreover $\sigma_a(\det M)=\det\sigma_a(M)$, because $\sigma_a$ is a ring homomorphism. **Correct.**
- **Hadamard.** Hadamard's inequality holds for any complex matrix, so the matrix need not be Hermitian. Row $i$ has squared norm $2^\Delta\sum_j|G_{ij}|^2\le m2^\Delta$, because $|G_{ij}|\le1$. So $|\det\sigma_a(M)|\le(m2^\Delta)^{m/2}$. Dividing $|N|\ge1$ by the three nontrivial conjugates gives $|\det M|\ge(m2^\Delta)^{-3m/2}$. **Correct.**
- **$\det G$ versus $\det M$.** For an $m\times m$ matrix, $\det G=2^{-m\Delta/2}\det M$, and $\det G>0$ because $G\succ0$. So $\det G\ge2^{-m\Delta/2-3m\Delta/2}m^{-3m/2}=2^{-2m\Delta}m^{-3m/2}$. **Correct.**
- **Eigenvalue step.** The eigenvalues are nonnegative and sum to $\mathrm{tr}\,G=m$, so each is at most $m$. Then $\det G\le\lambda_{\min}m^{m-1}$, which gives $\lambda_{\min}\ge2^{-2m\Delta}m^{-3m/2-m+1}\ge2^{-2m\Delta}m^{-5m/2}$. **Correct**, with a spare factor $m$.
- The bound does not depend on $n$, which proves "for every $n$".

## Sanity checks

- $m=1$: $G=(1)$, and the bound $2^{-2\Delta}\le1$ holds.
- $|0\rangle,|+\rangle$ on one qubit: $L=\langle Z\rangle,\langle X\rangle$, so $D=1$, and the overlap is $2^{-1/2}=2^{-1/2}\omega^0$. In standard form, $r=0$, $s=1$ and $S=1$, so $|S|^2=2^{0+1-1}$. With $\Delta=1$, $M=\begin{pmatrix}\sqrt2&1\\1&\sqrt2\end{pmatrix}$ and $\det M=1$. The conjugate $\sigma_3(M)=\begin{pmatrix}-\sqrt2&1\\1&-\sqrt2\end{pmatrix}$ also has determinant $1$, so $N=1$. Then $\det G=\tfrac12\ge2^{-4}2^{-3}$, and $\lambda_{\min}=1-2^{-1/2}\approx0.293\ge2^{-4}2^{-5}$.
- $|+\rangle,|{+i}\rangle$: the overlap is $(1+i)/2=2^{-1/2}\omega$, and $D=1$ because $\langle X\rangle\cap\langle Y\rangle=0$. The exponent is odd, which shows that genuine 8th roots occur, not only 4th roots.
- $|0\rangle,|1\rangle$: $D=0$ and $\epsilon(Z)=-1$, so the overlap is $0$, consistent with 1(a).
- The comparison in the Description with $\{|0\rangle,|+\rangle\}^{\otimes n}$ is also right. The Gram matrix is a tensor power, so $\lambda_{\min}=(1-2^{-1/2})^n$, and $\Delta=n$ because $D$ is additive over tensor factors.

## Required fixes

None.

## Optional fixes

1. Lemma 1(a): replace "quotient of two sign homomorphisms" by the argument above with $g_Pg_Q=g_{P+Q}$. Also replace "only when $h=\pm g$ up to the identity" by "only when $gh\propto I$".
2. Lemma 2 can be sharpened at no cost. $\sigma_7$ is complex conjugation and $\det M=2^{m\Delta/2}\det G$ is real, so $\det M\in\mathbb Z[\sqrt2]$ and $N_{\mathbb Q(\omega)/\mathbb Q}=N_{\mathbb Q(\sqrt2)/\mathbb Q}^2$. Then $|\det M|\cdot|\sigma_3(\det M)|\ge1$ gives $|\det M|\ge(m2^\Delta)^{-m/2}$. That means $\det G\ge2^{-m\Delta}m^{-m/2}$ and $\lambda_{\min}\ge2^{-m\Delta}m^{-3m/2+1}$, half the exponent in $\Delta$. The sharper bound passes to Theorem 3 (another card), but the stated bound is already correct.
3. Notation clash: Lemma 1(c) uses $m=r+s-D$, while Lemma 2 uses $m$ for the list size. Rename one of them.
4. Cite the standard form precisely (Dehaene–De Moor 2003, Theorem 5; or Van den Nest 2010). Say that $\ell,q$ take values in $\{0,1\}$ and that any integer lift works.

Verdict: Correct
