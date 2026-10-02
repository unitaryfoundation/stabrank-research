# Route 10: non-linear flattenings, the $U^3$ Gram tensor of stabilizer states, and algebraic-complexity transfers

Status of this file: written incrementally; every claim carries a label **Proved** / **Sketch** / **Conjecture** / **False**.

## (i) Route and target statement

Find a map $\Lambda$ from states to matrices (or tensors, or polynomials) such that (a) $\operatorname{rank}\Lambda(s)\le\rho$ for every stabilizer state $s$, (b) rank is (sub)additive under linear combinations, (c) $\operatorname{rank}\Lambda(|T\rangle^{\otimes n})\ge n^{2+\varepsilon}\rho$. Linear $\Lambda$ = "flattening"; the brief asked for non-linear variants built from the Pauli/Gowers structure, in particular the $U^3$ norm identity
$$\|f\|_{U^3}^8=\sum_{j:\{0,1\}^3\to[r]}\ \prod_{\omega}\mathcal C^{\lvert\omega\rvert}c_{j(\omega)}\cdot\big\langle s_{j(\omega)}\big\rangle_{U^3},\qquad f=\sum_{j=1}^r c_js_j ,$$
and the "anti-triangle inequality" target
$$g(r):=\inf\{\|f\|_{U^3}^8:\ \|f\|_2=1,\ \chi(f)\le r\}\ \ge\ \exp\!\big(-O(r^{1/2-\varepsilon})\big),\tag{T}$$
which, because $\|T^{\otimes n}\|_{U^3}^8=(3/4)^n$, would give $\chi(|T\rangle^{\otimes n})\ge n^{2+\varepsilon'}$.

## (ii) Main results (summary)

| # | Statement | Status |
|---|---|---|
| 1 | Polarised Pauli form of the $U^3$ Gowers inner product of eight arbitrary states; $\|\psi\|_{U^3}^8=2^{-n}\sum_P\lvert\langle\psi\lvert P\rvert\psi\rangle\rvert^4=2^{-M_2(\psi)}$ ($M_2$ = stabilizer 2-Rényi entropy) | **Proved** |
| 2 | Cross-spectrum lemma: for stabilizer $s,t$ with $k=\dim(L_s\cap L_t)$, $v\mapsto\langle t\lvert W(v)\rvert s\rangle$ is $2^{-(n-k)/2}$ times a nonclassical quadratic phase on one coset of $L_s+L_t$ (dimension $2n-k$) | **Proved** |
| 3 | Exact formula for the $U^3$ Gowers inner product of eight stabilizer states: value in $\{0\}\cup\{2^{-m/2}\zeta:\zeta^8=1\}$, $m=2n+\sum_{i=1}^4(n-k_i)-2e+\rho$ explicit | **Proved** |
| 4 | Norm identity in $2n$-qubit form: $\|f\|_{U^3}^8=2^{n}\,\|\mathcal C(f\otimes\bar f)\|_{\ell_4}^4$ with $\mathcal C$ a fixed $2n$-qubit Clifford; $\chi(\mathcal C(f\otimes\bar f))\le\chi(f)^2$ | **Proved** |
| 5 | $\lvert\langle s\lvert f\rangle\rvert\le\|f\|_{U^3}$ for every stabilizer $s$; hence $g(r)\ge\delta_r^4\ge 4^{-4r}$ ($\delta_r$ = fidelity–rank function of R4-A). Conversely $\delta_r\ge\mathrm{poly}(g(r))$ by the quantum inverse $U^3$ theorem (MT 2410.24202 Thm 1.1 / Arunachalam–Dutt). So **(T) is polynomially equivalent to the fidelity–rank statement R4-A**: route 10's analytic target *is* route 4's target | **Proved** (modulo the cited inverse theorem) |
| 6 | $g(r)\le r^{-1.047}$ (from $T^{\otimes m}$ decompositions); the best provable lower bound is $g(r)\ge 2^{-8r}$ | **Proved** |
| 7 | Derivative/$U^2$ "clustering" inequality (★) is exact but, even with bounded coefficients, yields only $r\ge\Omega(n/\log n)$; the multiplicative derivatives of $T^{\otimes n}$ are themselves stabilizer states; the $U^3$ integrand maps a rank-$r$ decomposition of $T^{\otimes n}$ to a rank-$\le r^8$ decomposition of $\lvert CCZ\rangle^{\otimes n}$ | **Proved** |
| 8 | Linear-flattening cap: for every linear $\Lambda$ and every product state $\phi$ (in particular $T^{\otimes n}$), $\operatorname{rank}\Lambda(\phi)\le(6/5)^n\max_{\sigma\ \text{product stabilizer}}\operatorname{rank}\Lambda(\sigma)$. Linear flattenings can never certify $\chi(T^{\otimes n})>(6/5)^n$; the same cap holds for all polynomial flattenings $\psi\mapsto\Lambda(\psi^{\otimes a}\otimes\bar\psi^{\otimes b})$ | **Proved** |
| 9 | The cap is attained for $n=1$ (a $\rho=5$ flattening certifies $\chi(\lvert T\rangle)\ge 6/5$, i.e. $=2$); tensor powers of it and the "all-stabilizer-overlaps" flattening certify only $O(1)$ for every $n$ | **Proved** |
| 10 | Whether any linear flattening certifies $\omega(1)$ (let alone $n^{2+\varepsilon}$) is open; EGOW's barrier does not apply (the stabilizer set is finite, and EGOW's bound $2^d n^{\lfloor d/2\rfloor}$ is far above our target) | open |

Verdict (details in (vi)): the analytic half of this route collapses onto the fidelity–rank question (R4-A); the algebraic half (linear/polynomial flattenings) is *not* barred by EGOW, has an exponential ceiling $(6/5)^n$, but no construction beating $O(1)$ is known and every natural one fails because $T^{\otimes n}$ is a product state.

## (iii) Full proofs

### 0. Notation and normalisations

$V=\mathbb F_2^n$; states are $\psi\in\mathbb C^V$ with $\|\psi\|_2^2=\sum_x\lvert\psi(x)\rvert^2=1$. Weyl operators $W(v)=X^hZ^\xi$ for $v=(h,\xi)\in V\times V$, so $W(v)W(v')=(-1)^{\xi\cdot h'}W(v+v')$ and $W(v)^2=(-1)^{h\cdot\xi}I$. Fourier transform $\hat g(\xi)=\sum_xg(x)(-1)^{\xi\cdot x}$. Multiplicative derivative $\Delta_h\psi(x)=\psi(x+h)\overline{\psi(x)}$.

Gowers inner product (sum-normalised, so that stabilizer states have norm $1$):
$$\langle\psi_\omega\rangle_{U^3}:=\sum_{x,h_1,h_2,h_3\in V}\ \prod_{\omega\in\{0,1\}^3}\mathcal C^{\lvert\omega\rvert}\psi_\omega(x+\omega\cdot h),\qquad \|\psi\|_{U^3}^8:=\langle\psi,\dots,\psi\rangle_{U^3}.$$
Similarly $\|g\|_{U^2}^4:=\sum_{x,h_1,h_2}g(x)\overline{g(x+h_1)}\,\overline{g(x+h_2)}g(x+h_1+h_2)$.

Stabilizer state $s$: Lagrangian $L_s\subset V^2$ ($\dim L_s=n$, $\omega(v,v')=h\cdot\xi'+\xi\cdot h'$ vanishes on $L_s$) with $W(v)\lvert s\rangle=\epsilon_s(v)\lvert s\rangle$ for $v\in L_s$, $\epsilon_s(v)\in\{\pm1,\pm i\}$, $\epsilon_s(v)^2=(-1)^{h\cdot\xi}$, $\epsilon_s(v+v')=(-1)^{\xi\cdot h'}\epsilon_s(v)\epsilon_s(v')$. Hence $\epsilon_s$ is a nonclassical quadratic phase on $L_s\cong\mathbb F_2^n$ (of the form $i^{\text{linear}}(-1)^{\text{quadratic}}$ in any basis). Also $\rho_s=\lvert s\rangle\langle s\rvert=2^{-n}\sum_{v\in L_s}\overline{\epsilon_s(v)}W(v)$.

Standard fact (used below, with proof for completeness). For stabilizer $s,t$ and $K=L_s\cap L_t$, $k=\dim K$:
$$\lvert\langle t\lvert s\rangle\rvert^2=\operatorname{tr}(\rho_s\rho_t)=2^{-2n}\!\!\sum_{v\in L_s,v'\in L_t}\!\!\overline{\epsilon_s(v)\epsilon_t(v')}\operatorname{tr}(W(v)W(v'))=2^{-n}\sum_{v\in K}\overline{\epsilon_s(v)}\epsilon_t(v)\in\{0,2^{k-n}\},$$
because $\operatorname{tr}(W(v)W(v'))=(-1)^{\xi\cdot h'}2^n\mathbf 1[v=v']$, $\overline{\epsilon_t(v)}(-1)^{h\cdot\xi}=\epsilon_t(v)$, and $v\mapsto\overline{\epsilon_s(v)}\epsilon_t(v)$ is a genuine $\pm1$-valued character of $K$ (the cocycles cancel).

### 1. Theorem 1 (Pauli form of the $U^3$ inner product). **Proved.**

For arbitrary $\psi_\omega\in\mathbb C^V$,
$$\langle\psi_\omega\rangle_{U^3}=2^{-n}\sum_{v\in V^2}\ \langle\psi_{001}\lvert W(v)\rvert\psi_{000}\rangle\ \overline{\langle\psi_{011}\lvert W(v)\rvert\psi_{010}\rangle}\ \overline{\langle\psi_{101}\lvert W(v)\rvert\psi_{100}\rangle}\ \langle\psi_{111}\lvert W(v)\rvert\psi_{110}\rangle .$$
In particular
$$\|\psi\|_{U^3}^8=2^{-n}\sum_{v}\lvert\langle\psi\lvert W(v)\rvert\psi\rangle\rvert^4=\sum_h\|\Delta_h\psi\|_{U^2}^4 ,$$
which equals $1$ for every stabilizer state and $(3/4)^n$ for $\lvert T\rangle^{\otimes n}$, and equals $2^{-M_2(\psi)}$ where $M_2$ is the stabilizer 2-Rényi entropy of Leone–Oliviero–Hamma.

*Proof.* Group the eight points by the last coordinate of $\omega$: for $\omega=(\omega',b)$, $b\in\{0,1\}$, and $y=x+\omega'\cdot(h_1,h_2)$,
$\mathcal C^{\lvert\omega'\rvert}\psi_{\omega'0}(y)\cdot\mathcal C^{\lvert\omega'\rvert+1}\psi_{\omega'1}(y+h_3)=\mathcal C^{\lvert\omega'\rvert}g_{\omega'}(y)$ with $g_{\omega'}(y):=\psi_{\omega'0}(y)\overline{\psi_{\omega'1}(y+h_3)}$. Hence
$\langle\psi_\omega\rangle_{U^3}=\sum_{h_3}\sum_{x,h_1,h_2}g_{00}(x)\overline{g_{01}(x+h_1)}\,\overline{g_{10}(x+h_2)}g_{11}(x+h_1+h_2)$. The inner sum is $\sum_{x+y+z+w=0}g_{00}(x)\overline{g_{01}(y)}\,\overline{g_{10}(z)}g_{11}(w)$ (substituting $y=x+h_1,z=x+h_2,w=x+h_1+h_2$; over $\mathbb F_2$ these are exactly the quadruples with $x+y+z+w=0$), and inserting $\mathbf 1[x+y+z+w=0]=2^{-n}\sum_\xi(-1)^{\xi\cdot(x+y+z+w)}$ gives $2^{-n}\sum_\xi\hat g_{00}(\xi)\overline{\hat g_{01}(\xi)}\,\overline{\hat g_{10}(\xi)}\hat g_{11}(\xi)$. Finally
$\hat g_{\omega'}(\xi)=\sum_y\psi_{\omega'0}(y)\overline{\psi_{\omega'1}(y+h_3)}(-1)^{\xi\cdot y}=\langle\psi_{\omega'1}\lvert X^{h_3}Z^{\xi}\rvert\psi_{\omega'0}\rangle$, since $X^hZ^\xi\lvert y\rangle=(-1)^{\xi\cdot y}\lvert y+h\rangle$. Summing over $v=(h_3,\xi)$ gives the formula. For the special cases: a stabilizer state has $\lvert\langle s\lvert W(v)\rvert s\rangle\rvert=\mathbf 1_{L_s}(v)$ and $\lvert L_s\rvert=2^n$; for $\lvert T\rangle$, $\lvert\langle T\lvert P\rvert T\rangle\rvert^4$ over $P\in\{I,X,Y,Z\}$ is $1,\tfrac14,\tfrac14,0$, so the $n$-fold product gives $2^{-n}(3/2)^n$. $\square$

*Remark.* The formula singles out the direction $h_3$; by the symmetry of the Gowers inner product any of the three directions may be used, which gives three different "Pauli factorisations" of the same number.

### 2. Lemma 2 (cross-spectrum of two stabilizer states). **Proved.**

Let $s,t$ be stabilizer states, $K=L_s\cap L_t$, $k=\dim K$, and $\Gamma_{ts}(v):=\langle t\lvert W(v)\rvert s\rangle$ for $v\in V^2$. Then:

1. $K^\perp=L_s+L_t$ (perp w.r.t. $\omega$), of dimension $2n-k$.
2. $\Gamma_{ts}(v+u)=(-1)^{\xi_v\cdot h_u}\epsilon_s(u)\Gamma_{ts}(v)$ for $u\in L_s$, and $\Gamma_{ts}(u+v)=(-1)^{\xi_u\cdot h_v}\epsilon_t(u)\Gamma_{ts}(v)$ for $u\in L_t$.
3. $E_{ts}:=\operatorname{supp}\Gamma_{ts}$ is exactly **one** coset of $L_s+L_t$, and $\lvert\Gamma_{ts}\rvert=2^{-(n-k)/2}$ on it.
4. On $E_{ts}$, $\Gamma_{ts}=2^{-(n-k)/2}\gamma_{ts}$ with $\gamma_{ts}$ a $\{\pm1,\pm i\}$-valued nonclassical quadratic phase (i.e. of the form $i^{\ell}(-1)^{q}$ in affine coordinates on $E_{ts}$).
5. $\Gamma_{ss}=\epsilon_s\mathbf 1_{L_s}$; and for $v\in L_s$: $\Gamma_{ts}(v)=\epsilon_s(v)\langle t\lvert s\rangle$ (so $\Gamma_{ts}\rvert_{L_s}\equiv0$ iff $\langle t\lvert s\rangle=0$).

*Proof.* (1) $L_s,L_t$ are Lagrangian, so $L_s^\perp=L_s$, $L_t^\perp=L_t$ and $(L_s+L_t)^\perp=L_s\cap L_t$; take perps. (2) $W(v+u)=(-1)^{\xi_v\cdot h_u}W(v)W(u)$ and $W(u)\lvert s\rangle=\epsilon_s(u)\lvert s\rangle$ give the first; for the second, $W(u+v)=(-1)^{\xi_u\cdot h_v}W(u)W(v)$ and $\langle t\rvert W(u)=(W(u)^\dagger\lvert t\rangle)^\dagger=(\epsilon_t(u)^{-1}\lvert t\rangle)^\dagger=\epsilon_t(u)\langle t\rvert$ (as $\lvert\epsilon_t\rvert=1$). (3) By (2) the support is invariant under translation by $L_s+L_t$ and $\lvert\Gamma_{ts}\rvert$ is constant on each coset. On a coset through $v_0$ the constant is $\lvert\langle t\lvert s'\rangle\rvert$ with $s'=W(v_0)s$ a stabilizer state with $L_{s'}=L_s$, hence $\in\{0,2^{(k-n)/2}\}$ by the standard fact. Pauli completeness $\sum_vW(v)AW(v)^\dagger=2^n\operatorname{tr}(A)I$ gives $\sum_v\lvert\Gamma_{ts}(v)\rvert^2=\sum_v\operatorname{tr}(W(v)\lvert s\rangle\langle s\rvert W(v)^\dagger\lvert t\rangle\langle t\rvert)=2^n$. If $N$ cosets carry the support, $N\cdot2^{2n-k}\cdot2^{k-n}=2^n$, so $N=1$. (4) Write $v=v_0+u_s+u_t$, $u_s\in L_s$, $u_t\in L_t$. Applying (2) twice,
$$\frac{\Gamma_{ts}(v_0+u_s+u_t)}{\Gamma_{ts}(v_0)}=\epsilon_t(u_t)\,\epsilon_s(u_s)\,(-1)^{\xi_{u_t}\cdot h_{u_s}+\xi_{u_t}\cdot h_{v_0}+\xi_{v_0}\cdot h_{u_s}} .$$
Each factor is a nonclassical quadratic phase in $(u_s,u_t)\in L_s\times L_t$ (the $\epsilon$'s by the cocycle identity, the rest bilinear or linear), so the product is one; it is constant on the fibres of $L_s\times L_t\to L_s+L_t$ (these fibres are translates of $\{(w,w):w\in K\}$ and the left side depends only on $v$), so it descends to a nonclassical quadratic phase on $E_{ts}$. (5) is (2) with $v=0$. $\square$

*Consequence for the Gram matrix.* $G_{ts}=\langle t\lvert s\rangle=\Gamma_{ts}(0)$, so $\lvert G_{ts}\rvert\in\{0,2^{-(n-k)/2}\}$ and $G_{ts}\ne0$ iff $0\in E_{ts}$ iff $E_{ts}=L_s+L_t$.

### 3. Theorem 3 (the $U^3$ Gowers inner product of eight stabilizer states). **Proved.**

Let $s_\omega$, $\omega\in\{0,1\}^3$, be stabilizer states. Pair them as $\pi_1=(000,001)$, $\pi_2=(010,011)$, $\pi_3=(100,101)$, $\pi_4=(110,111)$; for pair $\pi_i=(\alpha_i,\beta_i)$ let $K_i=L_{s_{\alpha_i}}\cap L_{s_{\beta_i}}$, $k_i=\dim K_i$, $E_i=E_{s_{\beta_i}s_{\alpha_i}}$ (a coset of $K_i^\perp$), $\gamma_i=\gamma_{s_{\beta_i}s_{\alpha_i}}$. Let $E=E_1\cap E_2\cap E_3\cap E_4$ (an affine subspace of $V^2$, possibly empty), $e=\dim E$, and $\gamma=\gamma_1\bar\gamma_2\bar\gamma_3\gamma_4\rvert_E$, a nonclassical quadratic phase on $E$; let $\rho$ be the rank of the symmetric $\mathbb F_2$-bilinear form associated with $\gamma$ (its polarisation $B(u,u')$ with $\gamma(v+u+u')\gamma(v)=\gamma(v+u)\gamma(v+u')(-1)^{B(u,u')}$). Then
$$\langle s_\omega\rangle_{U^3}=2^{-n-\frac12\sum_{i=1}^4(n-k_i)}\sum_{v\in E}\gamma(v),\qquad \Big\lvert\sum_{v\in E}\gamma(v)\Big\rvert\in\{0,2^{e-\rho/2}\},$$
so that
$$\langle s_\omega\rangle_{U^3}\in\{0\}\cup\{2^{-m/2}\zeta:\ \zeta^8=1\},\qquad m=2n+\sum_{i=1}^4(n-k_i)-2e+\rho\ \ge 0 .$$
The diagonal case $s_\omega\equiv s$ has $k_i=n$, $E=L_s$, $\gamma=\lvert\epsilon_s\rvert^4=1$, $e=n$, $\rho=0$, $m=0$: value $1$.

*Proof.* Insert Lemma 2 into Theorem 1: the summand is supported on $E$ and equals $2^{-\frac12\sum_i(n-k_i)}\gamma(v)$ there. For the Gauss sum: with $\phi$ defined by $\gamma=e(\phi)$ on $E$ (identify $E\cong\mathbb F_2^e$),
$\lvert\sum_E\gamma\rvert^2=\sum_{u}\sum_{v}\gamma(v+u)\overline{\gamma(v)}=\sum_u e(\phi(u)-\phi(0))\sum_ve(B(v,u))=2^e\sum_{u\in\operatorname{rad}B}e(\phi(u)-\phi(0))$. On $\operatorname{rad}B$, $u\mapsto\phi(u)-\phi(0)$ is additive with values in $\frac14\mathbb Z/\mathbb Z$, and any additive map from an $\mathbb F_2$-space to $\mathbb R/\mathbb Z$ has values in $\frac12\mathbb Z/\mathbb Z$; so the inner sum is a $\pm1$ character sum, $=2^{e-\rho}$ or $0$. The phase: a Gauss sum of $i^{\ell}(-1)^q$ over $\mathbb F_2^e$ is a $\mathbb Z[i]$-combination of $\pm1,\pm i$ with modulus $2^{e-\rho/2}$; dividing by the modulus gives an element of $\mathbb Q(i,\sqrt2)$ of modulus $1$ that is an algebraic integer times $2^{-\rho/2}$, and the standard evaluation (diagonalise $q$ over $\mathbb F_2$ into $\rho'$ hyperbolic planes and possibly one "$x_1x_2+x_1+x_2$"-type or nonclassical $i^{x}$ blocks; each block contributes $\pm1,\pm i,\pm\sqrt2 e^{\pm i\pi/4}$-type factors) shows it is an $8$th root of unity. $m\ge0$ follows from Gowers–Cauchy–Schwarz: $\lvert\langle s_\omega\rangle_{U^3}\rvert\le\prod_\omega\|s_\omega\|_{U^3}=1$. $\square$

*Structural remarks.* (a) $E\ne\emptyset$ is a strong condition: four cosets of the four subspaces $K_i^\perp$ must meet; when the eight states are in "general position" (pairwise $k_i=0$) each $E_i=V^2$, $e=2n$, and the value is $2^{-n-2n+2n-\rho/2}\cdot\zeta=2^{-(2n+\rho)/2}\zeta$, i.e. the inner product is at most $2^{-n}$ in absolute value. (b) The inner product is $\otimes$-multiplicative: for $s_\omega=s_\omega'\otimes s_\omega''$, $\langle s_\omega\rangle_{U^3}=\langle s'_\omega\rangle_{U^3}\langle s''_\omega\rangle_{U^3}$ (immediate from the definition). (c) All the data ($k_i$, $E$, $\rho$, $\zeta$) are computable from the eight Lagrangians and sign characters in $\operatorname{poly}(n)$ time, i.e. the "$U^3$ Gram tensor" $\mathcal T_{j_1\dots j_8}=\langle s_{j_1},\dots,s_{j_8}\rangle_{U^3}$ of a list of $r$ stabilizer states is an explicit $r^8$-entry tensor with entries in $\{0\}\cup 2^{-\mathbb N/2}\mu_8$.

### 4. Theorem 4 (norm identity and its $2n$-qubit form). **Proved.**

For $f=\sum_{j=1}^rc_js_j$ (any $c\in\mathbb C^r$, stabilizer $s_j$, not necessarily unit or independent),
$$\|f\|_{U^3}^8=\sum_{j:\{0,1\}^3\to[r]}\Big(\prod_{\omega}\mathcal C^{\lvert\omega\rvert}c_{j(\omega)}\Big)\,\mathcal T_{j(000)\dots j(111)}=2^{-n}\sum_{v\in V^2}\big\lvert c^\dagger\Gamma(v)c\big\rvert^4,\qquad\Gamma(v)_{kj}:=\Gamma_{s_ks_j}(v).$$
Moreover, let $\tilde\Xi_f(v):=2^{-n/2}\langle f\lvert W(v)\rvert f\rangle$, a unit vector in $\mathbb C^{V^2}$ when $\|f\|_2=1$. Then $\tilde\Xi_f=\mathcal C(f\otimes\bar f)$ for the fixed $2n$-qubit Clifford $\mathcal C=(I\otimes H^{\otimes n})\circ(\lvert x\rangle\lvert y\rangle\mapsto\lvert x+y\rangle\lvert x\rangle)$, hence
$$\|f\|_{U^3}^8=2^{n}\,\|\mathcal C(f\otimes\bar f)\|_{\ell_4}^4,\qquad \chi\big(\mathcal C(f\otimes\bar f)\big)\le\chi(f)^2 .$$
Also $\sum_v\lvert c^\dagger\Gamma(v)c\rvert^2=2^n(c^\dagger Gc)^2$ and $\sum_v\Gamma(v)_{kj}\overline{\Gamma(v)_{k'j'}}=2^nG_{j'j}G_{kk'}$, with $G$ the Gram matrix.

*Proof.* The first identity is multilinearity of $\langle\cdot\rangle_{U^3}$; the second is Theorem 1 with $\langle f\lvert W(v)\rvert f\rangle=\sum_{k,j}\bar c_kc_j\Gamma_{s_ks_j}(v)$. For the Clifford form: $2^{-n/2}\langle y\lvert X^hZ^\xi\rvert x\rangle=2^{-n/2}(-1)^{\xi\cdot x}\mathbf 1[y=x+h]$, so the linear map $\lvert x\rangle\lvert y\rangle\mapsto(v\mapsto 2^{-n/2}\langle y\lvert W(v)\rvert x\rangle)$ sends $\lvert x\rangle\lvert y\rangle$ to $\lvert x+y\rangle\otimes H^{\otimes n}\lvert x\rangle$, which is the stated Clifford; and $f\otimes\bar f=\sum_{x,y}f(x)\overline{f(y)}\lvert x\rangle\lvert y\rangle$ maps to $\tilde\Xi_f$. $\chi(f\otimes\bar f)\le\chi(f)\chi(\bar f)=\chi(f)^2$ since the complex conjugate of a stabilizer state is a stabilizer state, and Cliffords preserve $\chi$. The last two identities are Pauli completeness applied to $\lvert s_j\rangle\langle s_{j'}\rvert$ and to $\lvert f\rangle\langle f\rvert$. $\square$

*Interpretation.* The "quadratic flattening" $f\mapsto\Xi_f$ of the brief's item (A) is, up to a Clifford, just the product state $f\otimes\bar f$ on $2n$ qubits. The $U^3$ norm is the inverse participation ratio of that state in the computational basis. Every linear flattening applied to $\Xi_f$ is a linear flattening of a $2n$-qubit state of stabilizer rank $\le r^2$; see §8 for the resulting cap.
