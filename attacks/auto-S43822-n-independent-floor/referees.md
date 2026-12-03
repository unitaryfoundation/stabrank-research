# Referee reports

Each section below is one referee's report, moved here unchanged by `scripts/consolidate_round.py` (only the heading levels were shifted).

# 02-referee-s44620

## Referee report on S44620

Fresh-context referee. Checked: the `## Statement` of S44620 (parts 1-3) against `README.md#01-floor`, Lemma 1 and Lemma 2. The definition of $D$ matches $d$ of [[S42229]]. Everything was re-derived independently.

### Part 1(a): overlap formula

- $\Pi_\phi=2^{-n}\sum_{g\in S_\phi}g$, where $S_\phi$ is the signed stabilizer group ($2^n$ Hermitian Paulis, $-I\notin S_\phi$, so exactly one element $g_P$ above each $P\in L_\phi$).
- $\mathrm{tr}(\Pi_\phi\Pi_\psi)=4^{-n}\sum_{g,h}\mathrm{tr}(gh)$. Here $gh$ is a Pauli up to phase, so $\mathrm{tr}(gh)\ne0$ iff $gh\propto I$, iff $g,h$ lie above the same $P\in L_\phi\cap L_\psi$. Then $h_P=\epsilon(P)g_P$ with $\epsilon(P)=\pm1$, and $\mathrm{tr}(g_Ph_P)=2^n\epsilon(P)$.
- **Why $\epsilon$ is a character.** $g_Pg_Q=g_{P+Q}$ and $h_Ph_Q=h_{P+Q}$, since both signed groups are abelian groups with one element above each point. Hence $\epsilon(P+Q)g_{P+Q}=h_Ph_Q=\epsilon(P)\epsilon(Q)g_Pg_Q$, so $\epsilon$ is a homomorphism $L_\phi\cap L_\psi\to\{\pm1\}$.
- The proof calls $\epsilon$ "the quotient of two sign homomorphisms". Relative to fixed Hermitian representatives $\hat P$, the sign functions $P\mapsto s_\phi(P)$ are *not* homomorphisms in general: they obey $s(P+Q)=c(P,Q)s(P)s(Q)$ for a cocycle $c$ that depends only on the representatives. The cocycle cancels in the quotient, so the conclusion stands. Wording only (optional fix 1).
- Orthogonality of characters: the sum is $4^{-n}2^n|L_\phi\cap L_\psi|=2^{\dim(L_\phi\cap L_\psi)-n}=2^{-D}$ if $\epsilon\equiv1$, and $0$ otherwise. **Correct.**

### Part 1(b): triangle inequality

$(L_1\cap L_2)+(L_2\cap L_3)\subseteq L_2$ gives $\dim(L_1\cap L_2\cap L_3)\ge\dim(L_1\cap L_2)+\dim(L_2\cap L_3)-n$. Since $L_1\cap L_3\supseteq L_1\cap L_2\cap L_3$, $D_{13}\le2n-\dim(L_1\cap L_2)-\dim(L_2\cap L_3)=D_{12}+D_{23}$. **Correct.**

### Part 2: 8th roots of unity

- Dehaene–De Moor (PRA 68, 042318, 2003): every stabilizer state is a phase times $2^{-r/2}\sum_{x\in A}i^{\ell(x)}(-1)^{q(x)}|x\rangle$, with $A$ affine of dimension $r$, $\ell$ linear and $q$ quadratic over $\mathbb F_2$ (lifted to $\{0,1\}$). Equivalently, the amplitudes on the support are equal in modulus and lie in $\{\pm1,\pm i\}$ after one rephasing. This is standard and correct.
- $S=2^{(r+s)/2}\langle\phi|\psi\rangle=\sum_{x\in A\cap B}\overline{c_x}c'_x$ with all $c_x,c'_x\in\{\pm1,\pm i\}$, so $S\in\mathbb Z[i]$. By 1(a), $|S|^2\in\{0,2^{r+s-D}\}$. If $S\ne0$ then $|S|^2\ge1$ is an integer, so $m:=r+s-D\ge0$.
- In the UFD $\mathbb Z[i]$ with $N(S)=2^m$, the prime factors divide $2=-i(1+i)^2$, and $(1+i)$ is the only prime above $2$. So $S=i^a(1+i)^m$, and $\langle\phi|\psi\rangle=2^{-(r+s)/2}i^a2^{m/2}\omega^m=2^{-D/2}\omega^{2a+m}$. **Correct.**
- **One phase per state for all pairs.** The phase of each state is fixed once, by choosing one standard-form representation for it, independently of any partner. The argument uses only that both states of a pair are in some standard form. So the same rephasing works for all pairs at once, as the Statement says. If a ray admits several standard forms, any fixed choice works.
- Rephasing conjugates $G$ by a diagonal unitary, so the spectrum is unchanged and $D$ is phase-independent. **Correct.**

### Part 3: algebraic floor

- **Entries of $M=2^{\Delta/2}G$.** The diagonal is $(\sqrt2)^\Delta$. Off the diagonal, an entry is $0$ or $(\sqrt2)^{\Delta-D_{ij}}\omega^{e_{ij}}$ with $\Delta-D_{ij}\in\mathbb Z_{\ge0}$. Since $\omega+\omega^7=2\cos(\pi/4)=\sqrt2$, all entries lie in $\mathbb Z[\omega]$, the ring of integers of $\mathbb Q(\omega)$. **Correct.**
- **Galois/norm.** $[\mathbb Q(\omega):\mathbb Q]=\varphi(8)=4$. The embeddings are $\sigma_a:\omega\mapsto\omega^a$, $a\in\{1,3,5,7\}$, and $\sigma_1$ is the given embedding in $\mathbb C$. $\det M\in\mathbb Z[\omega]$ is nonzero, since $\det G\ne0$ by independence. So $N(\det M)=\prod_a\sigma_a(\det M)$ is a nonzero rational integer. **Correct.**
- **Moduli.** $\sigma_a(\sqrt2)=\omega^a+\omega^{-a}=2\cos(a\pi/4)$. This is $+\sqrt2$ for $a=1,7$ and $-\sqrt2$ for $a=3,5$. Also $|\sigma_a(\omega^e)|=1$. So $|\sigma_a(M_{ij})|=|M_{ij}|$ entrywise. Moreover $\sigma_a(\det M)=\det\sigma_a(M)$, because $\sigma_a$ is a ring homomorphism. **Correct.**
- **Hadamard.** Hadamard's inequality holds for any complex matrix, so the matrix need not be Hermitian. Row $i$ has squared norm $2^\Delta\sum_j|G_{ij}|^2\le m2^\Delta$, because $|G_{ij}|\le1$. So $|\det\sigma_a(M)|\le(m2^\Delta)^{m/2}$. Dividing $|N|\ge1$ by the three nontrivial conjugates gives $|\det M|\ge(m2^\Delta)^{-3m/2}$. **Correct.**
- **$\det G$ versus $\det M$.** For an $m\times m$ matrix, $\det G=2^{-m\Delta/2}\det M$, and $\det G>0$ because $G\succ0$. So $\det G\ge2^{-m\Delta/2-3m\Delta/2}m^{-3m/2}=2^{-2m\Delta}m^{-3m/2}$. **Correct.**
- **Eigenvalue step.** The eigenvalues are nonnegative and sum to $\mathrm{tr}\,G=m$, so each is at most $m$. Then $\det G\le\lambda_{\min}m^{m-1}$, which gives $\lambda_{\min}\ge2^{-2m\Delta}m^{-3m/2-m+1}\ge2^{-2m\Delta}m^{-5m/2}$. **Correct**, with a spare factor $m$.
- The bound does not depend on $n$, which proves "for every $n$".

### Sanity checks

- $m=1$: $G=(1)$, and the bound $2^{-2\Delta}\le1$ holds.
- $|0\rangle,|+\rangle$ on one qubit: $L=\langle Z\rangle,\langle X\rangle$, so $D=1$, and the overlap is $2^{-1/2}=2^{-1/2}\omega^0$. In standard form, $r=0$, $s=1$ and $S=1$, so $|S|^2=2^{0+1-1}$. With $\Delta=1$, $M=\begin{pmatrix}\sqrt2&1\\1&\sqrt2\end{pmatrix}$ and $\det M=1$. The conjugate $\sigma_3(M)=\begin{pmatrix}-\sqrt2&1\\1&-\sqrt2\end{pmatrix}$ also has determinant $1$, so $N=1$. Then $\det G=\tfrac12\ge2^{-4}2^{-3}$, and $\lambda_{\min}=1-2^{-1/2}\approx0.293\ge2^{-4}2^{-5}$.
- $|+\rangle,|{+i}\rangle$: the overlap is $(1+i)/2=2^{-1/2}\omega$, and $D=1$ because $\langle X\rangle\cap\langle Y\rangle=0$. The exponent is odd, which shows that genuine 8th roots occur, not only 4th roots.
- $|0\rangle,|1\rangle$: $D=0$ and $\epsilon(Z)=-1$, so the overlap is $0$, consistent with 1(a).
- The comparison in the Description with $\{|0\rangle,|+\rangle\}^{\otimes n}$ is also right. The Gram matrix is a tensor power, so $\lambda_{\min}=(1-2^{-1/2})^n$, and $\Delta=n$ because $D$ is additive over tensor factors.

### Required fixes

None.

### Optional fixes

1. Lemma 1(a): replace "quotient of two sign homomorphisms" by the argument above with $g_Pg_Q=g_{P+Q}$. Also replace "only when $h=\pm g$ up to the identity" by "only when $gh\propto I$".
2. Lemma 2 can be sharpened at no cost. $\sigma_7$ is complex conjugation and $\det M=2^{m\Delta/2}\det G$ is real, so $\det M\in\mathbb Z[\sqrt2]$ and $N_{\mathbb Q(\omega)/\mathbb Q}=N_{\mathbb Q(\sqrt2)/\mathbb Q}^2$. Then $|\det M|\cdot|\sigma_3(\det M)|\ge1$ gives $|\det M|\ge(m2^\Delta)^{-m/2}$. That means $\det G\ge2^{-m\Delta}m^{-m/2}$ and $\lambda_{\min}\ge2^{-m\Delta}m^{-3m/2+1}$, half the exponent in $\Delta$. The sharper bound passes to Theorem 3 (another card), but the stated bound is already correct.
3. Notation clash: Lemma 1(c) uses $m=r+s-D$, while Lemma 2 uses $m$ for the list size. Rename one of them.
4. Cite the standard form precisely (Dehaene–De Moor 2003, Theorem 5; or Van den Nest 2010). Say that $\ell,q$ take values in $\{0,1\}$ and that any integer lift works.

Verdict: Correct

# 03-referee-s44621

## Referee report on S44621

Referee: fresh-context agent, 2026-12-03. Object: the `## Statement` of S44621 (parts 1 and 2). Proof: `README.md#01-floor`, Theorem 3 and Corollary 4. Lemmas 1 and 2 there are the Statement of [[S44620]] (parts 1, 2, 3), taken as given; only their application is checked.

### Step 1. Pigeonhole over scale intervals

- $a=4k^2>1$, $b=6k\log_2(2k)>0$, $T_0=0$, $T_{t+1}=aT_t+b$. So $T_t$ is strictly increasing and the $K+1$ half-open intervals $(T_t,T_{t+1}]$, $0\le t\le K$, are pairwise disjoint.
- There are $K=\binom k2$ numbers $D_{ij}$ ($i<j$). Each lies in at most one interval, so at most $K$ intervals are hit and some $t\le K$ has none. Correct. ($T_{K+1}$ is defined, so $t=K$ is allowed.)
- Remark: $D_{ij}=0$ is possible for independent states (e.g. $|0\rangle,|1\rangle$, orthogonal with equal Lagrangians). Such values lie in no interval and are joined at every scale. Harmless; see Step 3.

### Step 2. Clusters, diameter, cross-cluster entries

- Edges: $D_{ij}\le T_t$; clusters = connected components. In a component of size $m$, any two indices are joined by a path of at most $m-1\le k-1$ edges, so by S44620(1) (triangle inequality) $D_{ij}\le(m-1)T_t\le(k-1)T_t$. Correct.
- Across clusters there is no edge, so $D_{ij}>T_t$; the interval $(T_t,T_{t+1}]$ is empty of distances, so $D_{ij}>T_{t+1}$. By S44620(1), $|G_{ij}|\in\{0,2^{-D_{ij}/2}\}$, hence $|G_{ij}|<2^{-T_{t+1}/2}$. Correct (phase-independent, so the rephasing is irrelevant here).

### Step 3. Blocks and Lemma 2

- Each diagonal block of $G_0$ is the Gram matrix of a sublist of an independent list, hence of an independent list of $m$ unit stabilizer states. $\lambda_{\min}(G_0)$ is the minimum over blocks.
- $T_t$ is in general not an integer. Since the $D_{ij}$ are integers, $D_{ij}\le(k-1)T_t$ implies $D_{ij}\le\Delta:=\lfloor(k-1)T_t\rfloor$, an integer $\ge0$; the diagonal $D_{ii}=0\le\Delta$ too. So S44620(3) applies exactly as stated, giving $\lambda_{\min}\ge2^{-2m\Delta}m^{-5m/2}$.
- Monotonicity: $\Delta\ge0$ makes $2^{-2m\Delta}$ nonincreasing in $m$, and $m^{-5m/2}$ is decreasing for $m\ge1$; with $m\le k$ and $\Delta\le(k-1)T_t$ this gives $\ge2^{-2k(k-1)T_t}k^{-5k/2}=L_t$. Correct. A block with $\Delta=0$ (including the $D=0$ case of Step 1) is covered by the same lemma.
- The eigenvalues of $G$ do not depend on the phases of the states, so applying S44620(3) (stated for the Gram matrix with no phase condition) is legitimate.

### Step 4. Operator norm of $E$ and Weyl

- $E$ is Hermitian, zero on the diagonal blocks, with at most $k-m\le k-1$ nonzero entries per row, each of modulus $<2^{-T_{t+1}/2}$. For Hermitian $E$, $\|E\|\le\max_i\sum_j|E_{ij}|$ (Schur test), so $\|E\|\le(k-1)2^{-T_{t+1}/2}$. Correct; $E=0$ when there is one cluster.
- Weyl: $\lambda_{\min}(G_0+E)\ge\lambda_{\min}(G_0)-\|E\|\ge L_t-(k-1)2^{-T_{t+1}/2}$. Correct.

### Step 5. The recursion is large enough

- $(k-1)2^{-T_{t+1}/2}\le L_t/2$ is, after $\log_2$, $T_{t+1}\ge2+2\log_2(k-1)+4k(k-1)T_t+5k\log_2k$. I re-derived this; it matches the file (for $k=2$ the term $\log_2(k-1)=0$).
- $aT_t=4k^2T_t\ge4k(k-1)T_t$ as $T_t\ge0$.
- $b=6k\log_2(2k)=6k+6k\log_2k$, and $6k+6k\log_2k\ge2+2\log_2(k-1)+5k\log_2k$ iff $6k+k\log_2k\ge2+2\log_2(k-1)$, true for all $k\ge2$ since $6k\ge12$ and $2\log_2(k-1)<6k-2$. Correct.
- Hence $\lambda_{\min}(G)\ge L_t/2\ge L_K/2$, since $t\le K$, $T_t\le T_K$, and $L$ is decreasing in $T$.

### Step 6. Constants

- $T_K=b(a^K-1)/(a-1)\le ba^K/(4k^2-1)$, so $2k(k-1)T_K\le\frac{2k(k-1)}{4k^2-1}ba^K\le ba^K$ since $2k(k-1)\le4k^2-1$. The file writes the factor as $\frac{2k^2}{4k^2-1}$, a valid (larger) upper bound, still $\le1$.
- $a^K=(4k^2)^{k(k-1)/2}=(2k)^{k(k-1)}$. So $2k(k-1)T_K\le6k\log_2(2k)(2k)^{k(k-1)}$.
- $L_K/2=\tfrac12k^{-5k/2}2^{-2k(k-1)T_K}\ge\tfrac12k^{-5k/2}2^{-6k\log_2(2k)(2k)^{k(k-1)}}=c(k)$. Correct.
- $k=1$: a single unit vector has Gram $[1]$, $\lambda_{\min}=1=c(1)$. So part 1 holds for all $k\ge1$ and all $n$; nothing in the argument depends on $n$.

### Step 7. Monotonicity of $c$

- For $k\ge2$, $c(k)$ is a product of $\tfrac12$, $k^{-5k/2}$ (decreasing) and $2^{-E(k)}$ with $E(k)=6k\log_2(2k)(2k)^{k(k-1)}$ (increasing). So $c$ is decreasing on $k\ge2$, and $c(2)=\tfrac12\cdot2^{-5}\cdot2^{-192}<1=c(1)$. So $c$ is nonincreasing on $k\ge1$. Correct.

### Step 8. Corollary 4 (part 2 of the Statement)

- $W$ is spanned by $k\ge1$ unit vectors, so $W\ne0$. A maximal linearly independent sublist spans $W$ (each other list element is dependent on it), so it is a basis of $W$ of size $1\le d\le k$, consisting of unit stabilizer states in $W$.
- $d=1$: Gram $[1]$, $\lambda_{\min}=1\ge c(k)$ (this is the $\dim W=1$ case). $d\ge2$: Theorem 3 gives $\lambda_{\min}\ge c(d)\ge c(k)$ by Step 7. Correct.
- Fidelity: for unit $u=\sum_jc_jb_j$, $\langle b_i|u\rangle=(Gc)_i$, so $\sum_i|\langle b_i|u\rangle|^2=c^*G^2c$. As $G\succeq0$, $G^2-\lambda_{\min}G=G^{1/2}(G-\lambda_{\min})G^{1/2}\succeq0$, so $c^*G^2c\ge\lambda_{\min}c^*Gc=\lambda_{\min}\|u\|^2=\lambda_{\min}$. Some $i$ has $|\langle b_i|u\rangle|^2\ge\lambda_{\min}/d\ge c(k)/k$, and $s=b_i$ is a unit stabilizer state in $W$. Correct.
- The Statement's "some sublist of the spanning list is a basis" is exactly what the proof provides.

### Required fixes

None.

### Optional fixes

1. Theorem 3, Constants: replace $\frac{2k^2}{4k^2-1}$ by $\frac{2k(k-1)}{4k^2-1}$ (the written factor is a correct upper bound, but the step reads as if it were an identity).
2. Theorem 3, Split: say explicitly that $\Delta=\lfloor(k-1)T_t\rfloor$ is used because $T_t$ is not an integer and the $D_{ij}$ are, and that $2^{-2m\Delta}m^{-5m/2}$ is nonincreasing in $m$ (both are used silently; both are true).
3. Theorem 3, Split: name the bound $\|E\|\le\max$ row sum (Schur test / Gershgorin for Hermitian matrices).
4. Corollary 4: $c(1)=1$ is already part of the definition in the card; "read as 1" can go.
5. Optional remark: $D_{ij}=0$ can occur for distinct independent (orthogonal) states; it is handled since such pairs are always in one cluster and Lemma 2 covers $\Delta=0$.

Verdict: Correct
