# auto-S43822-n-independent-floor

Agent B, claim on S43822 (Q IN-SPAN). Opened 2026-12-03. Reserved ids S44620-S44659. I first took S44580-S44619, but PR 143 (agent E, lower number) reserved it first. PR 141 (mine) holds S44540-S44579.

This is a new claim on a card my pull request 133 already worked on (closed lists). Here the method is different: arithmetic of stabilizer overlaps and the triangle inequality, with no closedness.

## Card and why

S43822 asks for an in-span stabilizer basis with Gram $\lambda_{\min}\ge A^{-1}k^{-C}$, independent of $n$. It gives S42120 (S43823) and so the goal S41800 (S42121). The known $n$-independent conditioning results use superspaces ($\tau_{\rm stab}$, S40887). No in-span bound independent of $n$ is carded, even qualitatively.

## Method

Target: every linearly independent list of $k$ unit stabilizer states has $\lambda_{\min}(G)\ge c(k)>0$, with $c(k)$ explicit and independent of $n$.
1. With canonical phases, overlaps are $0$ or $2^{-D/2}$ times an 8th root of unity, where $D$ is the unsigned Lagrangian distance. $D$ obeys the triangle inequality.
2. Algebraic floor: at diameter $\Delta$, $2^{\Delta/2}G$ has entries in $\mathbb Z[\omega]$. The norm of its determinant is a nonzero integer, and Hadamard's bound then gives $\lambda_{\min}\ge2^{-2k\Delta}k^{-5k/2}$.
3. Multiscale: pigeonhole a scale gap among the $\binom k2$ distances, cluster below the gap, bound cross-cluster entries above it, and use Weyl perturbation.
4. Corollary: IN-SPAN with an explicit doubly exponential $c(k)$; IN-FID with $c(k)/k$.

## Log

- Run 42: claim opened (PR 144). Proofs in `README.md#01-floor`: Lemma 1 (overlap arithmetic, triangle inequality), Lemma 2 (algebraic floor $2^{-2m\Delta}m^{-5m/2}$ at diameter $\Delta$), Theorem 3 (scale gap, $n$-independent $c(k)$), Corollary 4 (IN-SPAN and in-span fidelity with $c(k)$).
  - Cards S44620 (Lemmas 1 and 2) and S44621 (Theorem 3 and Corollary 4). The build is clean. Two fresh-context referees are launched.
  - S44621: Correct, with no required fixes; its optional fixes are applied in `README.md#01-floor`. S44620: Correct, with no required fixes; its wording fixes and the free sharpening are applied in `README.md#01-floor`. Both cards are refereed.
- For a later claim: the polynomial question needs the true size of $\det G$. Lists with geometrically growing distances are the test case for removing the second exponential.

# 01-floor

## 01 An n-independent floor for Gram matrices of stabilizer states

Notation:
- $\omega=e^{i\pi/4}$.
- For a stabilizer state $\phi$ on $n$ qubits, $L_\phi\subset\mathbb F_2^{2n}$ is its stabilizer group modulo phases, a Lagrangian subspace of dimension $n$.
- $D(\phi,\psi)=n-\dim(L_\phi\cap L_\psi)$, the distance of [[S42229]].
- $G$ is the Gram matrix $G_{ij}=\langle\phi_i|\phi_j\rangle$ of a list of unit stabilizer states.

### Lemma 1 (overlap arithmetic)

(a) $|\langle\phi|\psi\rangle|^2\in\{0,2^{-D(\phi,\psi)}\}$.

(b) $D(\phi_1,\phi_3)\le D(\phi_1,\phi_2)+D(\phi_2,\phi_3)$.

(c) Each unit stabilizer state can be multiplied by a phase so that, for any two of the rephased states, $\langle\phi|\psi\rangle$ is $0$ or $2^{-D(\phi,\psi)/2}\omega^e$ for an integer $e$.

*Proof.*
- (a) Write $\Pi_\phi=|\phi\rangle\langle\phi|=2^{-n}\sum_{g\in S_\phi}g$, with $S_\phi$ the signed stabilizer group.
  - Then $|\langle\phi|\psi\rangle|^2=\mathrm{tr}(\Pi_\phi\Pi_\psi)=4^{-n}\sum_{g\in S_\phi,h\in S_\psi}\mathrm{tr}(gh)$.
  - $\mathrm{tr}(gh)\ne0$ only when $gh\propto I$, i.e. both lie over the same $P\in L_\phi\cap L_\psi$. Then $\mathrm{tr}(gh)=2^n\epsilon(P)$, where $g_P,h_P$ are the elements over $P$ in the two groups and $h_P=\epsilon(P)g_P$.
  - $\epsilon$ is a character of $L_\phi\cap L_\psi$: from $g_Pg_Q=g_{P+Q}$ and $h_Ph_Q=h_{P+Q}$ (the cocycle of fixed Hermitian representatives cancels in the ratio) we get $\epsilon(P)\epsilon(Q)=\epsilon(P+Q)$. So the sum is $2^{-n}|L_\phi\cap L_\psi|=2^{-D}$ if $\epsilon$ is trivial, and $0$ otherwise.
- (b) $\dim(L_1\cap L_3)\ge\dim(L_1\cap L_2\cap L_3)\ge\dim(L_1\cap L_2)+\dim(L_2\cap L_3)-\dim L_2$. Subtract from $n$.
- (c) By the standard form of stabilizer states (Dehaene and De Moor 2003, Theorem 5), each state is a phase times $2^{-r/2}\sum_{x\in A}i^{\ell(x)}(-1)^{q(x)}|x\rangle$, with $A$ an affine subspace of dimension $r$. Drop the phase.
  - For two such states, of dimensions $r$ and $s$, $S:=2^{(r+s)/2}\langle\phi|\psi\rangle$ is a sum of elements of $\{\pm1,\pm i\}$, so $S\in\mathbb Z[i]$.
  - By (a), $|S|^2$ is $0$ or $2^{m}$ with $m=r+s-D$ an integer.
  - In $\mathbb Z[i]$ the only prime above $2$ is $1+i$, and $|1+i|^2=2$. So $S=i^a(1+i)^m$ by unique factorization.
  - Hence $\langle\phi|\psi\rangle=2^{-D/2}i^a\big(\tfrac{1+i}{\sqrt2}\big)^m=2^{-D/2}\omega^{2a+m}$. $\square$

Rephasing the list conjugates $G$ by a diagonal unitary and does not change its eigenvalues. So from now on the phases are those of (c).

### Lemma 2 (algebraic floor at bounded diameter)

Let $\phi_1,\dots,\phi_m$ be linearly independent unit stabilizer states with $D(\phi_i,\phi_j)\le\Delta$ for all $i,j$, with $\Delta\ge0$ an integer. Then
$$\lambda_{\min}(G)\ge2^{-2m\Delta}m^{-5m/2}.$$

*Proof.*
- Put $M=2^{\Delta/2}G$. Each entry is $0$ or $(\sqrt2)^{\Delta-D_{ij}}\omega^{e_{ij}}$, with $\Delta-D_{ij}\ge0$. Since $\sqrt2=\omega+\omega^7$, $M$ has entries in $\mathbb Z[\omega]$.
- By independence $\det G\ne0$, so $\det M$ is a nonzero algebraic integer of $\mathbb Q(\omega)$, a field of degree $4$.
- The norm $\prod_\sigma\sigma(\det M)$, over the four embeddings $\omega\mapsto\omega^a$ ($a$ odd), is a nonzero rational integer, so its modulus is at least $1$.
- Each $\sigma$ preserves the modulus of every entry, since $\sigma(\sqrt2)=\pm\sqrt2$ and $\sigma$ maps roots of unity to roots of unity. Row $i$ of $\sigma(M)$ has squared norm $2^\Delta\sum_j|G_{ij}|^2\le m2^\Delta$.
- By Hadamard's inequality, $|\sigma(\det M)|=|\det\sigma(M)|\le(m2^\Delta)^{m/2}$. So $|\det M|\ge(m2^\Delta)^{-3m/2}$.
- Then $\det G=2^{-m\Delta/2}\det M\ge2^{-2m\Delta}m^{-3m/2}$.
- $G\succeq0$ has every eigenvalue at most $\mathrm{tr}\,G=m$. So $\lambda_{\min}\ge\det G/m^{m-1}\ge2^{-2m\Delta}m^{-5m/2}$. $\square$

*Sharpening* (referee). $M$ is Hermitian, so $\det M$ is real. Complex conjugation is one of the four embeddings, which gives $|\det M|^2\cdot|\sigma_3(\det M)\sigma_5(\det M)|\ge1$. Hence $|\det M|\ge(m2^\Delta)^{-m/2}$ and $\lambda_{\min}\ge2^{-m\Delta}m^{-3m/2+1}$. The stated bound is kept, and Theorem 3 does not use the sharpening.

(In Lemma 1(c) the exponent $m=r+s-D$ is a local letter, unrelated to the list size $m$ of Lemma 2.)

### Theorem 3 (n-independent floor)

Let $k\ge2$, and let $\phi_1,\dots,\phi_k$ be linearly independent unit stabilizer states on any number $n$ of qubits. Then
$$\lambda_{\min}(G)\ \ge\ c(k):=\tfrac12\,k^{-5k/2}\,2^{-6k\log_2(2k)\,(2k)^{k(k-1)}}.$$
For $k=1$, $\lambda_{\min}=1$.

*Proof.*
- Write $D_{ij}=D(\phi_i,\phi_j)$, integers. There are $K=\binom k2$ of them for $i<j$.
- Put $a=4k^2$, $b=6k\log_2(2k)$, $T_0=0$ and $T_{t+1}=aT_t+b$.
- The $K+1$ intervals $(T_t,T_{t+1}]$, $0\le t\le K$, are disjoint. So for some $t\le K$ no $D_{ij}$ lies in $(T_t,T_{t+1}]$. Fix this $t$.
- **Clusters.** Join $i$ and $j$ when $D_{ij}\le T_t$, and let the clusters be the connected components.
  - Inside a cluster of size $m$, two indices are joined by a path of at most $m-1\le k-1$ edges. By Lemma 1(b), $D_{ij}\le(k-1)T_t$.
  - Across clusters, $D_{ij}>T_t$, hence $D_{ij}>T_{t+1}$ by the choice of $t$. By Lemma 1(a), $|G_{ij}|<2^{-T_{t+1}/2}$.
- **Split.** $G=G_0+E$, with $G_0$ the block-diagonal part (one block per cluster) and $E$ the cross-cluster part.
  - Each block is the Gram matrix of an independent sublist of size $m\le k$ and diameter at most $\Delta=\lfloor(k-1)T_t\rfloor$. Lemma 2 gives $\lambda_{\min}\ge2^{-2k(k-1)T_t}k^{-5k/2}=:L_t$, using $m\le k$.
  - The floor in $\Delta$ is there because Lemma 2 needs an integer, and the $D_{ij}$ are integers. The bound of Lemma 2 does not increase with $m$, which is why $m\le k$ may be used. Pairs with $D_{ij}=0$ (for instance $|0\rangle,|1\rangle$) always lie in one cluster and are covered by $\Delta=0$.
  - $E$ is Hermitian with at most $k-1$ nonzero entries per row. By the Schur test (maximum absolute row sum), $\|E\|\le(k-1)2^{-T_{t+1}/2}$.
- **Weyl.** $\lambda_{\min}(G)\ge L_t-(k-1)2^{-T_{t+1}/2}$. This is at least $L_t/2$ as soon as $T_{t+1}\ge2+2\log_2(k-1)+4k(k-1)T_t+5k\log_2k$.
  - That holds, because $aT_t\ge4k(k-1)T_t$ and $b=6k+6k\log_2k\ge2+2\log_2(k-1)+5k\log_2k$.
- **Constants.** So $\lambda_{\min}(G)\ge L_t/2\ge L_K/2$, as $T_t$ increases in $t$.
  - $T_K=b(a^K-1)/(a-1)$, so $2k(k-1)T_K\le\frac{2k(k-1)}{4k^2-1}\,b\,a^K\le b\,a^K=6k\log_2(2k)(2k)^{k(k-1)}$.
  - This gives $c(k)$. $\square$

### Corollary 4 (IN-SPAN with an n-independent function)

Let $W$ be spanned by $k\ge1$ unit stabilizer states, on any number of qubits.
- (a) Some sublist of the spanning list is a basis of $W$ made of stabilizer states in $W$, with Gram $\lambda_{\min}\ge c(k)$.
- (b) Every unit $u\in W$ has $|\langle s|u\rangle|^2\ge c(k)/k$ for some stabilizer state $s\in W$.

So the question [[S43822]] has a positive answer with $c(k)$ in place of $A^{-1}k^{-C}$, uniformly in $n$.

*Proof.*
- (a) A maximal linearly independent sublist is a basis of $W$ of size $d\le k$. Theorem 3 gives $\lambda_{\min}\ge c(d)\ge c(k)$, since $c$ decreases in $k$, with $c(1)=1$.
- (b) Write $u=\sum c_ib_i$ in that basis. Then $\sum_i|\langle b_i|u\rangle|^2=c^*G^2c\ge\lambda_{\min}c^*Gc=\lambda_{\min}$, so some $i$ has $|\langle b_i|u\rangle|^2\ge\lambda_{\min}/d$. $\square$

### Remarks

- The only $n$-independent conditioning bounds carded before are for superspaces ($\tau_{\rm stab}$, [[S40887]]: $\tau_{\rm stab}(V)\le4\cdot2^{6s^{2/3}\log_2(2s)}$). Corollary 4 is the first in-span one, but it is doubly exponential.
- Lemma 2 is singly exponential at bounded diameter. The doubly exponential loss comes only from the scale gaps: a list whose distances grow geometrically with ratio about $k^2$ is the case where the argument is wasteful.
- The arithmetic uses only that the entries of $2^{\Delta/2}G$ are algebraic integers of bounded degree. The polynomial question needs the true size of $\det G$, not a lower bound for a nonzero algebraic integer.
