# Referee reports

Each section below is one referee's report, moved here unchanged by `scripts/consolidate_round.py` (only the heading levels were shifted).

# 02-referee-s46140

### 02 - Referee report on S46140 (geodesic rotation trees)

Referee: fresh-context agent, 2026-12-04. Proof checked: `attacks/auto-S43742-rotation-trees/README.md#01-trees`, against the Statement of `ledger/cards/S46140-...md` (items 1-4), with [[S0001]], [[S44620]] and the HF statement of [[S43742]].

#### Verdict

**Correct.** Every step of items 1-4 was re-derived independently and holds as written. The issues below are cosmetic or concern the Description and Remarks, not the Statement; none is required for the status change.

#### Item-by-item check

**Conventions.** $(Z(a)X(b))^\dagger=X(b)Z(a)=(-1)^{a\cdot b}Z(a)X(b)$, so $W(a,b)=i^{a\cdot b}Z(a)X(b)$ is Hermitian, and $W^2=(-1)^{a\cdot b}(-1)^{a\cdot b}I=I$. Then $e^{-i\theta P}=\cos\theta\,I-i\sin\theta\,P$ at $\theta=\pi/4$ gives $R_P=(I-iP)/\sqrt2$ and $R_P^\dagger=R_{-P}$. Checked.

**Lemma 1.** If $q\notin L=L^\perp$, some $\ell\in L$ has $\omega(q,\ell)=1$; its signed stabilizer $g$ is Hermitian, fixes $\psi$ and anticommutes with $Q$, so $\langle\psi,Q\psi\rangle=\langle\psi,gQg\psi\rangle=-\langle\psi,Q\psi\rangle$. Correct.

**Lemma 2 (paths), used for item 1.**
- $g_tQ\phi_0=(-1)^{\omega(q,\ell_t)}Q\phi_0$, so $Q\phi_0$ lies in the one-dimensional joint eigenspace with syndrome $\mathrm{syn}(q)$. $\mathrm{syn}$ has kernel $L^\perp=L$ of dimension $n$, so it is onto $\mathbb F_2^n$ and every $b_z$ is (up to phase) $Q\phi_0$ for some Pauli $Q$, a stabilizer state with Lagrangian $L$. The $b_z$ are orthonormal (distinct joint eigenspaces).
- $\phi_d=2^{-d/2}\prod_j(I-iQ_j)\phi_0=2^{-d/2}\sum_S(-i)^{|S|}Q_S\phi_0$; $Q_S$ is a phase times $W(\sum_Sq_j)$ and $Q_S\phi_0$ is a unit multiple of $b_{z(S)}$; the empty product gives $\theta_\emptyset=1$. Checked.
- Count: $\phi_d$ is a stabilizer state (Clifford image), $D(L_{\phi_d},L)=\delta$, and S44620(1) with Parseval gives exactly $2^\delta$ nonzero $\langle b_z,\phi_d\rangle=c_z$. Checked.
- $\sum_Sy_j=\mathrm{syn}(\sum_Sq_j)$, so "no nonempty $S$ with $\sum_Sq_j\in L$" is exactly linear independence of the $y_j$, i.e. injectivity of $S\mapsto z(S)$. Independent case: $2^d$ nonzero coefficients, so $\delta=d$, and $c_0$ has the single term $S=\emptyset$, so $\langle\phi_0,\phi_d\rangle=c_0=2^{-d/2}$ **exactly, as a positive real**, not only in modulus. Dependent case: support inside a subspace of dimension $r<d$, so $2^\delta\le2^r$. Both directions of the "iff" and $D\le d$ are proved.
- The phase claim does not depend on the inner-product convention: $c_0$ is real.

**Item 1.**
- Up-steps: $\psi_{x_j}=R_{P_{x_j}}\psi_{x_{j+1}}$ gives $\psi_{x_{j+1}}=R_{-P_{x_j}}\psi_{x_j}$; down-steps use $R_{P_{x_{j+1}}}$. Since $\pm P$ have the same vector, Lemma 2 applies from $\phi_0=\psi_u$ with vectors $p_e$. So $D(L_u,L_v)\le d_T(u,v)$, and at equality $\langle\psi_u,\psi_v\rangle=2^{-d_T/2}$. Checked.
- LCA criterion: $\psi_u=R_\alpha\psi_w$, $\psi_v=R_\beta\psi_w$ with $R_\alpha,R_\beta$ products over disjoint edge sets below $w$. $R_\alpha^\dagger R_\beta$ is a product of $d$ factors $(I\pm iP_e)/\sqrt2$, which expands to $2^{-d/2}\sum_S\theta_S\langle\psi_w,Q_S\psi_w\rangle$ with $\theta_\emptyset=1$; Lemma 1 kills every $S\ne\emptyset$. Correct. (By S44620(1) this conclusion forces $D(L_u,L_v)=d_T(u,v)$ as well; see Issue 4.)

**Lemma 3 / item 2.**
- $(NM)_{vx}=M_{vx}-\rho M_{p(v)x}$. For $x\notin\mathrm{sub}(v)$ the $v$-$x$ path leaves the subtree through $p(v)$, so the entry is $0$; for $x\in\mathrm{sub}(v)$ it is $(1-\rho^2)\rho^{d_T(v,x)}$; the root row is $\rho^{d_T(r,x)}$. Checked.
- $(NMN^{\mathsf T})_{vy}$: $y=v$ gives $e_v$ ($p(v)\notin\mathrm{sub}(v)$); $y\in\mathrm{sub}(v)\setminus\{v\}$ gives $e_v(\rho^d-\rho\rho^{d-1})=0$; $y\notin\mathrm{sub}(v)$, $y\ne r$, has $p(y)\notin\mathrm{sub}(v)$ (a child of a descendant is a descendant), giving $0$; $y=r\ne v$ gives $(NM)_{vr}=0$. So $NMN^{\mathsf T}=E$. Checked.
- $N$ is unit lower triangular in a parents-first order, $M=N^{-1}EN^{-\mathsf T}$ is positive definite, $M^{-1}=N^{\mathsf T}E^{-1}N$. $(\Pi^{\mathsf T}\Pi)_{xy}=\#\{v:p(v)=x=y\}$, diagonal with the child counts, so $\|\Pi\|^2=\Delta$ exactly. $\|N\|\le1+\rho\sqrt\Delta$, $\|E^{-1}\|=(1-\rho^2)^{-1}$ for $k\ge2$. Checked.
- At $\rho=2^{-1/2}$: $\lambda_{\min}\ge\frac12(1+\sqrt{\Delta/2})^{-2}$, and $(1+x)^2\le2(1+x^2)$ with $x^2=\Delta/2$ gives $\ge1/(2\Delta+4)$. Path value: $\frac12/(1+2^{-1/2})^2=1/(3+2\sqrt2)=3-2\sqrt2=(1-\rho)/(1+\rho)$, the KMS infimum. Checked.
- $G=M$ needs $G_{uv}$ real and equal to $2^{-d/2}$ for all ordered pairs, which the hypothesis gives (and $G_{uu}=1$). $\lambda_{\max}\le\|G\|_\infty$ (max row sum) for a symmetric matrix. Sublists: principal submatrices, Cauchy interlacing. Checked.

**Lemma 4 / item 3.**
- $K=L\cap L'$, $v'\in L'\setminus K$ is not in $L=L^\perp$, so $L\cap v'^\perp$ has dimension $n-1$ and contains $K$ (as $L'$ is isotropic); hence equality. $p=v'+\ell_0$ has $\omega(p,\ell)=\omega(v',\ell)$ on $L$. Checked.
- Conjugation: for anticommuting $g$, $(I-iP)g(I+iP)/2=(g-2iPg+PgP)/2=-iPg$ since $PgP=-g$. So $L_{R_P\psi}=K\cup(p+\ell_0+K)=K+\langle v'\rangle=L'$. Checked.
- $\langle\psi,R_P\psi\rangle=2^{-1/2}$; $iP\,R_P=(iP+I)/\sqrt2=R_{-P}$, so $R_{-P}\psi$ has Lagrangian $L'$; $\langle R_P\psi,R_{-P}\psi\rangle=\frac12(1+0+0-1)=0$. Exactly $2$ of the $2^n$ basis rays with Lagrangian $L'$ meet $\psi$ (S44620(1), Parseval, $D=1$), so $\phi=e^{i\alpha}R_{\pm P}\psi$. Correct; $-P$ is again a signed Pauli.
- Item 3: induction $\phi_v=e^{i\beta_v}\psi_v$ with $\beta_v=\alpha_v+\beta_{p(v)}$; phases commute with $R_{P_v}$. $L_{\psi_v}=L_{\phi_v}$, so the second hypothesis gives $D(L_u,L_v)=d_T$ and items 1-2 apply. Gram of $(\phi_v)$ is $\Theta^*G\Theta$, a diagonal unitary similarity, so spectrum and the sublist bound (principal submatrices are similar the same way) carry over. **Phases do not matter** for the floor. HF: $\Delta\le k-1$ gives $1/(2k+2)\ge1/(4k)$ for $k\ge1$, and $|U|=k\le4k$, span equal: HF's conclusion with $A=4$, $C=1$, $t=k$. Checked.

**Item 4.** $L_w$ is a function of $\psi_r$ and $P_x$ for $x\ne r$ on the root-$w$ path; the $u$-$v$ path edges are $\{x,p(x)\}$ with $x$ a strict descendant of $w$, a disjoint vertex set. Vectors of uniform signed Paulis are uniform on $\mathbb F_2^{2n}$, so for nonempty $S$, $\sum_Sp_e$ is uniform and independent of $L_w$, and $\Pr=2^n/4^n$. Union bound: $<2^d\le2^h$ sets, $k(k-1)/2<k^2/2$ pairs, failure $<k^22^{h-n-1}\le k^2\cdot k^{-2}2^{-4}/2=1/32$. Then item 1 gives $G_{uv}=2^{-d_T/2}$ for all pairs ($u=v$ trivially). Correct; $k=1$ is trivial.

#### Issues

None affects the Statement. All are optional.

1. *Statement item 3, first bullet (cosmetic).* $D(L_{\phi_v},L_{\phi_{p(v)}})=1$ is implied by the second bullet at $d_T=1$; only $\langle\phi_{p(v)},\phi_v\rangle\ne0$ is new. The Statement is immutable and the redundancy is harmless. Fix: say so in the proof of item 3 (one sentence).
2. *Proof of item 3, "has the same spectrum as in item 2" (wording).* The proof file's theorem says "the same spectrum", the card says "obeys the bounds". Both are right (diagonal unitary similarity), but add that sublists are handled the same way, since $\Theta$ restricted to a sublist is again a diagonal unitary.
3. *Lemma 3, "So $\|\Pi\|=\sqrt\Delta$" (wording).* Correct, but $k=1$ gives $\Pi=0$, $\Delta=0$; the lemma is stated for $k\ge2$ only for $\|E^{-1}\|$. Fine as is; optionally note $\|\Pi\|=\sqrt\Delta$ holds for all $k$.
4. *Item 1, LCA criterion (remark worth adding).* Since $|\langle\psi_u,\psi_v\rangle|^2\in\{0,2^{-D}\}$ (S44620(1)), the conclusion $\langle\psi_u,\psi_v\rangle=2^{-d_T/2}$ forces $D(L_u,L_v)=d_T(u,v)$. So under item 2's hypothesis all tree paths are geodesic, and the "for instance" in item 2 is in fact an equivalence for rotation trees. Fix: add one line; it justifies the word "geodesic" in the title.
5. *Card Description and proof Remarks, "Cohesion" ($\tau$-cohesive for every $\tau>1$, S45300).* Not part of the Statement; I did not check it against the definition in S45300. It should not be cited from this card's refereed status.
6. *Card Description, "A star of $r$ geodesic arms ... floor at least $1/(2r+4)$".* Right for $r\ge1$ ($\Delta=\max(r,1)$); arms of length above $1$ do not raise $\Delta$. No change needed.
7. *Title, "random rotation trees ... qualify".* The Statement adds "with probability at least $31/32$"; the title omits it. Titles are editable; optionally add "with probability $\ge31/32$".

#### Small examples checked

All by hand, $\rho=2^{-1/2}$, inner product antilinear in the first slot.

- **One step, $n=1$.** $\psi_r=|0\rangle$, $P=X$: $R_X|0\rangle=(|0\rangle-i|1\rangle)/\sqrt2$, overlap $2^{-1/2}$, real positive. Matches item 1 at $d=1$.
- **Dependent path, $n=1$, $d=2$.** $P_1=X$, $P_2=Z$: $\psi_2=R_Z R_X|0\rangle=\frac{1-i}2(|0\rangle+|1\rangle)=e^{-i\pi/4}|+\rangle$, so $\langle\psi_r,\psi_2\rangle=e^{-i\pi/4}2^{-1/2}$. Here $S=\{2\}$ has $z\in L_{\psi_r}$, $D=1<2$, and the overlap is neither $2^{-1}$ nor real. Consistent with Lemma 2's dependent case; it shows the phase claim genuinely needs the hypothesis.
- **Path of length 2, $n=2$.** $\psi_r=|00\rangle$, $P_1=X_1$, $P_2=X_2$: $\langle\psi_r,\psi_2\rangle=\frac12$. Gram is the $3\times3$ KMS matrix; eigenvalues $\frac12$ (vector $(1,0,-1)$) and $(5\pm\sqrt{17})/4$, so $\lambda_{\min}=0.2192\ge3-2\sqrt2=0.1716\ge\frac16$. Rooted at the middle ($\Delta=2$) the bound $\frac18$ also holds. $\lambda_{\max}=2.2808\le\max$ row sum $=1+2\rho=2.414$ (middle row; the end rows give only $2.207$, so the maximum over $u$ is needed). Checked.
- **Star with 2 children, $n=2$.** $P_a=X_1$, $P_b=X_2$ from $|00\rangle$: $\langle\psi_a,\psi_b\rangle=\frac12$, LCA criterion holds ($X_1,X_2,X_1X_2\notin\langle Z_1,Z_2\rangle$). Same Gram as the path above.
- **Star with 3 children, $n=3$.** $P=X_1,X_2,X_3$: Gram $\begin{pmatrix}1&\rho\mathbf 1^{\mathsf T}\\\rho\mathbf 1&\frac12I+\frac12J\end{pmatrix}$. Eigenvalues $\frac12$ (twice) and those of $\begin{pmatrix}1&\rho\sqrt3\\\rho\sqrt3&2\end{pmatrix}$: $(3\pm\sqrt7)/2$. So $\lambda_{\min}=0.1771\ge\frac12(1+\sqrt{3/2})^{-2}=0.1010\ge\frac1{10}$, and $\lambda_{\max}=2.823\le1+3\rho=3.121$. Checked.
- **Star with 3 children, $n=1$ (hypothesis fails).** Children $R_X|0\rangle=|{-i}\rangle$ and $R_Y|0\rangle=|+\rangle$ (since $Y|0\rangle=i|1\rangle$) have mutual overlap of modulus $2^{-1/2}\ne\frac12$; item 4 needs $n\ge h+2\log_2k+4$, which fails here. Consistent.
- **Lemma 4, $n=1$.** $\psi=|0\rangle$, $\phi=|+\rangle$: $v'=(0,1)$ ($X$), $\ell_0=(1,0)$ ($Z$), $p=(1,1)$, $P=W(1,1)=iZX=-Y$. $R_{P}|0\rangle=R_{-Y}|0\rangle=|-\rangle$ and $R_{-P}|0\rangle=R_Y|0\rangle=|+\rangle=\phi$. Both have Lagrangian $\langle X\rangle$, they are orthogonal, and $\phi=R_{-P}\psi$. Checked.
