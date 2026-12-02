# S42005, bounding side: is $R_2/C_2$ bounded for bilinear rank methods?

Status: complete (2026-12-02). Not refereed. Sections 4 and 5 were written first; read them first.

Question card: `ledger/cards/S42005-Q-do-bilinear-rank-methods-certify-unbounded-stabilizer-rank.md`.
Background: S42002 and `attacks/auto-S41800-literature-watch/05-linear-rank-barrier.md`, `07-referee-S42002-second.md`, `08-degree-k-note.md`.

Notation: $N=2^n$; $\mathrm{Stab}_n$ the set of $n$-qubit stabilizer states; for linear $\Phi:\mathbb C^N\otimes\mathbb C^N\to\mathbb C^{a\times b}$,
$R_2(\Phi)=\max_\psi\mathrm{rank}\,\Phi(\psi\otimes\psi)$, $C_2(\Phi)=\max_{s,s'\in\mathrm{Stab}_n}\mathrm{rank}\,\Phi(s\otimes s')$, and $B_2(\Phi)=\max_{\psi,\psi'}\mathrm{rank}\,\Phi(\psi\otimes\psi')$.

Every statement is labelled PROVED, SKETCH or OPEN.

## 0. Summary of results

**S42005 is answered: the supremum is finite, and less than $4$.** The proof is two applications of the Statement of S42002, one per slot (Lemma 4.1). The general form:

- **Main Theorem (Section 5). PROVED.** For every $n,k$ and every nonzero linear $\Phi:(\mathbb C^N)^{\otimes k}\to\mathbb C^{a\times b}$, some product of $k$ stabilizer states has rank at least $(\frac{N+1}{2N})^kB_k$, where $B_k$ is the largest rank of $\Phi$ on arbitrary product vectors. So $\max_\psi\mathrm{rank}\,\Phi(\psi^{\otimes k})<2^kC_k$. The exact supremum of $R_k/C_k$ is $\rho_1(n)^k$, the $k$-th power of the degree-one supremum; for $k=2$ it lies in $[\frac94,4]$ over all $n$ and equals $\frac{36}{25}$ at $n=1$.
- **Consequences. PROVED.** The certificate $\chi(\psi)^k\ge R_k/C_k$ proves at most $\chi\ge2$, for every $k$. With the symmetrised count $\binom{r+k-1}{k}$ it proves at most $\chi\ge k+1$ (asymptotically about $0.294k$). Maps linear in some slots and antilinear in others (flattenings of $\psi\psi^\dagger$) are covered. Fixed-error versions are covered.
- **Where the barrier stops (Section 4.4). PROVED.** A method that bounds the free terms separately by coincidence pattern is not excluded when $k>r$: polynomials of degree $k\ge r+1$ vanishing on all spans of $r$ stabilizer states are such methods. For $r\ge k$ subadditivity still cannot certify beyond about $1.3k$. In every version the degree must be at least a constant times the bound being certified.
- **The direct second-moment method (Sections 1, 2). PROVED.** Moments for pairs: $\mathbb EX^2\propto\tau^2+\pi_1+\pi_2+\pi_{12}$, $\mathbb EY\propto\pi_a+\pi_b+\pi_{1a}+\pi_{2a}$. Output scaling controls $\pi_a,\pi_b$ only. The mixed purities can be of order $R^2$ for an exactly balanced map, and then the one-shot bound is off by a factor $R$. It gives only $C_2\gtrsim B_2/(2N)$. The iteration works because the scaling is redone on each slice.
- **Subclasses (Section 3).** Hadamard-product maps: ratio below $2$, exactly $\rho_1(n)$. Diagonal maps: exactly $p_n^{-k}$ ($p_n$ from the hyperplane problem); $\frac{36}{25}$ at $n=1$, $\frac{16}9$ at $n=2$ for $k=2$. Symmetric diagonal maps at $n=1$: exactly $\frac97$.
- **OPEN.** Whether symmetric maps can have $R_k/C_k^\vee>k+1$ (needed for a symmetrised method to certify $\chi\ge3$); the value of $\rho_1(n)$; see Section 6.

## 1. Second-moment method for pairs

This is the direct method the brief asks for. It is not needed for Section 4 and, as Section 2 shows, on its own it is much weaker.

Setup. Write $\Phi(u\otimes v)=\sum_{x,y}u_xv_yA_{xy}$ with $A_{xy}\in\mathbb C^{a\times b}$, and let $|\Phi\rangle\in\mathbb C^N_1\otimes\mathbb C^N_2\otimes\mathbb C^a\otimes\mathbb C^b$ be the tensor with entries $(A_{xy})_{\alpha\beta}$, so that as a vector of $\mathbb C^a\otimes\mathbb C^b$
$$\Phi(u\otimes v)=(\langle\bar u|\otimes\langle\bar v|\otimes I_a\otimes I_b)|\Phi\rangle .$$
Let $\rho=|\Phi\rangle\langle\Phi|$ (not normalised), $\tau=\langle\Phi|\Phi\rangle=\sum_{x,y}\|A_{xy}\|_F^2$, and for a subset $S$ of the four factors $\{1,2,a,b\}$ let $\rho_S$ be the marginal of $\rho$ on $S$ and $\pi_S=\mathrm{tr}\,\rho_S^2$. Then $\pi_\emptyset=\tau^2$, $\pi_S=\pi_{S^c}$ (the tensor is a pure state), and with $F_S$ the swap of the two copies of the factors in $S$, $\mathrm{tr}[\rho^{\otimes2}F_S]=\pi_S$. In matrix terms: $\rho_a=\sum A_{xy}A_{xy}^\dagger$ and $\rho_b=(\sum A_{xy}^\dagger A_{xy})^{\mathsf T}$ are the $Q_a,Q_b$ of S42002; $\rho_{12}$ is the Gram matrix $\mathrm{tr}(A_{xy}^\dagger A_{x'y'})$ up to transpose; $\rho_1,\rho_2$ are its partial traces.

For unit vectors $u,v$ let $M=\Phi(u\otimes v)$, $G=M^\dagger M$, $X=\mathrm{tr}\,G$, $Y=\mathrm{tr}\,G^2$. With $P_w=|w\rangle\langle w|$:
$$X=\mathrm{tr}[\rho\,(P_{\bar u}\otimes P_{\bar v}\otimes I_{ab})],\qquad Y=\mathrm{tr}[\rho^{\otimes2}(P_{\bar u}^{\otimes2}\otimes P_{\bar v}^{\otimes2}\otimes F_a\otimes I_b)],$$
the second because $\mathrm{tr}(M^\dagger M)^2$ is the purity of the $a$-marginal of the vector $|M\rangle\in\mathbb C^a\otimes\mathbb C^b$.

Averages. Let $s,s'$ be independent uniform stabilizer states. Their conjugates are again uniform stabilizer states, and $\mathbb E\,P_s=I/N$, $\mathbb E\,P_s^{\otimes2}=(I+F)/(N(N+1))$. Therefore

**Proposition 1.1 (moments). PROVED.**
$$\mathbb E\,X=\frac{\tau}{N^2},\qquad\mathbb E\,X^2=\frac{\tau^2+\pi_1+\pi_2+\pi_{12}}{N^2(N+1)^2},\qquad\mathbb E\,Y=\frac{\pi_a+\pi_b+\pi_{1a}+\pi_{2a}}{N^2(N+1)^2}.$$
Proof. $\mathbb EX^2=\mathrm{tr}[\rho^{\otimes2}(I+F_1)(I+F_2)]/(N(N+1))^2$ and the four terms are $\pi_\emptyset,\pi_1,\pi_2,\pi_{12}$. $\mathbb EY=\mathrm{tr}[\rho^{\otimes2}(I+F_1)(I+F_2)F_a]/(N(N+1))^2$ and the four terms are $\pi_a,\pi_{1a},\pi_{2a},\pi_{12a}=\pi_b$. $\square$

Check against degree one: with one input factor the same computation gives $\mathbb EX^2=(\tau^2+\pi_1)/(N(N+1))$ and $\mathbb EY=(\pi_a+\pi_b)/(N(N+1))$, which are the formulas of S42002 ($\pi_1=\mathrm{tr}\,Q_N^2$).

**Proposition 1.2 (the resulting bound). PROVED.** For every nonzero $\Phi$,
$$C_2(\Phi)\ \ge\ \frac{\tau^2+\pi_1+\pi_2+\pi_{12}}{\pi_a+\pi_b+\pi_{1a}+\pi_{2a}},\qquad\mathbb E_{s,s'}\mathrm{rank}\,\Phi(s\otimes s')\ \ge\ \Big(1+\frac1N\Big)^2\frac{\tau^2}{\pi_a+\pi_b+\pi_{1a}+\pi_{2a}} .$$
Proof. As in S42002, Step 4: with $\lambda=\mathbb EX^2/\mathbb EY$, $\mathbb E[X^2-\lambda Y]=0$, the pairs with $\Phi(s\otimes s')=0$ contribute $0$, some pair has $\Phi(s\otimes s')\ne0$ because products of stabilizer states span, so some pair with $\Phi(s\otimes s')\ne0$ has $\mathrm{rank}\ge X^2/Y\ge\lambda$. The average form is Cauchy-Schwarz, $\mathbb EX\le(\mathbb E[X^2/Y])^{1/2}(\mathbb EY)^{1/2}$ with $X^2/Y:=0$ where $\Phi(s\otimes s')=0$. $\square$

The two mixed purities are $\pi_{1a}=\pi_{2b}$ and $\pi_{2a}=\pi_{1b}$: first input slot together with the row space, and first input slot together with the column space. For degree $k$ the same computation gives $2^k$ terms each: $\mathbb EX^2\propto\sum_{S\subseteq[k]}\pi_S$, $\mathbb EY\propto\sum_{S\subseteq[k]}\pi_{S\cup\{a\}}$.

## 2. What scaling can do

**Which operations are free.**
- Output side: $\Phi\mapsto L\Phi(\cdot)K$ with $L,K$ invertible changes no rank; compressions $P\Phi(\cdot)J$ do not raise ranks. As in S42002 one compresses at a pair $(\psi_0,\psi_0')$ of rank $R:=B_2$ to $R\times R$ with an invertible element in the span of the $A_{xy}$, and Lemma N of `07-referee-S42002-second.md` (applied to the $N^2$ matrices $A_{xy}$) gives $\rho_a,\rho_b\to I_R$, so $\tau\to R$, $\pi_a,\pi_b\to R$.
- Input side: a linear map $W$ of $\mathbb C^N\otimes\mathbb C^N$ is free only if it maps the set of lines $\{[s\otimes s']\}$ to itself, since $C_2(\Phi\circ W)$ is the maximum over $W(\text{free set})$. This holds for $U\otimes U'$ with $U,U'$ Clifford and for the swap. These are unitary and leave every $\pi_S$ unchanged (the swap exchanges $\pi_{1a}$ and $\pi_{2a}$), so they do nothing for Proposition 1.2. I did not determine the full linear stabiliser of the free set (OPEN, not needed).
- $W\otimes W$ with $W\in GL_N$ preserves $\{\psi\otimes\psi\}$, hence $R_2$, but moves the free set to $\{Ws\otimes Ws'\}$, which is not a 2-design in each slot. It is not a legitimate normalisation for the second-moment method. What is legitimate is to change the probability measure on pairs of stabilizer states (for example correlated pairs); with correlated pairs the moments involve the fourth-moment (non-design) structure of stabilizer states. I did not pursue this, because Section 4 makes it unnecessary.

**What Proposition 1.2 gives after output scaling. PROVED.**
$$\mathbb E_{s,s'}\mathrm{rank}\,\Phi(s\otimes s')\ \ge\ \Big(1+\frac1N\Big)^2\frac{R^2}{2R+\pi_{1a}+\pi_{2a}}\quad(\text{in the limit of exact normal position}),$$
and the only general control on the mixed purities is $R/N\le\pi_{1a},\pi_{2a}\le\min(NR,R^2)$:
- $\pi_{1a}\le\tau^2=R^2$ and $\pi_{1a}\ge\tau^2/(NR)$ since $\rho_{1a}$ is positive semidefinite of trace $\tau$ on a space of dimension $NR$;
- $\rho_{1a}\le N\,I_1\otimes\rho_a$ (average $\rho_{1a}$ over conjugation by the $N^2$ Pauli matrices on factor 1: the average is $I/N\otimes\rho_a$ and it dominates $\rho_{1a}/N^2$), so $\pi_{1a}\le N\,\mathrm{tr}[\rho_{1a}(I\otimes\rho_a)]=N\pi_a$.

So the one-shot second-moment method proves only $C_2\ge(1+\frac1N)^2B_2/(2+2\min(N,B_2))$, about $B_2/(2N)$. This is better than the counting bound $B_2\le N^2C_2$ and far from Lemma 4.1.

**The loss is real, not an artefact of the estimate. PROVED (example).** Let $a=b=N$ and
$$\Phi_\epsilon(u\otimes v)=c\,uv^{\mathsf T}+\epsilon\,\mathrm{diag}(u\circ v),\qquad c=\sqrt{(1-\epsilon^2)/N},\quad0<\epsilon<1 .$$
So $A_{xy}=cE_{xy}+\epsilon\delta_{xy}E_{xx}$ and $|\Phi_\epsilon\rangle=c\,|\Omega\rangle_{1a}|\Omega\rangle_{2b}+\epsilon\sum_x|xxxx\rangle$ with $|\Omega\rangle=\sum_x|xx\rangle$.
- It is exactly in normal position: $\sum A_{xy}A_{xy}^\dagger=\sum A_{xy}^\dagger A_{xy}=\kappa I$ with $\kappa=(N-1)c^2+(c+\epsilon)^2=1+2c\epsilon$. So $\tau=N\kappa$, $\pi_a=\pi_b=N\kappa^2$.
- $B_2=R_2=C_2=N$: at $u=v=(1,\dots,1)$, a multiple of the stabilizer state $|+\rangle^{\otimes n}$, the value is $cJ+\epsilon I$ ($J$ the all-ones matrix), which is invertible.
- $\rho_{1a}=(c^2N+2c\epsilon)|\Omega\rangle\langle\Omega|+\epsilon^2\sum_x|xx\rangle\langle xx|$, so $\pi_{1a}\ge(1-\epsilon^2+2c\epsilon)^2N^2\to N^2$ as $\epsilon\to0$. Also $\pi_1=N\kappa^2$, and $\pi_2,\pi_{12},\pi_{2a}$ stay bounded by $N\kappa^2$, $O(1)$, $O(1)$ respectively as $\epsilon\to0$.
- Hence the bound of Proposition 1.2 tends to $(N^2+O(N))/(N^2+O(N))$, about $1$, while the truth is $N$.

The map is exactly balanced, so output scaling cannot repair this (a balanced tuple is a minimal vector of its $SL_N\times SL_N$ orbit, and by Kempf-Ness minimal vectors form one orbit of the unitary group, which does not change any $\pi_S$; SKETCH for this uniqueness, I rely on the standard theorem).

**What makes the mixed marginals large.** $\pi_{1a}=\pi_{2b}$ is the purity across the cut (first slot, rows $|$ second slot, columns). A tensor that is a product across this cut is a map $u\otimes v\mapsto\alpha(u)\beta(v)^{\mathsf T}$, of rank one on every product vector. In general the Schmidt rank of $|\Phi\rangle$ across this cut is at least $B_2$ (PROVED: $m$ Schmidt terms give $\Phi(u\otimes v)=\sum_{j\le m}\alpha_j(u)\beta_j(v)^{\mathsf T}$, of rank at most $m$). So $\rho_{1a}$ has rank at least $R$, and $\pi_{1a}$ is of order $R$ when its spectrum is flat and of order $R^2$ when one such rank-one component $\alpha(u)\beta(v)^{\mathsf T}$ carries most of the Hilbert-Schmidt mass. Such a component contributes nothing to any rank and cannot be scaled away, because it is itself balanced. Likewise $\pi_{2a}$ is large when a component $\beta(v)\alpha(u)^{\mathsf T}$ dominates. (The remark in `08-degree-k-note.md` that the mixed marginals are small when $\Phi$ entangles the copies is this statement read in the other direction.)

**Why the iteration of Section 4 does not suffer from this.** After the second slot is fixed to $\psi_0'$, the linear map $u\mapsto\Phi(u\otimes\psi_0')$ is rescaled on its own; the heavy rank-one component becomes $u\mapsto c\,u\,\psi_0'^{\mathsf T}$, which is far from balanced and is scaled down. The scaling is adapted to the slice, and a slice-dependent scaling is not an operation on $\Phi$.

## 3. Subclasses

Theorem 4.2 covers every class with the constant $\rho_1(n)^2\le(\frac{2N}{N+1})^2<4$. What is left for this section is where the constant is better or exact.

**(a) Tensor products and sums. PROVED.** For $\Phi=\Phi_1\otimes\Phi_2$ (Kronecker product of the values) rank is multiplicative: $B_2=R_2=R(\Phi_1)R(\Phi_2)$ (a generic $\psi$ attains both largest ranks) and $C_2=C(\Phi_1)C(\Phi_2)$, so $R_2/C_2=\frac{R(\Phi_1)}{C(\Phi_1)}\cdot\frac{R(\Phi_2)}{C(\Phi_2)}\le\rho_1^2$, and this class already attains the supremum $\rho_1^2$. Sums of $m$ products: every bilinear $\Phi$ is a sum of at most $N^2$ products ($u_x\cdot v_yA_{xy}$), so "sums of few products" is no restriction, and the bound $\rho_1^2$ holds uniformly in $m$ by Lemma 4.1. Block sums $\Phi\oplus\Phi'$ are handled by the average form (Remark 3 after Corollary 4.3).

**(b) Maps through the Hadamard product. PROVED, constant below $2$.** Let $\Phi(u\otimes v)=\Lambda(u\circ v)$ with $\Lambda$ linear on $\mathbb C^N$. Then $R_2(\Phi)=B_2(\Phi)=R(\Lambda)$ and $C_2(\Phi)=C(\Lambda)$, so $R_2/C_2\le\rho_1(n)\le\frac{2N}{N+1}$, and the supremum over this class is exactly $\rho_1(n)$.
Proof. Every vector is a pointwise square $\psi\circ\psi$, so $R_2=R(\Lambda)$, and $B_2\le R(\Lambda)$ trivially. For stabilizer states $s,s'$ the product $s\circ s'$ is zero or a multiple of a stabilizer state: the supports are affine subspaces $A,A'$ of $\mathbb F_2^n$, $A\cap A'$ is empty or affine, and the phases $i^{l(x)}(-1)^{q(x)}$, $i^{l'(x)}(-1)^{q'(x)}$ ($l,l'$ linear with values in $\{0,1\}$, $q,q'$ quadratic) multiply to $i^{(l\oplus l')(x)}(-1)^{q(x)+q'(x)+l(x)l'(x)}$, again of that form. So $C_2\le C(\Lambda)$. Conversely $s\circ(1,\dots,1)=s$ and $(1,\dots,1)$ is a multiple of $|+\rangle^{\otimes n}$, so $C_2\ge C(\Lambda)$. $\square$
The same holds for any bilinear $m(u,v)$ in place of $u\circ v$ that maps pairs of stabilizer states to multiples of stabilizer states (of some number of qubits) or to zero: then $C_2(\Lambda\circ m)\le C(\Lambda)$. Warning: for $m(u,v)=u\otimes v$ this gives only the useless direction. S42002 on $2n$ qubits compares the largest rank over all of $\mathbb C^N\otimes\mathbb C^N$ with the largest rank over all $2n$-qubit stabilizer states; neither is $R_2$ or $C_2$. Indeed $\max_\omega\mathrm{rank}\,\Phi(\omega)/C_2$ is unbounded ($\Phi(u\otimes v)=uv^{\mathsf T}$ has $C_2=1$ and rank $N$ on a maximally entangled $\omega$). Lemma 4.1 is about $B_2$, the largest rank on product vectors, and $\psi\otimes\psi$ is a product vector. This is the precise sense in which "products of stabilizer states are not a 2-design" does no harm.

**(c) Maps through $uv^{\mathsf T}$ followed by a rank-bounded linear map. PROVED, trivial.** Every bilinear map is $\Lambda(uv^{\mathsf T})$ for a linear $\Lambda$ on $N\times N$ matrices. If $\mathrm{rank}\,\Lambda(M)\le c\,\mathrm{rank}\,M$ for all $M$, then $B_2\le c$, so $R_2/C_2\le\min(c,\rho_1^2)$; for rank-preserving $\Lambda$ ($c=1$) the method sees nothing: $R_2\le1$. A flattening of $\psi\psi^{\mathsf T}$ can only be interesting when $\Lambda$ raises the rank of rank-one matrices, and then Lemma 4.1 is the bound.

**(d) Covariant maps. PROVED, no better constant.** If $\Phi((U\otimes U')\omega)=\pi(U,U')\,\Phi(\omega)\,\pi'(U,U')$ with invertible $\pi,\pi'$ for all Clifford $U,U'$, then $\mathrm{rank}\,\Phi(s\otimes s')$ is the same for all pairs of stabilizer states (the action on pairs is transitive), so every pair has rank at least $B_2/\rho_1^2$. Under diagonal covariance only ($U'=U$) the rank is constant on $\mathcal C_n$-orbits of pairs and the largest rank need not be on the diagonal orbit: $uv^{\mathsf T}+vu^{\mathsf T}$ has rank $1$ at $s'=s$ and $2$ elsewhere; $uv^{\mathsf T}-vu^{\mathsf T}$ has rank $0$ at $s'=s$. I found no improvement of the constant from covariance. The orbit-sum construction ($\bigoplus_{U,U'}\Phi\circ(U\otimes U')$) shows, as in reformulation (A) of the second referee report, that $\beta_2(n)=\sup_\Phi B_2/\mathbb E_{s,s'}\mathrm{rank}\,\Phi(s\otimes s')$: covariant maps are extremal, not better.

**(e) Diagonal maps: forms and pairs of stabilizer states.** Let $\Phi(u_1\otimes\dots\otimes u_k)=\mathrm{diag}(B_i(u_1,\dots,u_k))_{i\le m}$ with nonzero $k$-linear forms $B_i$. Then $B_k=m$, $R_k=\#\{i:B_i(\psi,\dots,\psi)\not\equiv0\}$, and $\mathrm{rank}\,\Phi(s_1\otimes\dots\otimes s_k)=\#\{i:B_i(s_1,\dots,s_k)\ne0\}$. Let
$$p_n=\min_{v\ne0}\Pr_s[\langle v|s\rangle\ne0]$$
be one minus the largest fraction of stabilizer states in a hyperplane (a minimum over finitely many possible zero sets). From `07-referee-S42002-second.md`: $\frac{N+3}{2(N+1)}\le p_n\le\frac{2N+1}{3N}$, $p_1=\frac56$, $p_2=\frac34$.

**Proposition 3.1. PROVED.** Every nonzero $k$-linear form $B$ has $\Pr_{s_1,\dots,s_k}[B(s_1,\dots,s_k)\ne0]\ge p_n^k$, and this is attained. Hence for diagonal maps $C_k\ge p_n^k\,m\ge p_n^kB_k$, and the supremum of $B_k/C_k$ and of $R_k/C_k$ over diagonal maps is exactly $p_n^{-k}$. For $k=2$: exactly $\frac{36}{25}$ at $n=1$, exactly $\frac{16}9$ at $n=2$, and at most $\frac{4(N+1)^2}{(N+3)^2}$ in general.
Proof. Induction on $k$; $k=1$ is the definition. The set of $u_k$ for which $B(\cdot,\dots,\cdot,u_k)$ is the zero form is a proper subspace, so it lies in a hyperplane and $s_k$ avoids it with probability at least $p_n$; for such $s_k$ the $(k-1)$-linear form $B(\cdot,\dots,\cdot,s_k)$ is nonzero and the induction hypothesis applies. $C_k$ is at least the average number of nonvanishing forms. Attainment: let $v$ attain $p_n$ and take the $m=|G|^k$ forms $\prod_j\langle g_jv|u_j\rangle$, $(g_1,\dots,g_k)\in G^k$, $G$ the Clifford group modulo phases. None vanishes identically on the diagonal, so $R_k=B_k=m$; at any $(s_1,\dots,s_k)$ the number of nonvanishing forms is $\prod_j\#\{g:\langle v|g^{-1}s_j\rangle\ne0\}=(p_n|G|)^k$, because $g^{-1}s_j$ is uniform over stabilizer states. $\square$

So for diagonal maps the bilinear question is exactly the square of the hyperplane question; nothing new happens for general bilinear forms. The symmetric case is different and is treated next.

**(e, symmetric) Quadrics and pairs of stabilizer states.** For the symmetrised count (Corollary 4.5) only symmetric $\Phi$ matter. A symmetric diagonal map is a list of nonzero quadrics $q_i(u)=u^{\mathsf T}M_iu$, $M_i=M_i^{\mathsf T}$, with polar forms $B_i(u,v)=u^{\mathsf T}M_iv$; $R_2=B_2=m$ and $C_2^\vee=m-\min_{(s,s')}z(s,s')$, where $z(s,s')=\#\{i:s^{\mathsf T}M_is'=0\}$ counts the quadrics for which $s,s'$ are conjugate. Proposition 3.1 gives $C_2^\vee\ge p_n^2m$ for all $n$. The orbit sum is now only over the diagonal Clifford action, so $p_n^{-2}$ need not be attained.

**Proposition 3.2 ($n=1$, symmetric diagonal maps, complete). PROVED.** At $n=1$ every list of $m$ nonzero symmetric bilinear forms has $C_2^\vee\ge\lceil\frac79m\rceil$, and $m=9$, $C_2^\vee=7$ is attained. So the supremum of $R_2/C_2^\vee$ over symmetric diagonal maps at $n=1$ is exactly $\frac97$ (between $\rho_1(1)=\frac65$ and $\rho_1(1)^2=\frac{36}{25}$).

Proof. Use the coordinate $z=u_1/u_0$ on $\mathbb P^1$; the six stabilizer points are $0,\infty,\pm1,\pm i$, with antipodal (orthogonal) pairs $\{0,\infty\},\{1,-1\},\{i,-i\}$. The 36 ordered pairs fall into three classes: diagonal (6), antipodal (6), adjacent (24). For a symmetric form $B$ let $(d,a,j)$ be its numbers of zeros in the three classes. The Clifford group acts by $M\mapsto U^{\mathsf T}MU$, permuting zeros within classes, and acts on the six points as the rotation group of the octahedron, transitively on points, on the 3 axes and on the 12 edges.
- $\mathrm{rank}\,M=1$: $B=\ell(u)\ell(v)$ and $\ell$ vanishes at one point $p$. If $p$ is not a stabilizer point, $(d,a,j)=(0,0,0)$. If it is, the zeros are the pairs with $s=p$ or $s'=p$: $(1,2,8)$.
- $\mathrm{rank}\,M=2$: for each $s$ there is exactly one point $\sigma(s)$ with $s^{\mathsf T}M\sigma(s)=0$, and $\sigma$ is the Möbius involution whose two fixed points $p\ne q$ are the zeros of the quadric. So $d\le2$ and $d+a+j\le6$. If $d=2$ and $\{p,q\}$ is antipodal, say $\{0,\infty\}$, then $\sigma(z)=-z$ exchanges $1,-1$ and $i,-i$: $(2,4,0)$. If $d=2$ and $\{p,q\}$ is adjacent, say $\{0,1\}$, then $\sigma(z)=z/(2z-1)$ sends $\infty,-1,i,-i$ to $\frac12,\frac13,\frac{2-i}5,\frac{2+i}5$, none a stabilizer point: $(2,0,0)$.
In every case $8d+j\le16$: rank one gives $16$ or $0$; rank two with $d=2$ gives $16$; rank two with $d\le1$ gives at most $8+5$. Put weight $\frac19$ on each diagonal pair and $\frac1{72}$ on each adjacent pair (total $1$). The weighted number of zeros of one form is $(8d+j)/72\le\frac29$. So for $m$ forms some pair has $z(s,s')\le\frac29m$, and $C_2^\vee\ge m-\lfloor\frac29m\rfloor$.
Attainment: the six forms $\ell_p(u)\ell_p(v)$, $p$ a stabilizer point, and the three polar forms of the quadrics with zero set an antipodal pair. Then $z=1+1$ on diagonal pairs, $2+2$ on antipodal pairs, $2+0$ on adjacent pairs. So $\min z=2$, $C_2^\vee=7$, $m=9$. $\square$

Two remarks on Proposition 3.2. First, the largest rank need not be at a diagonal pair: the 15 polar forms of the quadrics whose zero set is a pair of stabilizer points have rank 15 of 15 at every adjacent pair and 10 at every diagonal pair (PROVED by the case list above: an adjacent pair is conjugate for none of them). So the cross terms $s\vee s'$ are where a symmetric method loses. Second, at $n=1$ every state has $\chi\le2$, so nothing can be certified there anyway; the value $\frac97$ is recorded as the first exact symmetric constant.

**For $n\ge2$ (OPEN).** The symmetric diagonal question is: given $m$ quadrics on $\mathbb C^N$, how small can $\max_{s,s'}\#\{i:s,s'\text{ not conjugate for }q_i\}/m$ be? Proposition 3.1 gives at least $p_n^2$; the forms $\ell(u)\ell(v)$ give at most $p_n$. So the symmetric diagonal supremum of $R_2/C_2^\vee$ lies in $[p_n^{-1},p_n^{-2}]$, that is in $[\frac43,\frac{16}9]$ at $n=2$. For the symmetrised certificate to prove $\chi\ge3$ one needs a ratio above $3$; diagonal maps cannot reach it for $n\le3$ since $p_n^{-2}\le\frac{4(N+1)^2}{(N+3)^2}=\frac{324}{121}<3$ at $N=8$ (PROVED), and never if $p_n=\frac{2N+1}{3N}$ for all $n$, the open hyperplane question of the second referee report.

## 4. The two-step argument

(Written first, because it decides the question.)

Notation. For a nonzero linear $\Lambda:\mathbb C^N\to\mathbb C^{a\times b}$ put $R(\Lambda)=\max_\varphi\mathrm{rank}\,\Lambda(\varphi)$ and $C(\Lambda)=\max_{s\in\mathrm{Stab}_n}\mathrm{rank}\,\Lambda(s)$. S42002 says: for every nonzero linear $\Lambda$ there is $s\in\mathrm{Stab}_n$ with $\mathrm{rank}\,\Lambda(s)\ge\gamma_NR(\Lambda)$, where $\gamma_N=\frac{N+1}{2N}$. Define the degree-one constant
$$\rho_1(n)=\sup_{\Lambda\ne0}\frac{R(\Lambda)}{C(\Lambda)}\qquad(\text{all }a,b,\text{ all nonzero linear }\Lambda\text{ on }\mathbb C^{2^n}).$$
S42002 and its card give $\frac{3N}{2N+1}\le\rho_1(n)\le\frac{2N}{N+1}<2$. By definition, every nonzero linear $\Lambda$ has a stabilizer state $s$ with $\mathrm{rank}\,\Lambda(s)\ge R(\Lambda)/\rho_1(n)$ (the maximum $C(\Lambda)$ is over a finite set, so it is attained).

**Lemma 4.1 (two steps). PROVED.** Let $\Phi:\mathbb C^N\otimes\mathbb C^N\to\mathbb C^{a\times b}$ be linear and nonzero. Then
$$C_2(\Phi)\ \ge\ \frac{B_2(\Phi)}{\rho_1(n)^2}\ \ge\ \Big(\frac{N+1}{2N}\Big)^2B_2(\Phi),\qquad\text{hence}\qquad R_2(\Phi)\le B_2(\Phi)\le\rho_1(n)^2\,C_2(\Phi)<4\,C_2(\Phi).$$

Proof, with quantifiers.
1. $B_2\ge1$. Product vectors span $\mathbb C^N\otimes\mathbb C^N$, so a linear map that vanishes on all of them is zero. Fix a pair $(\psi_0,\psi_0')$ with $\mathrm{rank}\,\Phi(\psi_0\otimes\psi_0')=B_2$.
2. First slot. The vector $\psi_0'$ is now fixed (it is arbitrary, not a stabilizer state). Define $\Lambda_1:\mathbb C^N\to\mathbb C^{a\times b}$ by $\Lambda_1(\varphi)=\Phi(\varphi\otimes\psi_0')$. It is linear in $\varphi$ because $\varphi\mapsto\varphi\otimes\psi_0'$ is linear and $\Phi$ is linear. It is nonzero because $\Lambda_1(\psi_0)$ has rank $B_2\ge1$. Its largest rank is $R(\Lambda_1)=B_2$: it is at least $\mathrm{rank}\,\Lambda_1(\psi_0)=B_2$, and at most $B_2$ because every $\Lambda_1(\varphi)$ is a value of $\Phi$ on a product vector. S42002 applies to $\Lambda_1$ (its hypotheses are: linear, nonzero, defined on $\mathbb C^{2^n}$, values in matrices; nothing else). So there is $s\in\mathrm{Stab}_n$ with
$$\mathrm{rank}\,\Phi(s\otimes\psi_0')=\mathrm{rank}\,\Lambda_1(s)\ \ge\ R(\Lambda_1)/\rho_1=B_2/\rho_1 .$$
3. Second slot. The stabilizer state $s$ of step 2 is now fixed. Define $\Lambda_2(\varphi')=\Phi(s\otimes\varphi')$. It is linear, and nonzero because $\Lambda_2(\psi_0')$ has rank at least $B_2/\rho_1>0$. Its largest rank satisfies $R(\Lambda_2)\ge\mathrm{rank}\,\Lambda_2(\psi_0')\ge B_2/\rho_1$. S42002 applies to $\Lambda_2$: there is $s'\in\mathrm{Stab}_n$ with
$$\mathrm{rank}\,\Phi(s\otimes s')=\mathrm{rank}\,\Lambda_2(s')\ \ge\ R(\Lambda_2)/\rho_1\ \ge\ B_2/\rho_1^2 .$$
4. $C_2\ge\mathrm{rank}\,\Phi(s\otimes s')$ by definition, and $R_2\le B_2$ because $\psi\otimes\psi$ is a product vector. Finally $\rho_1\le2N/(N+1)$. $\square$

**Checks of the three points the brief asks about.**
- $R_2\le B_2$: yes, the diagonal pairs are among the pairs.
- S42002 for $\varphi\mapsto\Phi(\varphi\otimes\psi_0')$ with $\psi_0'$ arbitrary: yes. S42002 quantifies over all nonzero linear maps into matrices; this is one. That $\psi_0'$ is not a stabilizer state is irrelevant in this step: the conclusion is only about the first slot.
- S42002 for $\varphi'\mapsto\Phi(s\otimes\varphi')$: yes, same reason. The only thing to verify is that the largest rank of this second map is still large, and that is what step 2 delivered: the specific point $\varphi'=\psi_0'$ has rank at least $B_2/\rho_1$.
- The order of quantifiers is: $\Phi$ given; then $(\psi_0,\psi_0')$; then $s$ depending on $\psi_0'$; then $s'$ depending on $s$. No uniformity in $s$ is needed. The scalings $(L,K)$ hidden inside S42002 are different in the two steps (they depend on $\psi_0'$, then on $s$); this is why the argument succeeds where a single second-moment computation over independent pairs fails (Section 2).

**Verdict: the two-step argument is correct, and S42005 is answered: the supremum is finite and less than $4$.**

**Sanity checks. PROVED.**
- $\Phi(u\otimes v)=uv^{\mathsf T}$: $B_2=C_2=1$.
- $\Phi(u\otimes v)=uv^{\mathsf T}-vu^{\mathsf T}$: $R_2=0$, $B_2=C_2=2$.
- $C_2=1$ forces $B_2=1$ directly: a $2\times2$ minor of $\Phi(u\otimes v)$ is a polynomial of bidegree $(2,2)$; for a fixed stabilizer $s'$ it is a quadric in $u$ vanishing on all stabilizer states, hence zero ($s^{\otimes2}$ span $\mathrm{Sym}^2$); then for each fixed $u$ it is a quadric in $v$ vanishing on all stabilizer states, hence zero. The same iteration with the 3-design property gives $C_2\ge\min(B_2,3)$. This agrees with Lemma 4.1 ($C_2=1\Rightarrow B_2<4$) and is stronger for small ranks.
- The example of the question card, $\Phi_1\otimes\Phi_1$: ratio $(R_1/C_1)^2<4$, the equality case of the lemma's method.

### 4.2 Degree $k$, and the exact value of the supremum

For linear $\Phi:(\mathbb C^N)^{\otimes k}\to\mathbb C^{a\times b}$ put $B_k=\max\mathrm{rank}\,\Phi(\psi_1\otimes\dots\otimes\psi_k)$ over arbitrary vectors, $R_k=\max_\psi\mathrm{rank}\,\Phi(\psi^{\otimes k})$, $C_k=\max\mathrm{rank}\,\Phi(s_1\otimes\dots\otimes s_k)$ over stabilizer states, and $\rho_k(n)=\sup_{\Phi\ne0}R_k/C_k$, $\beta_k(n)=\sup_{\Phi\ne0}B_k/C_k$.

**Theorem 4.2. PROVED.** For all $n,k\ge1$: $\rho_k(n)=\beta_k(n)=\rho_1(n)^k$. In particular every nonzero $\Phi$ has
$$C_k(\Phi)\ \ge\ \Big(\frac{N+1}{2N}\Big)^kB_k(\Phi),\qquad R_k(\Phi)\le B_k(\Phi)<2^k\,C_k(\Phi).$$

Proof. Upper bound, by induction on the slot. Fix $(\psi_1,\dots,\psi_k)$ with rank $B_k\ge1$ (product vectors span). Suppose stabilizer states $s_1,\dots,s_{j-1}$ are chosen with $\mathrm{rank}\,\Phi(s_1\otimes\dots\otimes s_{j-1}\otimes\psi_j\otimes\dots\otimes\psi_k)\ge B_k/\rho_1^{j-1}$ (true for $j=1$). The map $\Lambda_j(\varphi)=\Phi(s_1\otimes\dots\otimes s_{j-1}\otimes\varphi\otimes\psi_{j+1}\otimes\dots\otimes\psi_k)$ is linear, nonzero, and $R(\Lambda_j)\ge\mathrm{rank}\,\Lambda_j(\psi_j)\ge B_k/\rho_1^{j-1}$. So some $s_j\in\mathrm{Stab}_n$ has $\mathrm{rank}\,\Lambda_j(s_j)\ge B_k/\rho_1^{j}$. After $k$ steps, $C_k\ge B_k/\rho_1^k$. So $\rho_k\le\beta_k\le\rho_1^k$.
Lower bound. Given $\epsilon>0$ take a linear $\Lambda$ with $R(\Lambda)/C(\Lambda)>\rho_1-\epsilon$ and let $\Phi(\psi_1\otimes\dots\otimes\psi_k)=\Lambda(\psi_1)\otimes\dots\otimes\Lambda(\psi_k)$ (Kronecker product; multilinear, so it defines a linear map on the tensor power). Rank is multiplicative under Kronecker products, so $C_k=C(\Lambda)^k$ and $R_k\ge R(\Lambda)^k$ (take $\psi$ with $\mathrm{rank}\,\Lambda(\psi)=R(\Lambda)$). So $\rho_k\ge(\rho_1-\epsilon)^k$. $\square$

**Corollary 4.3 (answer to S42005). PROVED.** $\sup_n\sup_{\Phi\ne0}R_2/C_2=\big(\sup_n\rho_1(n)\big)^2\in[\frac94,4]$, and for each $n$ the supremum is $\rho_1(n)^2\le\big(\frac{2N}{N+1}\big)^2<4$. At $n=1$ it is exactly $\frac{36}{25}$, by the value $\rho_1(1)=\frac65$ of `07-referee-S42002-second.md`, 1.4 (Weierstrass form of a regular pencil; I re-read that argument and agree with it). The lower end $\frac94$ is the limit of $\big(\frac{3N}{2N+1}\big)^2$.

**Remarks. PROVED** (same proof, slot by slot).
1. Slots may have different numbers of qubits $n_1,\dots,n_k$; the constant is $\prod_j\rho_1(n_j)$. Any free sets that are projective 2-designs in each slot will do, with $2^k$.
2. Conjugated slots are covered. If $\Phi$ is linear in some slots and antilinear in others (for example a complex-linear map applied to $\psi\psi^\dagger$, such as its Pauli expansion), apply S42002 to $w\mapsto\Phi(\dots\otimes\bar w\otimes\dots)$ in an antilinear slot; the complex conjugate of a stabilizer state is a stabilizer state. So $\max_\psi\mathrm{rank}\,\Phi(\psi^{\otimes k}\otimes\bar\psi^{\otimes l})<2^{k+l}\max\mathrm{rank}\,\Phi(s_1\otimes\dots\otimes s_k\otimes\bar s_{k+1}\otimes\dots\otimes\bar s_{k+l})$.
3. Average form. `07-referee-S42002-second.md`, 1.1, proves $\mathbb E_s\mathrm{rank}\,\Lambda(s)\ge\gamma_NR(\Lambda)$ for the uniform stabilizer state. Given that, for independent uniform $s_1,\dots,s_k$: $\mathbb E\,\mathrm{rank}\,\Phi(s_1\otimes\dots\otimes s_k)\ge\gamma_N^kB_k$. Proof for $k=2$: $\mathbb E_s\mathrm{rank}\,\Phi(s\otimes\psi_0')\ge\gamma_NB_2$; for each $s$, $\mathbb E_{s'}\mathrm{rank}\,\Phi(s\otimes s')\ge\gamma_NR(\Phi(s\otimes\cdot))\ge\gamma_N\mathrm{rank}\,\Phi(s\otimes\psi_0')$ (both sides are $0$ if $\Phi(s\otimes\cdot)=0$); average over $s$. Status: PROVED given the average form of 07, which is proved there and not separately refereed.

### 4.3 What this means for degree-$k$ rank methods

Unsymmetrised count. If $\psi=\sum_{j\le r}c_js_j$ then $\psi^{\otimes k}=\sum c_{j_1}\cdots c_{j_k}s_{j_1}\otimes\dots\otimes s_{j_k}$ has $r^k$ terms, so $r^k\ge\mathrm{rank}\,\Phi(\psi^{\otimes k})/C_k$.

**Corollary 4.4. PROVED.** For every $k$, every $n$ and every $\Phi$, the right side is less than $2^k$. So the certificate $\chi(\psi)^k\ge\mathrm{rank}\,\Phi(\psi^{\otimes k})/C_k(\Phi)$ never proves more than $\chi(\psi)\ge2$, exactly as in degree one. Letting $k$ grow with $n$ does not help: the bound is uniform in $k$.

Symmetrised count. $\psi^{\otimes k}$ lies in $\mathrm{Sym}^k(V)$, $V=\mathrm{span}(s_1,\dots,s_r)$, which is spanned by the $\binom{r+k-1}{k}$ symmetrised products $s_J=\Pi(s_{j_1}\otimes\dots\otimes s_{j_k})$, $\Pi$ the projection onto $\mathrm{Sym}^k(\mathbb C^N)$. So
$$\binom{r+k-1}{k}\ \ge\ \frac{\mathrm{rank}\,\Phi(\psi^{\otimes k})}{C_k^\vee(\Phi)},\qquad C_k^\vee(\Phi)=\max_{s_1,\dots,s_k}\mathrm{rank}\,\Phi(\Pi(s_1\otimes\dots\otimes s_k)).$$
The key observation: $C_k^\vee(\Phi)=C_k(\Phi\circ\Pi)$ and $R_k(\Phi\circ\Pi)=R_k(\Phi)$, and $\Phi\circ\Pi$ is a linear map on $(\mathbb C^N)^{\otimes k}$. So Theorem 4.2 applies to $\Phi\circ\Pi$ with no change:

**Corollary 4.5. PROVED.** $R_k(\Phi)<2^kC_k^\vee(\Phi)$ for every $\Phi$ (precisely $\le\rho_1(n)^kC_k^\vee$). Hence a symmetrised degree-$k$ rank method can certify $\chi(\psi)\ge r+1$ only if
$$\binom{r+k-1}{k}<\rho_1(n)^k\le\Big(\frac{2N}{N+1}\Big)^k<2^k .$$
Since $\binom{2k}{k}\ge2^k$, this forces $r\le k$: **a degree-$k$ rank method certifies at most $\chi(\psi)\ge k+1$**, whatever $n$ and $\Phi$ are.

The exact thresholds from $\binom{r+k-1}{k}<2^k$: the largest certifiable statement is $\chi\ge2$ for $k=1$; $\chi\ge3$ for $k=2,3$; $\chi\ge4$ for $k=4,5,6$; $\chi\ge5$ for $k=7$ (values: $\binom32=3<4$, $\binom43=4<8\le\binom53=10$, $\binom64=15<16$, $\binom75=21<32$, $\binom86=28<64<\binom96=84$, $\binom{10}7=120<128$). Asymptotically $\binom{k+m}{m}<2^k$ with $m=r-1=\alpha k$ needs $(1+\alpha)\log_2(1+\alpha)-\alpha\log_2\alpha<1$, that is $\alpha<0.2937\ldots$ (numerical solution, computed by hand; SKETCH for the last digit). So $r\lesssim0.294\,k$: **to certify $\chi\ge r$ the degree must be at least about $3.4\,r$.** If $\rho_1=\frac32$ (the value in the settled cases $n=1$ and diagonal $n=2$), the same computation with $\log_2\frac32$ in place of $1$ gives $\alpha<0.131$, degree at least about $7.6\,r$ (SKETCH, numerical).

### 4.4 The limit of the barrier: counts refined by coincidence pattern

Corollaries 4.4 and 4.5 concern methods that use one bound ($C_k$ or $C_k^\vee$) for all products of stabilizer states. Subadditivity allows more: $\mathrm{rank}\,\Phi(\psi^{\otimes k})\le\sum_J\mathrm{rank}\,\Phi(s_J)$ over the multisets $J$ of size $k$ from $[r]$, and a method may use a separate bound $C_\lambda$ for each coincidence pattern $\lambda$ of $J$ (all equal, all distinct, and so on). This matters:

**Observation 4.6. PROVED.** (i) A homogeneous polynomial $f$ of degree $k$ that vanishes on every span of $r$ stabilizer states and has $f(\psi)\ne0$ certifies $\chi(\psi)\ge r+1$. It is a pattern-refined rank method with $1\times1$ matrices: its polarisation vanishes on every $s_J$ with at most $r$ distinct factors, so all the $C_\lambda$ it uses are $0$. No barrier of the kind of Theorem 4.2 can exclude it, and for $k$ large such $f$ exist for every $\psi$ with $\chi(\psi)>r$ (a finite union of proper subspaces is cut out by products of linear forms). (ii) Such an $f\ne0$ needs $k\ge r+1$: if $k\le r$, every product $s_J$ of $k$ stabilizer states involves at most $r$ of them, so $\tilde f$ vanishes on all products of $k$ stabilizer states, and these span $\mathrm{Sym}^k(\mathbb C^N)$.

**Proposition 4.7 (barrier for pattern-refined counts, $r\ge k$). PROVED given the average form of 07.** Let $C_k^{\ne}(\Phi)=\max\mathrm{rank}\,\Phi(s_1\otimes\dots\otimes s_k)$ over $k$-tuples of pairwise distinct stabilizer states. Then
$$C_k^{\ne}(\Phi)\ \ge\ \Big(\gamma_N^k-\binom k2\frac1{|\mathrm{Stab}_n|}\Big)B_k(\Phi),\qquad\gamma_N=\frac{N+1}{2N}.$$
Proof. For independent uniform $s_1,\dots,s_k$, $\mathbb E\,\mathrm{rank}\ge\gamma_N^kB_k$ (Remark 3 after Corollary 4.3). The tuple has a coincidence with probability at most $\binom k2/|\mathrm{Stab}_n|$, and then the rank is at most $B_k$; otherwise it is at most $C_k^{\ne}$. $\square$
The same proof gives the bound for the conditional mean: $\mathbb E[\mathrm{rank}\,\Phi(s_1\otimes\dots\otimes s_k)\mid\text{all distinct}]\ge(\gamma_N^k-\binom k2/|\mathrm{Stab}_n|)B_k$.
Consequence. The sharpest certificate that subadditivity alone can give is $\mathrm{rank}\,\Phi(\psi^{\otimes k})>S_r(\Phi):=\max\sum_J\mathrm{rank}\,\Phi(s_J)$, the maximum over sets $\{s_1,\dots,s_r\}$ of $r$ distinct stabilizer states and the sum over multisets $J$ of size $k$ from the set. For $r\ge k$ the sum contains the $\binom rk$ sets of $k$ distinct states, and averaging over a uniformly random $r$-set shows $S_r\ge\binom rk\,\mathbb E[\mathrm{rank}\mid\text{all distinct}]$ (here $\Phi$ is symmetric, as in Corollary 4.5, and $R_k\le B_k$). So a degree-$k$ method based on subadditivity, however the terms are grouped, can certify $\chi\ge r+1$ for $r\ge k$ only if
$$\binom rk\Big(\gamma_N^k-\binom k2\frac1{|\mathrm{Stab}_n|}\Big)<1,$$
which for $|\mathrm{Stab}_n|\gg4^k$ means $\binom rk<2^k$ up to the factor $(1+1/N)^{-k}$: $r\lesssim1.294\,k$ (numerical, SKETCH for the constant), and certainly $r<2k$ once $\binom{2k}k\gamma_N^k\ge1+\binom{2k}k\binom k2/|\mathrm{Stab}_n|$.

**Summary of what a degree-$k$ rank method can certify.**

| how the terms of $\psi^{\otimes k}$ are counted | largest certifiable statement | status |
|---|---|---|
| $r^k$ terms, one bound $C_k$ | $\chi\ge2$, for every $k$ | PROVED (Cor. 4.4) |
| $\binom{r+k-1}{k}$ symmetrised terms, one bound $C_k^\vee$ | $\chi\ge k+1$; asymptotically $\chi\gtrsim0.294k$ | PROVED (Cor. 4.5); constant numerical |
| separate bounds by coincidence pattern | no barrier when $k>r$ (ideal membership); for $r\ge k$ about $\chi\lesssim1.3k$ | PROVED (Obs. 4.6, Prop. 4.7 given 07) |

In every version, certifying $\chi(\psi)\ge r$ needs degree $k\ge c\,r$ with an absolute $c>0$ ($c=1$ in the second row, $c\approx\frac12$ in the third). For a bound on $\chi(T^{\otimes n})$ that grows faster than $n$ the degree must grow faster than $n$. Whether such methods exist in usable form is the construction side and is not addressed here.

## 5. Strongest theorem, with proof

**Main Theorem (barrier for multilinear rank methods). PROVED; the only input is the Statement of S42002 (refereed).**
Let $n,k\ge1$, $N=2^n$, and let $\Phi:(\mathbb C^N)^{\otimes k}\to\mathbb C^{a\times b}$ be linear and nonzero. Put
$$B_k=\max_{\psi_1,\dots,\psi_k\in\mathbb C^N}\mathrm{rank}\,\Phi(\psi_1\otimes\dots\otimes\psi_k),\qquad C_k=\max_{s_1,\dots,s_k\in\mathrm{Stab}_n}\mathrm{rank}\,\Phi(s_1\otimes\dots\otimes s_k).$$
Then
$$C_k\ \ge\ \Big(\frac{N+1}{2N}\Big)^kB_k .\tag{1}$$
In particular $\max_\psi\mathrm{rank}\,\Phi(\psi^{\otimes k})\le B_k<2^kC_k$; for $k=2$: $R_2(\Phi)<4\,C_2(\Phi)$ for every $n$ and every $\Phi$, so the supremum in S42005 is finite, at most $4$.
Moreover, with $\rho_1(n)=\sup_\Lambda R(\Lambda)/C(\Lambda)$ the best constant of S42002 at $n$ qubits,
$$\sup_{\Phi\ne0}\frac{\max_\psi\mathrm{rank}\,\Phi(\psi^{\otimes k})}{C_k(\Phi)}=\sup_{\Phi\ne0}\frac{B_k(\Phi)}{C_k(\Phi)}=\rho_1(n)^k,\qquad\frac{3N}{2N+1}\le\rho_1(n)\le\frac{2N}{N+1}.\tag{2}$$

Proof of (1). Let $\gamma=\frac{N+1}{2N}$.
(a) $B_k\ge1$: the product vectors $\psi_1\otimes\dots\otimes\psi_k$ span $(\mathbb C^N)^{\otimes k}$ and $\Phi\ne0$. Fix $\psi_1,\dots,\psi_k$ with $\mathrm{rank}\,\Phi(\psi_1\otimes\dots\otimes\psi_k)=B_k$.
(b) Claim: for $j=0,1,\dots,k$ there are stabilizer states $s_1,\dots,s_j$ with
$$\mathrm{rank}\,\Phi(s_1\otimes\dots\otimes s_j\otimes\psi_{j+1}\otimes\dots\otimes\psi_k)\ \ge\ \gamma^jB_k .$$
For $j=0$ this is (a). Let $1\le j\le k$ and suppose $s_1,\dots,s_{j-1}$ are given with rank at least $\gamma^{j-1}B_k$. Define
$$\Lambda_j:\mathbb C^N\to\mathbb C^{a\times b},\qquad\Lambda_j(\varphi)=\Phi(s_1\otimes\dots\otimes s_{j-1}\otimes\varphi\otimes\psi_{j+1}\otimes\dots\otimes\psi_k).$$
$\Lambda_j$ is linear, being the composition of the linear map $\varphi\mapsto s_1\otimes\dots\otimes\varphi\otimes\dots\otimes\psi_k$ with $\Phi$. It is nonzero, since $\mathrm{rank}\,\Lambda_j(\psi_j)\ge\gamma^{j-1}B_k>0$. Its largest rank $R(\Lambda_j)=\max_\varphi\mathrm{rank}\,\Lambda_j(\varphi)$ is at least $\mathrm{rank}\,\Lambda_j(\psi_j)\ge\gamma^{j-1}B_k$. By S42002 applied to $\Lambda_j$ there is a stabilizer state $s_j$ with $\mathrm{rank}\,\Lambda_j(s_j)\ge\gamma R(\Lambda_j)\ge\gamma^jB_k$. This is the claim for $j$.
(c) For $j=k$ the claim gives stabilizer states with $\mathrm{rank}\,\Phi(s_1\otimes\dots\otimes s_k)\ge\gamma^kB_k$, and $C_k$ is at least this rank. Finally $\psi^{\otimes k}$ is a product vector, so $\max_\psi\mathrm{rank}\,\Phi(\psi^{\otimes k})\le B_k\le\gamma^{-k}C_k<2^kC_k$. $\square$

Proof of (2). Repeat (b) with $1/\rho_1(n)$ in place of $\gamma$: by the definition of $\rho_1(n)$ as a supremum, every nonzero linear $\Lambda$ has $C(\Lambda)\ge R(\Lambda)/\rho_1(n)$, and $C(\Lambda)$ is attained at some stabilizer state. This gives $B_k\le\rho_1(n)^kC_k$. For the reverse inequality take $\Lambda$ with $R(\Lambda)/C(\Lambda)>\rho_1(n)-\epsilon$ and $\Phi(\psi_1\otimes\dots\otimes\psi_k)=\Lambda(\psi_1)\otimes\dots\otimes\Lambda(\psi_k)$; the rank of a Kronecker product is the product of the ranks, so $C_k(\Phi)=C(\Lambda)^k$ and $\mathrm{rank}\,\Phi(\psi^{\otimes k})=R(\Lambda)^k$ for $\psi$ of largest rank. The bounds on $\rho_1(n)$ are S42002 and the example in its Description. $\square$

What a referee should check: (i) that S42002 is stated for all nonzero linear maps from $\mathbb C^{2^n}$ to matrices, with no condition relating the map to stabilizer states (it is); (ii) that in step (b) the vectors $\psi_{j+1},\dots,\psi_k$ are held fixed and are not required to be stabilizer states (they are not); (iii) that the state $s_j$ may depend on all earlier choices (it may: the claim is existential at each step); (iv) the trivial inequality $R_k\le B_k$.

**Corollaries, all PROVED above:** Corollary 4.3 (value for $k=2$, exact value $\frac{36}{25}$ at $n=1$); Corollary 4.4 (the certificate $\chi^k\ge R_k/C_k$ proves at most $\chi\ge2$); Corollary 4.5 (the symmetrised certificate proves at most $\chi\ge k+1$); the extension to conjugated slots (Remark 2); Proposition 3.1 (diagonal maps: exactly $p_n^{-k}$); Proposition 3.2 (symmetric diagonal maps at $n=1$: exactly $\frac97$).

## 6. What is not proved

Covered with no extra work (PROVED): fixed-error versions of the uniform-count certificates. If $\|\psi-\varphi\|\le\delta$ and $\chi(\varphi)\le r$, then $\Phi(\varphi^{\otimes k})$ has rank at most $r^kC_k$ and is close to $\Phi(\psi^{\otimes k})$, which has at most $R_k<2^kC_k$ nonzero singular values; so a singular-value certificate is empty for $r\ge2$, as in degree one.

OPEN, in order of importance.
1. **The symmetric constant.** Let $\rho_k^\vee(n)=\sup R_k(\Phi)/C_k^\vee(\Phi)$ over maps on $\mathrm{Sym}^k(\mathbb C^N)$. Proved: $p_n^{-1}\le\rho_k^\vee(n)\le\rho_1(n)^k$. The tensor power that attains $\rho_1^k$ is not symmetric, and its symmetrisation has larger ranks on cross terms, so the upper bound may be far from the truth. The symmetrised certificate proves $\chi\ge3$ if and only if some $\Phi$ and $\psi$ have $\mathrm{rank}\,\Phi(\psi^{\otimes k})>(k+1)C_k^\vee$. So the decisive question is: **is $\rho_k^\vee(n)\le k+1$ for all $k,n$?** If yes, symmetrised methods also stop at $\chi\ge2$. For $k=2$ a ratio above $3$ needs $\rho_1(n)>\sqrt3$; this is excluded for $n\le2$ (PROVED, since $(\frac{2N}{N+1})^2\le\frac{64}{25}$) and would be excluded for all $n$ if $\rho_1=\frac32$. For $k=4$ the threshold is $5<(\frac32)^4$, so even $\rho_1=\frac32$ would not exclude it by this route.
2. **The value of $\rho_1(n)$**, in $[\frac{3N}{2N+1},\frac{2N}{N+1}]$; the supremum in S42005 is its square, in $[\frac94,4]$. Not addressed here.
3. **Symmetric maps at $n=1$ beyond diagonal ones**: the supremum of $R_2/C_2^\vee$ is in $[\frac97,\frac{36}{25}]$. **Symmetric diagonal maps at $n\ge2$**: in $[p_n^{-1},p_n^{-2}]$ (Section 3).
4. **Pattern-refined methods with $k>r$** (Observation 4.6): nothing here bounds them, and nothing can in general. The smallest degree of a nonzero polynomial vanishing on all spans of $r$ stabilizer states is at least $r+1$ (PROVED); its true value, and whether such polynomials can be written as minors of structured matrices, is the construction side.
5. **Rank arguments that use more than subadditivity**, for example the exact largest rank of $\Phi$ on $\mathrm{Sym}^k(V)$ over spans $V$ of $r$ stabilizer states. Not covered.
6. **Real-linear maps** are not covered (as in S42002). Maps linear in some slots and antilinear in others are covered.
7. Not needed and not done: the full linear stabiliser of the set of products of stabilizer states; second moments for correlated pairs; a proof of the Kempf-Ness uniqueness used in Section 2 (only to say that output scaling cannot repair the example).
8. Dependence on unrefereed material: Remark 3 after Corollary 4.3 and Proposition 4.7 use the average form of S42002 from the second referee report; the exact values $\frac{36}{25}$, $\frac{16}9$, $\frac97$ use $\rho_1(1)=\frac65$, $p_1=\frac56$, $p_2=\frac34$ from the same report. The Main Theorem uses only the refereed Statement of S42002.
9. The numerical constants $0.294$, $0.13$ and $1.294$ were computed by hand from the entropy equation and are SKETCH.

**Attempts line for S42005** (for the coordinator; I do not edit the ledger):
- 2026-12-02 `attacks/auto-S42005-bilinear-rank-methods/01-barrier.md` **stalled**: one second-moment computation over independent pairs after output scaling; the mixed purities $\pi_{1a},\pi_{2a}$ can be of order $R^2$ for a balanced map (example $c\,uv^{\mathsf T}+\epsilon\,\mathrm{diag}(u\circ v)$), so the method gives only $C_2\gtrsim B_2/(2N)$. Superseded in the same file by iterating the Statement of S42002 slot by slot, which settles the question.

**Proposed cards** (ids to be assigned by the coordinator):
- Theorem: the Main Theorem of Section 5 with (2); `uses: [S0001, S42002]`; proof pointer this file, Sections 4.1, 4.2, 5. It answers S42005 (supremum finite, equal to $(\sup_n\rho_1(n))^2\in[\frac94,4]$).
- Theorem: Corollaries 4.4 and 4.5 (what degree-$k$ uniform-count rank methods certify: $\chi\ge2$ unsymmetrised, at most $\chi\ge k+1$ symmetrised).
- Proposition 3.1 (diagonal multilinear maps: exactly $p_n^{-k}$) and Proposition 3.2 ($n=1$ symmetric diagonal: $\frac97$).
- Question: is $\rho_k^\vee(n)\le k+1$ for all $k,n$? (item 1 above). This replaces S42005 as the open question about rank methods of higher degree.

## 7. Remarks on the background files

Nothing in the proofs I read is wrong. Four statements about the degree-$k$ situation need correcting in the light of the Main Theorem.

1. `S42005`, Description: "the proof of S42002 leaves two mixed marginals uncontrolled, so the question is open in both directions". The first half is right for a single second-moment computation (Section 2 confirms the loss with an example). The conclusion is not: the Statement of S42002, applied once per slot, answers the question. Also "a ratio of $n^{4+\epsilon}$ would settle S41800" describes something that cannot happen: the ratio is below $4$.
2. `08-degree-k-note.md`, "The first thing not closed": "there is no dimension cap: a ratio $R_k/C_k$ of order $N^{k-o(k)}$ would give an exponential bound". The ratio is below $2^k$ for every $\Phi$, with $C_k$ the largest rank on products of stabilizer states and equally with $C_k$ the largest rank on symmetrised products (Corollary 4.5). The note's own remark that $\Phi^{\otimes k}$ has ratio below $2^k$ is the extremal case, not a special one.
3. Same note: the estimate $r\gtrsim(k!\,\mathrm{rank}/C_k)^{1/k}$ uses $\binom{r+k-1}{k}\approx r^k/k!$, which holds for $r\gg k$. The barrier confines the method to $r\le k$, where this approximation is off by an exponential factor; with the exact binomial the limit is $r\lesssim0.294k$.
4. Same note, candidate 2: the Pauli expansion of $\psi\psi^\dagger$ is called real-linear in each factor and "outside S42002". As a function of the pair it is linear in the first factor and antilinear in the second, and that case is covered (Remark 2 after Corollary 4.3): any complex-linear map applied to $\psi\psi^\dagger$ has ratio below $4$ against its largest rank on $|s\rangle\langle s'|$.
5. `S42002`, Scope: "Not covered: methods that are not linear in $\psi$ (flattenings of $\psi^{\otimes k}$ for $k\ge2$ ...)". With one uniform bound on the free terms these are now covered (Corollaries 4.4, 4.5). What remains uncovered is listed in Section 6, items 1, 4, 5. The Statement of S42002 is unaffected.
6. `07-referee-S42002-second.md`: I re-checked the items I use (the moment formulas, the average form, the Weierstrass argument at $n=1$, the bound $\frac{N-1}{2(N+1)}$ at $N=2$) and found no error. I did not re-check the count of 15 of 60 at $n=2$ beyond reading it.
