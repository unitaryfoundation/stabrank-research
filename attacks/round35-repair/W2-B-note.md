# W2-B note: proofs not contained in a route file

Round 35, wave 2, agent W2-B. Ids S3800-S3819. Notation as in `ledger/cards/S0100-*.md`, `S2100-*.md`.

## N1. The direction clause of S3804 {#n1}

Let $P,Q\subseteq A$ be non-empty affine subflats with $\mathrm{dir}(P)+\mathrm{dir}(Q)=\mathrm{dir}(A)$. Pick $p\in P$, $q\in Q$. Then $p+q\in\mathrm{dir}(A)$, so $p+q=u+w$ with $u\in\mathrm{dir}(P)$, $w\in\mathrm{dir}(Q)$, and $p+u=q+w\in P\cap Q$. Thus two disjoint non-empty subflats of $A$ cannot have directions spanning $\mathrm{dir}(A)$, which is the clause. $\square$

## N2. Corrected master-flat form of a stabilizer code (S3814) {#n2}

Setting of S3813 and S3814. Let $K_X:=\{y\in\mathbb F_2^\ell:a(y)\in V_0\}$, of dimension $\ell-\ell_X$ because $y\mapsto a(y)+V_0$ is linear onto $(V_0+W_X)/V_0$. Choose $y^{(1)},\dots,y^{(\ell_X)}$ spanning a complement of $K_X$; the classes $a(y^{(m)})+V_0$ are a basis of $(V_0+W_X)/V_0$.

*The flat.* $\bigcup_y(A_0+a(y))=x_0+V_0+W_X=A_{\mathcal C}$, of dimension $\dim V_0+\ell_X$.

*The coset forms.* Choose linear forms $\mu_m$ on $\mathbb F_2^n$ with $\mu_m|_{V_0}=0$ and $\mu_m(a(y^{(m')}))=\delta_{mm'}$, and put $\lambda_m(x):=\mu_m(x\oplus x_0)$ for $1\le m\le\ell_X$. Then $\lambda_m|_{A_0}=0$, and on $A_0+a(\sum_mc_my^{(m)})$ one has $\lambda_m\equiv c_m$. So on $A_{\mathcal C}$ the tuple $(\lambda_1,\dots,\lambda_{\ell_X})$ names the coset of $A_0$.

*The twist.* Put $L_m:=\ell_{y^{(m)}}$ and
$$q_0':=q_0\oplus\bigoplus_{m=1}^{\ell_X}\lambda_mL_m.$$
Then $\deg_{\mathbb F_2}q_0'\le2$, and $q_0'=q_0$ on $A_0$ since each $\lambda_m$ vanishes there.

*The remaining forms.* $\{\ell_k:k\in K_X\}$ is a subspace of dimension at most $\ell-\ell_X$ because $y\mapsto\ell_y$ is linear (S3813). Let $\lambda_{\ell_X+1},\dots,\lambda_\ell$ span it (pad with zeros).

*One basis vector.* Write $y=k\oplus\bigoplus_mc_my^{(m)}$ with $k\in K_X$. Then $A_0+a(y)=A_0+a(\sum_mc_my^{(m)})$, and $\ell_y=\ell_k\oplus\bigoplus_mc_mL_m$. For $x$ in this coset $c_m=\lambda_m(x)$, hence
$$q_0(x)\oplus\ell_y(x)=q_0(x)\oplus\ell_k(x)\oplus\bigoplus_m\lambda_m(x)L_m(x)=q_0'(x)\oplus\ell_k(x).$$
With S3813 this gives, for all $x$,
$$|u_y\rangle(x)=\mathbf 1_{A_{\mathcal C}}(x)\,i^{\ell_0(x)}(-1)^{q_0'(x)}\Psi_y(\lambda_1(x),\dots,\lambda_\ell(x)),$$
where $\Psi_y$ is $2^{-\dim A_0/2}\zeta_y$ times the indicator of $(\lambda_1,\dots,\lambda_{\ell_X})=c$ times the sign $(-1)^{\ell_k}$, with $\ell_k$ read as a linear function of $\lambda_{\ell_X+1},\dots,\lambda_\ell$.

*Every vector.* $v=\sum_y\beta_y|u_y\rangle$ gives $\Psi_v=\sum_y\beta_y\Psi_y$. $\square$

*Fixed $\tau_0$.* Without the twist, $(-1)^{\ell_y}$ is a function of $\lambda_1,\dots,\lambda_\ell,L_1,\dots,L_{\ell_X}$, so $\ell+\ell_X$ forms suffice for the given $\tau_0$.

*Consequence for S2521.* The proof of route 12 Theorem 2.2 uses of the phase only $\deg\ell_0^{(j)}\le1$, $\deg q^{(j)}\le2$, and $|\tau_0^{(1)}|=1$ on all of $\mathbb F_2^n$, and uses $\ell_j$ forms per cluster. All of these hold with $q_0^{(j)}$ replaced by $(q_0^{(j)})'$, so the sealed degree bound of S2521 stands.

## N3. Regime II of the 3-cell classification (S3815) {#n3}

S2503 applies S2122(2) to $\tilde c\,\tau_j+c_k\tau_k=t$ on $\Omega_T$, with $\tilde c:=c_i\zeta_{ij}+c_j$, but S2122 assumes both coefficients non-zero, and the sealed Regime II does not.

*Counterexample to the sealed Regime II.* $n=2$, $s_1=(-1)^{x_1}$, $s_2=(-1)^{x_1\oplus x_1x_2}$, $s_3=\mathbf 1_{x_2=0}$, $(c_1,c_2,c_3)=(-\frac12,\frac12,1)$. The tuple is linearly independent. $t=(1,1,0,1)$ on $00,10,01,11$. $T=\{1,2,3\}$ is realised on $\Omega_T=\{00,10\}$, depths $(2,2,0)$, $\tau_1/\tau_2\equiv1$ on $\Omega_T$, $\tau_3/\tau_2=(-1)^{x_1}$ non-constant, so $\rho_T=2$ and this is Regime II. But $c_1+c_2=0$, so $-v_\varpi(c_1+c_2)=-\infty\ne0=e_3$.

*Corrected Regime II.* Let $|\Theta_{ij}(T)|=1$, $\tau_k/\tau_j$ non-constant.
- If $\tilde c\ne0\ne c_k$: S2122(2) applies to the two-term sum (its proof is local to $\Omega_T$), so $-v_\varpi(\tilde c)=e_k\in\{0,1,2\}$.
- If $\tilde c=0\ne c_k$: $c_k\tau_k=t$ on $\Omega_T$ with $c_k\tau_k$ nowhere zero, so $t\equiv1$ there, $c_k\in\mu_4$, $e_k=0$, $\tau_k$ constant.
- If $c_k=0$: then $e_k=-\infty$, and $\tilde c\tau_j=t$.

So: $c_k=0$ or $e_k\in\{0,1,2\}$, and $-v_\varpi(\tilde c)=e_k$ whenever $\tilde c\ne0\ne c_k$. $\square$

The sealed "in particular" sentence is untouched: $e_k\ge3$ gives $c_k\ne0$ and, by S2501(3), $\tilde c\ne0$ under single-atom, so S2122(2) excludes Regime II there.

## N4. Abstract failure of the last clause of S2801(3) {#n4}

The last clause of the sealed S2801(3): if the punctures are pairwise disjoint and $|F_*(T)\cap\mathrm{Ov}_4|/|F_*(T)|\le2^{-s}$ with $s\ge1$, then $F_*(T)$ contains an unpunctured affine subflat of codimension at most $1$. Neither the card's proof sketch nor route 26 Theorem 2.1 contains an argument for it, and the density hypothesis cannot give it: in $\mathbb F_2^d$ take $d+1$ affinely independent points as singleton punctures. Their density is $(d+1)2^{-d}$, as small as one likes, yet no hyperplane avoids them all, because its complement would be a hyperplane containing an affine basis. So any proof needs more of the deep-cell structure than the density. I have no realisation of this configuration by a decomposition of $\mathbf 1_{\Lambda_k}$, so this is a gap, not a refutation.

## N5. The sealed inequality in S2905(2) {#n5}

S2905(2) ends: for $k\in\{2,3\}$ and $r=d-k\ge4$, $K\le(2^k-1)2^{-(r-1)}\le7/8<1$. For $k=2$, $d=6$ and two independent hyperplanes $B_1,B_2$ of $A$, one has $K=1>\frac38$. So the sealed inequality is false for general punctures; no hypothesis on the $c_j$ is stated, and route 31 gives no other reading.

S2905(1) reads "by S2485(1), $a_{\max}(V_{T,C})\le c_1(M_0)+2(k-1)$". S2485(1) is the $\frac14$-Kraft theorem at $|T|=5$ and says nothing of the kind, and the route's "Theorem 3.3 (S2484)" does not exist in route 10 (Theorem 3.1 is S2483, Theorem 4.1 is S2484). No card in `ledger/cards/` states this ceiling.

What does go through: the first sentence of S2905(2) needs only $C\ne\emptyset$ and S3805 (one hyperplane through $x_*\in C$ per puncture); the full-rank restriction is S2481(1); S2905(3) is S2165 with S2220. None of this uses S2484.
