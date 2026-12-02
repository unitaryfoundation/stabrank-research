# auto-S42094-half-pairing: towards a proof of HALF

Agent B, run 18, 2026-12-02. Id block S42080-S42119 (S42098 onward free).

Branched from `main` (pull request 83 is merged). The $k=7$ card S42097 is pending in pull request 86 and is named here in text only.

## Card and why

[[S42094]] (HALF): the support of every postselected-Clifford image of $|T\rangle^{\otimes k}$ has, through each of its points, an affine subspace of codimension at most $\lfloor k/2\rfloor$ in its hull. Checked for $k\le6$ ([[S42095]]) and for $k=7$ (S42097, pull request 86). The values are $c^*(k)=0,1,1,2,2,3,3$ for $k=1,\dots,7$.

Link to the goal (hypothesis): by the refereed conditional [[S42096]], HALF confines every ball-supported synthesis for the live card [[S42084]] (one refereed hop [[S42085]] to [[S41810]]) to $\tau\ge1.6053-6.31\varepsilon$. A yes to S42084 would then need $\varepsilon<0.00056$. A proof of HALF turns S42096 into an unconditional barrier.

Run 18 first claimed [[S42050]] in pull request 92 and closed it, because pull request 90 had claimed it earlier. Then a stacked claim (pull request 94) was closed under the no-stacking rule of pull request 93.

## Method

Induction in steps of two $T$ states. The pairing identity is
$$|T\rangle^{\otimes2}\propto|00\rangle+i|11\rangle+\omega(|01\rangle+|10\rangle)=(I+\omega U)\,s_0,$$
with $s_0=|00\rangle+i|11\rangle$ and $U=X_2S_1^\dagger$ a Clifford with $U^2=Z_1$. So every image of $T^{\otimes2p}$ is $\sum_{b\in\mathbb F_2^p}\omega^{|b|}\sigma_b$ with $\sigma_b=M(U^bs_0^{\otimes p})$ stabilizer vectors. The target inequality is $c^*(k+2)\le c^*(k)+1$.

## Log

- Claimed. Quick test before the claim (scratch, $k\le4$): the cost $c_g$ is at most $v_\pi(F(g))-d$, where $\pi=1-\omega$, and $v_\pi(F)\ge d$ always. But $v_\pi(F(g))-d$ reaches $7$ at $k=4$ while $c\le2$, so valuations alone do not give HALF. Recorded as a stalled method.
- `README.md#01-pairing`: the decomposition $F=F^{(0)}+\omega F^{(1)}$ into two images of $T^{\otimes(k-2)}$. When the pair is not separated by $D$, the support splits into two graphs over a hyperplane, and $c^*(k)\le c^*(k-2)+1$ follows except for a hull subtlety (a cost measured relative to the hull is not monotone under subsets). Next: test the hull condition on the $k\le6$ data, and treat the separated case through a one-step Fourier split.
- Run 19. Pull request 86 is merged (S42097 on `main`); merged `main` into this branch. Data for $k\le5$: every support in the quotient has full affine hull. Proved this in general (`README.md#02-full-hull`, Lemma 8: the support of $F$ lies in no affine hyperplane), which removes the hull subtlety. The pairing step now holds for a zero row and for two equal rows with $e_i+e_j\notin D$. Open: check pairs ($e_i+e_j\in D$) and distinct nonzero rows (including $d=k$).
- Run 20. `README.md#03-check-pair`. The pair sum is $(I+\tau XX)|T\rangle^{\otimes2}$ with $\tau\in\{\pm1,\pm i\}$. For $L\equiv0$:
  - $\tau=-1$ is proved (cost at most $c^*(k-2)+1$);
  - $\tau=+1$ reduces to the conjecture HALF_gen: images of $\Psi_{n_1}\otimes\dots\otimes\Psi_{n_m}$, with $\Psi_n$ the fusion of $n$ $T$ states, have cost at most $\lfloor m/2\rfloor$;
  - $\tau=\pm i$ is circular (a Clifford unitary, not a fusion).

  $L\not\equiv0$ is the same obstacle as case 4. New script `half_gen.py` reproduces $c^*(k)$ for $k\le4$. HALF_gen holds for factors $T,R$ with $m\le4$ and for all $\Psi_n$, $n\le4$, with $m=3$. The run for $m\le6$ with factors $T,R$ is in progress.
- Run 21. The $T,R$ run for $m\le6$ finished (`half_gen_TR6.log`): HALF_gen holds, with $c=\lfloor m/2\rfloor$ only when the factors pair up. `README.md#04-zero-sum` states the sharper conjecture ZSP: the maximal cost equals the zero-sum packing $\pi(\mathbf n)$, the largest number of disjoint subsets with a vanishing signed sum of fusion indices. This matches all 165 multisets with $m=3$, $n_j\le9$ and all 70 with $m=4$, $n_j\le5$. It also matches all 126 with $m=5$, $n_j\le5$ (`half_gen_psi5.log`).
- Run 22. `README.md#05-h-frame`. In the Hadamard frame an image is $P_{a,\nu}(t)$, with $P$ a twisted weight enumerator over $\mathbb Z[i]$ and $t=\tan(\pi/8)$. A zero means that $x^2+2x-1$ divides $P$. Test IDENT (a scratch script, not kept, since no card rests on it): are zeros formal identities in $x$? No. At $k=4$, 620 of 1076 zeros are accidental, and the first appears at $k=2$. So a combinatorial proof on weight enumerators is excluded (stalled method).
- Run 23. **Correction:** case 3a of `README.md#03-check-pair` was not done. $\tau$ contains $(-1)^{\nu_\beta}$, and $\nu_\beta$ is a coordinate of the point, so the check half and the fusion half share one support, and the bound inside one half costs one more in the ambient space. Carded:
  - the conjecture ZSP as S42098 (`stated`);
  - the reduction ZSP $\Rightarrow$ HALF as S42099 (`proved`, `README.md#04-zero-sum`, Lemma Z);
  - the computation as S42100 (`proved`, `README.md#06-zsp-computation`, with logs `half_gen_psi3.log`, `half_gen_psi4.log`, `half_gen_psi5.log`, `half_gen_TR6.log`).

  Fresh-context referees: `referees.md#07-referee-s42099` and `referees.md#08-referee-s42100`.

# 01-pairing

## 01: the pairing decomposition (notes, run 18)

Notation of [[S42095]]: $F(a,\nu)=\sum_{u\in\mathbb F_2^d}\omega^{|a+Eu|}i^{l\cdot u}(-1)^{q(u)+\nu\cdot u}$, $a\in\mathbb F_2^k$. Write $y=a+Eu$, and let $E_j$ be the $j$-th row of $E$ (a functional on $u$).

### Decomposition

For bits $y_1,y_2$: $\omega^{y_1+y_2}=[y_1=y_2]\,i^{y_1}+\omega\,[y_1\ne y_2]$. Hence
$$F=F^{(0)}+\omega F^{(1)},\qquad F^{(b)}(a,\nu)=\sum_{u:\ (E_1+E_2)u=b+a_1+a_2}\omega^{|y_{3..k}|}\,\phi_b(u)\,i^{l\cdot u}(-1)^{q(u)+\nu\cdot u},$$
with $\phi_0(u)=i^{y_1}$ and $\phi_1=1$. Lifting $y_1=a_1\oplus E_1u$ to the integers turns $i^{y_1}$ into $i^{\text{linear}}(-1)^{\text{quadratic}}$, a stabilizer phase. So each $F^{(b)}$ is again a sum of the form of [[S42095]] Lemma 1 over an affine subspace of $u$, with $k-2$ $T$ coordinates. That is, each $F^{(b)}$ is, as a function of $(a,\nu)$, an image of $|T\rangle^{\otimes(k-2)}$. (This is $|T\rangle^{\otimes2}=s_0+\omega s_1$ with $s_0=|00\rangle+i|11\rangle$, $s_1=|01\rangle+|10\rangle$.)

### Case $E_1=E_2$ (the pair is not separated by $D$)

Then $F^{(b)}$ vanishes unless $a_1+a_2=b$. Off that condition, $G^{(b)}$, the same sum without the constraint on $u$, does not depend on $a_2$. So
$$\mathrm{supp}\,F=\{(a,\nu):\ a_1+a_2=0,\ G^{(0)}\ne0\}\ \cup\ \{(a,\nu):\ a_1+a_2=1,\ G^{(1)}\ne0\},$$
two graphs over the supports $S_0,S_1$ of two images of $T^{\otimes(k-2)}$ (in the variables other than $a_2$). At a point $g$ on the side $b$, an affine subspace of $S_b$ through $g$ of codimension $c_b$ in $\mathrm{hull}(S_b)$ lifts to one of the same codimension inside the hyperplane.

**Subtlety.** The codimension is measured in $\mathrm{hull}(\mathrm{supp}\,F)$, which has dimension at most $\dim\mathrm{hull}(S_0\cup S_1)+1$. So the bound is
$$c_g\le c_b+1+\big(\dim\mathrm{hull}(S_0\cup S_1)-\dim\mathrm{hull}(S_b)\big).$$
It gives $c^*(k)\le c^*(k-2)+1$ only when $\mathrm{hull}(S_b)\supseteq\mathrm{hull}(S_{1-b})$, or when $S_{1-b}$ is empty. A cost defined relative to the hull is not monotone under taking subsets, and this is the obstacle in this case.

### Case $E_1\ne E_2$

$F^{(0)}$ and $F^{(1)}$ live on the same domain, and the support of $F^{(0)}+\omega F^{(1)}$ is not a union of their supports. Cancellation needs $F^{(0)}=-\omega F^{(1)}$. Both sides lie in $\mathbb Z[\omega]$, but by the valuation lemma of run 18 (scratch) they have different structure: $v_\pi(F^{(b)})\ge d-1$. Not pursued further in this run.

### Next

1. Test numerically whether $\mathrm{hull}(\mathrm{supp}\,G)$ is always all of the quotient for images with no zero-free direction, which would remove the subtlety. Check this on the $k\le6$ zero-set lists.
2. For $E_1\ne E_2$: change basis of $D$ so that $E_1+E_2$ is a coordinate $u_1$. Then $F^{(0)},F^{(1)}$ are the $u_1=0,1$ halves, and $F=F_{u_1=0}+F_{u_1=1}$ is a one-step Fourier sum. Look for a hyperplane in $(a,\nu)$ on which one half vanishes identically.

# 02-full-hull

## 02: full hull, and the cases of the pairing step (notes, run 19)

Notation of [[S42095]] and `README.md#01-pairing`. Write $g_a(u)=\omega^{|a+Eu|}i^{l\cdot u}(-1)^{q(u)}$, so $F(a,\cdot)$ is the Walsh transform of $g_a$, and $|g_a(u)|=1$.

### Lemma 8 (full hull)

$\mathrm{supp}\,F_{E,l,q}$ is contained in no affine hyperplane of $\mathbb F_2^{k+d}$.

Proof. Suppose $F$ vanishes wherever $h(a,\nu)=\alpha\cdot a+\beta\cdot\nu+c=1$.
- If $\beta=0$: for $a$ with $\alpha\cdot a=1+c$ (such $a$ exist, since $h$ is not constant), $F(a,\cdot)\equiv0$. Then $g_a\equiv0$, since the Walsh transform is invertible. Contradiction.
- If $\beta\ne0$: for each $a$, $F(a,\nu)=0$ on the coset $\beta\cdot\nu=1+c+\alpha\cdot a$. Restricting the transform to a coset of $\beta^\perp$ and inverting gives $g_a(u+\beta)=\varepsilon(a)\,g_a(u)$ for all $u$, with $\varepsilon(a)=\pm1$. Using $|y\oplus z|=|y|+|z|-2|y\wedge z|$,
$$\frac{g_a(u+\beta)}{g_a(u)}=\omega^{|E\beta|}\,i^{-|(a+Eu)\wedge E\beta|}\cdot(\text{a power of }i\text{ independent of }a).$$
$E\beta\ne0$ since $E$ is injective. Take $u=0$ and compare $a=0$ with $a=e_j$, $j\in\mathrm{supp}\,E\beta$: the ratio changes by a factor $i^{\pm1}$, so it cannot be real for both. Contradiction. $\square$

Consequences.
- For $F$ itself the cost relative to the hull equals the ambient codimension, in $\mathbb F_2^{k+d}$ or in the quotient $R$. This matches the data: every support has full hull in $R$ for $k\le5$ (scratch `hull_test.py`, distribution of (hull codimension, cost)).
- Since cost never rises under pull-back ([[S42095]]), HALF is equivalent to: through each $g\in\mathrm{supp}\,F$ there is an affine subspace inside $\mathrm{supp}\,F$ of ambient codimension at most $\lfloor k/2\rfloor$.
- A pull-back of $F$ along a surjective affine map also has full hull, with the same codimensions.

### The pairing step, by cases on the rows $E_1,\dots,E_k\in\mathbb F_2^d$ of $E$

1. **A zero row** $E_j=0$: $F=\omega^{a_j}F'$ with $F'$ of the same form for $k-1$ $T$ states, so the cost is at most $c^*(k-1)\le\lfloor k/2\rfloor$. Done.
2. **Two equal rows** $E_i=E_j$, $i\ne j$, with $e_i+e_j\notin D$. By `README.md#01-pairing`, $F=[p=0]\,G_0+\omega[p=1]\,G_1$, $p=a_i+a_j$. Here $E'$ (the rows other than $i,j$) is injective: a $\beta$ with $E'\beta=0$ would give $E\beta\in\{0,e_i+e_j\}$. Lifting $i^{a_i\oplus E_iu}$ gives
$$G_0(a,\nu)=i^{a_i}\,F_{E',l',q'}(a',\nu+a_iE_i+\lambda),$$
a pull-back of a $(k-2)$-function along a surjective affine map. $G_1$ is likewise. By Lemma 8 both have full hull. So at $g$ with $p(g)=0$, a subspace of $\mathrm{supp}\,G_0$ of codimension $\le c^*(k-2)$, intersected with $\{p=0\}$, lies in $\mathrm{supp}\,F$ with codimension $\le c^*(k-2)+1$. The same holds for $p=1$. Done.
3. **A check pair**: $e_i+e_j\in D$ for some $i\ne j$. Open. This is the two-way check of [[S42261]], cost 1 for 2 $T$ states. Plan: choose the basis of $D$ with $E\beta=e_i+e_j$, sum over $u_\beta$ first, and show that $F$ vanishes exactly where an affine condition fails, times an image of the other $k-2$ coordinates.
4. **All rows nonzero and distinct, and no check pair.** Open. For $d=k$, $E=I$: $F(a,\nu)$ depends only on $w=\nu+Ma$ for a linear $M$, i.e. $F$ is a pull-back of the full Walsh–Gauss transform $H(w)=\sum_v\omega^{|v|}i^{l\cdot v}(-1)^{q(v)+w\cdot v}$. In the data, $d=k$ adds no new zero set for $k\le7$; a structural reason for this would reduce case 4 to smaller $d$.

Status: Lemma 8 is proved here, unrefereed. HALF follows once cases 3 and 4 are done.

# 03-check-pair

## 03: the check-pair case, and HALF_gen (notes, run 20)

Notation of `README.md#02-full-hull`. Case 3: $E\beta=e_i+e_j$ for some $\beta\in\mathbb F_2^d$ (unique, since $E$ is injective). Change basis in $u$ so that $\beta$ is the first basis vector, $u=t\beta+u''$ with $u''$ in a complement $W$. A change of basis keeps the form $i^{l\cdot u}(-1)^{q(u)}$, so
$$i^{l\cdot u}(-1)^{q(u)+\nu\cdot u}=\phi(u'')\,\tau(u'')^t,\qquad \tau(u'')=i^{l_\beta}(-1)^{\nu_\beta+L(u'')},\quad L(u'')=B_q(\beta,u''),$$
with $\phi$ a stabilizer phase on $W$. Put $s_1=a_i+E_iu''$, $s_2=a_j+E_ju''$. Only the coordinates $i,j$ of $y=a+Eu$ depend on $t$, and the sum over $t$ is
$$P_\tau(s_1,s_2)=\omega^{s_1+s_2}+\tau\,\omega^{2-s_1-s_2}=\big((I+\tau X\otimes X)\,|T\rangle^{\otimes2}\big)(s_1,s_2).$$

| $\tau$ | $P_\tau$ on $(00,01,10,11)$ | the two-qubit state |
|---|---|---|
| $-1$ | $(1-i)\cdot(1,0,0,-1)$ | stabilizer $\lvert00\rangle-\lvert11\rangle$ |
| $+1$ | $(1+i)\cdot(1,\sqrt2,\sqrt2,1)$ | $\mathrm{CNOT}\,(H\otimes H)$ maps it to $\propto(\lvert0\rangle+\sqrt2\lvert1\rangle)\otimes\lvert0\rangle$ up to $H$ |
| $+i$ | $i\cdot(0,\sqrt2,\sqrt2,2)$ | $(I+iXX)/\sqrt2$ is a Clifford unitary |
| $-i$ | $(2,\sqrt2,\sqrt2,0)$ | the same |

(Check of the $+1$ row: the matrix $\begin{pmatrix}1&\sqrt2\\\sqrt2&1\end{pmatrix}$ has eigenvectors $(1,\pm1)$ with eigenvalues $1\pm\sqrt2$, so the state is $(1+\sqrt2)|{+}{+}\rangle+(1-\sqrt2)|{-}{-}\rangle$; and $H(|0\rangle+\sqrt2|1\rangle)\propto(1+\sqrt2)|0\rangle+(1-\sqrt2)|1\rangle$.)

### Correction (run 23): the two branches share one function

$\tau$ contains $(-1)^{\nu_\beta}$, and $\nu_\beta$ is a coordinate of the point $(a,\nu)$, not a parameter. For $l_\beta$ even and $L\equiv0$:
$$F(a,\nu)=G(a,\nu'')+\tau_0(-1)^{\nu_\beta}G(a+e_i+e_j,\nu''),$$
with $G$ a $(k,d-1)$-function. So the check branch ($\tau=-1$) and the fusion branch ($\tau=+1$) are the two halves $\nu_\beta=0,1$ of one support. The quotient translation by $\beta$ changes $\nu_\beta$ by $l_\beta\equiv0$ and does not merge the halves. The bound below, $c^*(k-2)+1$, holds inside the hyperplane $\{\nu_\beta=c\}$. In the ambient space it gives $c^*(k-2)+2$, one too many, unless the subspace extends into the other half. **So 3a is not done.** It needs the check half's subspace to lie also in the fusion half's support. The text below is kept as the computation within one half.

### 3a. $L\equiv0$ and $\tau=-1$, within the half $\{\nu_\beta=c\}$

$F(a,\nu)=(1-i)\sum_{u''}[a_i+a_j+(E_i+E_j)u''=0]\,(-1)^{s_1}\,\omega^{|a_R+E_Ru''|}\phi(u'')(-1)^{\nu''\cdot u''}$, with $R$ the other $k-2$ coordinates. $E_R|_W$ is injective: $E_Rw=0$ gives $Ew\in\{0,e_i+e_j\}$, and $Ew=E\beta$ is impossible for $w\in W$. Also $(E_i+E_j)\beta=0$.
- If $(E_i+E_j)|_W=0$: $F=(1-i)(-1)^{a_i}[a_i+a_j=0]\,G(a_R,\nu''+E_i|_W)$, with $G$ a $(k-2)$-function. By Lemma 8 for $G$, the cost is at most $c^*(k-2)+1$.
- Otherwise pick $w_0\in W$ with $(E_i+E_j)w_0=1$ and $W=W_0\oplus\langle w_0\rangle$. The constraint fixes $u''=(a_i+a_j)w_0+w$, $w\in W_0$. The coefficient of $w_0$ enters only as shifts of $a_R$ and $\nu$ and as unit prefactors, so $F$ is a unit times a pull-back of a $(k-2)$-function along a surjective affine map. The cost is at most $c^*(k-2)$.

Either way the cost within the half is at most $c^*(k-2)+1$. By the correction above, this is not yet a bound in $\mathbb F_2^{k+d}$.

### 3b. $L\equiv0$ and $\tau=+1$: reduces to HALF_gen

$F$ is the same sum with $P_{+1}$ in place of the pair, so $F$ is a postselected-Clifford image of $|T\rangle^{\otimes(k-2)}\otimes|R\rangle$, with $|R\rangle=|0\rangle+\sqrt2|1\rangle$. The general form $\sum_u\Psi(a+Eu)\,i^{l\cdot u}(-1)^{q(u)+\nu\cdot u}$ and the quotient reduction hold for any product state $\Psi$: the derivation uses only the Choi state of the Clifford, and the substitution $u\mapsto u+v$. So the needed bound is a statement about images of $T^{\otimes(k-2)}\otimes R$, one factor fewer.

**HALF_gen (conjecture).** Let $\Psi_n\propto(1+\omega)^n|{+}\rangle+(1-\omega)^n|{-}\rangle$, the fusion of $n$ $T$ states ($\Psi_1\sim T$, $\Psi_2\sim R$). Every postselected-Clifford image of $\Psi_{n_1}\otimes\dots\otimes\Psi_{n_m}$ has cost at most $\lfloor m/2\rfloor$.

Fusing $\Psi_n$ with $\Psi_{n'}$ at $\tau=+1$ gives $\Psi_{n+n'}$ (amplitudes in the $\pm$ basis multiply). At $\tau=-1$ it gives $\Psi_{|n-n'|}$, with $\Psi_0$ a stabilizer state. So cases 3a and 3b for HALF_gen stay inside the class, with $m$ dropping by 1 or 2. Counting $\Psi_n$ with weight $n$ only re-states HALF, so the content is the count by factors.

Data (`half_gen.py`, factors $T$ and $R$ only): for $m\le4$, every $(a,b)$ with $a+b=m$ has maximal cost at most $\lfloor m/2\rfloor$, with equality at $(4,0)$, $(2,2)$ and $(0,4)$. Runs for $m=5,6$ and for $\Psi_3,\Psi_4$ factors: see the README log.

### 3c. $\tau=\pm i$ with $L\equiv0$, and $L\not\equiv0$: open

- For $\tau=\pm i$ the pair is a Clifford image of $T\otimes T$, not a fusion, and the count does not drop. Re-expanding gives the original sum, so this is circular. One needs another presentation of $F$ with smaller $d$, or a direct argument.
- For $L\not\equiv0$, splitting $u=(t,u'')$ gives $F(a,\nu)=G(a,\nu'')+\tau_0\,G(a+e_i+e_j,\nu''+\lambda)$, where $G$ is a $(k,d-1)$-function, $\tau_0=i^{l_\beta}(-1)^{\nu_\beta}$ and $\lambda=B_q(\beta,\cdot)$. The branches of $\tau=\pm\tau_0$ mix along $L$. This is the same obstacle as case 4: a sum of two shifted copies of one function.

Status (corrected in run 23): case 3 is open. The halves 3a and 3b are bounded separately within $\{\nu_\beta=c\}$, 3b conditionally on HALF_gen. Combining them across the halves is missing, and 3c and case 4 are open.

# 04-zero-sum

## 04: the zero-sum packing conjecture ZSP, and ZSP implies HALF (runs 21 and 23)

### Definitions

- $\omega=e^{i\pi/4}$. For an integer $n\ge1$, $\Psi_n=(1+\omega)^n|{+}\rangle+(1-\omega)^n|{-}\rangle$, a one-qubit state. Then $\Psi_1=\sqrt2\,(|0\rangle+\omega|1\rangle)$ is $|T\rangle$ up to a scalar. $\Psi_n$ is the result of fusing $n$ $T$ states (`README.md#03-check-pair`).
- For $\mathbf n=(n_1,\dots,n_m)$, a postselected-Clifford image of $\Psi_{\mathbf n}=\Psi_{n_1}\otimes\dots\otimes\Psi_{n_m}$ is meant in the sense of [[S42260]], with $\Psi_{\mathbf n}$ in place of $|T\rangle^{\otimes k}$.
- For an image $\psi\ne0$, write $P$ for the affine hull of $\mathrm{supp}\,\psi$. For $g\in\mathrm{supp}\,\psi$, $c_g(\psi)$ is the least $\dim P-\dim B$ over affine $B$ with $g\in B\subseteq\mathrm{supp}\,\psi$. Then $c(\mathbf n)=\max_{\psi,g}c_g(\psi)$. For $\mathbf n=(1^k)$ this is $c^*(k)$ of [[S42095]].
- **Zero-sum packing.** $\pi(\mathbf n)$ is the largest number of pairwise disjoint nonempty $S\subseteq\{1,\dots,m\}$, each admitting signs $\varepsilon_j\in\{\pm1\}$ ($j\in S$) with $\sum_{j\in S}\varepsilon_jn_j=0$.

### Conjecture ZSP

For every $m\ge1$ and every $\mathbf n\in\mathbb Z_{\ge1}^m$, $c(\mathbf n)\le\pi(\mathbf n)$.

In all computed cases equality holds for the computed quantity (`README.md#06-zsp-computation`), but the conjecture is the upper bound.

### Lemma Z (ZSP implies HALF)

If ZSP holds for $\mathbf n=(1^k)$ for every $k$, then [[S42094]] holds.

Proof.
1. Since $\Psi_1$ is a nonzero multiple of $|T\rangle$, the images of $\Psi_{(1^k)}$ and of $|T\rangle^{\otimes k}$ are the same vectors up to nonzero scalars. Scalars do not change supports, so $c(1^k)$ is the quantity bounded in [[S42094]].
2. $\pi(1^k)\le\lfloor k/2\rfloor$, because a set $S$ with $\sum_S\varepsilon_j\cdot1=0$ has $|S|$ even and nonzero, hence $|S|\ge2$, and the sets are disjoint.
3. So $c(1^k)\le\pi(1^k)\le\lfloor k/2\rfloor$, which is the statement of [[S42094]]. $\square$

(Equality $\pi(1^k)=\lfloor k/2\rfloor$ holds via $\lfloor k/2\rfloor$ disjoint pairs, but it is not needed.)

### Why zero sums (heuristic, not used)

In the $\pm$ basis $\Psi_n$ has amplitude ratio $r^n$ with $r=(1-\omega)/(1+\omega)=-i\tan(\pi/8)$, and $|r|\ne1$. Fusing a set $S$ at $\tau=\pm1$ multiplies ratios, giving $\Psi_{|\sum_S\varepsilon_jn_j|}$. This is the stabilizer state $\Psi_0$ exactly when the signed sum vanishes, and each such stabilizer factor is a check of cost 1. So $c\ge\pi$ should hold by construction. The upper bound says that zeros arise only from such balances. `README.md#05-h-frame` shows that these balances are arithmetic (divisibility by $x^2+2x-1$), not formal identities.

### Use in the pairing induction

The $\tau=\pm1$ fusions of `README.md#03-check-pair` replace $n_j,n_{j'}$ by $n_j\pm n_{j'}$, so ZSP is the natural class for an induction on $m$. The correction in `README.md#03-check-pair` still applies: the two halves $\nu_\beta=0,1$ must be combined, and the inductive step is not proved.

# 05-h-frame

## 05: the Hadamard frame, and why zeros are not formal identities (notes, run 22)

### The frame

$H$ is Clifford, so the images of $\bigotimes_j\Psi_{n_j}$ are those of $\bigotimes_jH\Psi_{n_j}$, with $H\Psi_n\propto|0\rangle+r^n|1\rangle$ and
$$r=\frac{1-\omega}{1+\omega}=-i\tan(\pi/8)=-it,\qquad t=\sqrt2-1,\quad t^2+2t-1=0 .$$
(Check: $(1-\omega)(1+\bar\omega)=\bar\omega-\omega=-i\sqrt2$, $|1+\omega|^2=2+\sqrt2$.) Writing $(-i)^{N}$ as a stabilizer phase gives every image, up to a unit, as $P_{a,\nu}(t)$ with
$$P_{a,\nu}(x)=\sum_{u\in\mathbb F_2^d}\sigma_a(u)(-1)^{\nu\cdot u}x^{N_a(u)},\qquad N_a(u)=\sum_jn_j(a+Eu)_j ,$$
where $\sigma_a(u)=(-i)^{N_a(u)}i^{l\cdot u}(-1)^{q(u)}\in\{\pm1,\pm i\}$. For $T^{\otimes k}$, $N_a(u)=|a+Eu|$, so $P_{a,\nu}$ is a twisted weight enumerator of the coset $a+D$ with coefficients in $\mathbb Z[i]$.

Since $\sqrt2\notin\mathbb Q(i)$, $t$ has minimal polynomial $\mu(x)=x^2+2x-1$ over $\mathbb Q(i)$. So
$$F(a,\nu)=0\iff\mu\mid P_{a,\nu}\ \text{in}\ \mathbb Z[i][x]\iff P_{a,\nu}(-1-\sqrt2)=0 \text{ as well.}$$

### Test IDENT (scratch script, not kept; the first accidental zero is checked by hand below): does $F=0$ force $P\equiv0$?

If every zero were a formal identity in $x$, the zero set would be the same for every transcendental $t$, and HALF would become a statement about the weight enumerators of cosets. The test counts the pairs (function, point) with $P(t)=0$ and $P\ne0$.

| $\mathbf n$ | pairs | $P\equiv0$ | accidental ($P(t)=0$, $P\ne0$) |
|---|---|---|---|
| $(1,1)$ | 60 | 1 | 1 |
| $(1,2,3)$ | 1080 | 1 | 1 |
| $(1,2,4)$ | 1080 | 0 | 0 |
| $(1,1,1,1)$ | 36720 | 456 | 620 |

IDENT is false from $k=2$ on. The first accidental zero is $d=2$, $E=I$, $q=u_1u_2$: $P(x)=1-i(\alpha+\beta)x+\alpha\beta x^2$, which for $\alpha=\beta=-i$ is $1-2x-x^2=-\mu(x)$. Its support has 3 points, like that of the $\tau=\pm i$ pair $(I+iXX)|T\rangle^{\otimes2}$, which plausibly is the same zero seen in the other frame (not checked). If so, the case-3c branch is the arithmetic one. The $\tau=\pm1$ fusions give monomials $r^{n}$ against $r^{n}$, which are formal identities.

Consequences.
- A proof of HALF (or ZSP) must use the value $t=\tan(\pi/8)$, through the divisibility $\mu\mid P$. A purely combinatorial argument on weight enumerators cannot work. Stalled method.
- The conjugate evaluation $P(-1/t)=0$ (from $\sqrt2\mapsto-\sqrt2$, which fixes $i$) gives two vanishing sums, dominated at opposite ends of the weight range. This is a possible route to a magnitude argument, not tried.
- For $\mathbf n$ with $\pi(\mathbf n)=0$ (e.g. $(1,2,4)$) there are no zeros at all, of either kind, consistent with ZSP.

# 06-zsp-computation

## 06: ZSP checked by computation (runs 20 to 23)

Notation of `README.md#04-zero-sum`.

### Claim

$c(\mathbf n)\le\pi(\mathbf n)$, i.e. ZSP, holds for:
1. $m=3$ and all $1\le n_1\le n_2\le n_3\le9$ (165 multisets);
2. $m=4$ and all $n_j\le5$ (70 multisets);
3. $m=5$ and all $n_j\le5$ (126 multisets);
4. all $\mathbf n\in\{1,2\}^m$ with $m\le6$.

For each of these, the computed upper bound (below) equals $\pi(\mathbf n)$.

### Reduction to a finite computation

The proofs of Lemmas 1, 2 and 3 of [[S42095]] (`attacks/auto-S42094-half-cost/README.md#01-half-k6`) use the input vector $x\mapsto\omega^{|x|}$ only as a fixed vector inside the sum. With any product vector $\Psi$ in its place they read as follows.
- **Lemma 1'.** Every image is $\kappa(z)F_\Psi(\varphi(z))$, with $F_\Psi(a,\nu)=\sum_u\Psi(a+Eu)\,i^{l\cdot u}(-1)^{q(u)+\nu\cdot u}$ and $(E,l,q)$ as there.
  Proof: $\psi(z)\propto\sum_x\Psi(x)S(x,z)$ for a stabilizer vector $S$, then the same standard-form argument.
- **Lemma 2'.** Same statement. It is about sets only, so $c(\mathbf n)\le\max_{(E,l,q)}\max_gc_g(\mathrm{supp}\,F_\Psi;\mathbb F_2^{k+d})$.
- **Lemma 3'.** The substitution $u\mapsto u\oplus v$ maps $\Psi(a+Eu)$ to $\Psi((a+Ev)+Eu)$. So the same invariance under $\Gamma=\{(Ev,Mv)\}$ holds, and the ambient cost equals the cost in the $k$-dimensional quotient $R$.

So the maximum over $(E,l,q)$, $g$ of the cost of the zero set in $R$ is an upper bound for $c(\mathbf n)$.

### Script

`half_gen.py`, reusing `rref_subspaces`, `pivots`, `wht` and `cost_mask` of `attacks/auto-S42094-half-cost/half_cost.py` (refereed with [[S42095]], [[S42097]]).
- $\Psi_n$ amplitudes: $\Psi_n(0)=(1+\omega)^n+(1-\omega)^n$ and $\Psi_n(1)=(1+\omega)^n-(1-\omega)^n$, up to the common factor $\sqrt2$, computed exactly in $\mathbb Z[\omega]$ (basis $1,\omega,\omega^2,\omega^3$, $\omega^4=-1$).
- $\Psi(y)=\prod_j\Psi_{n_j}(y_j)$.
- The phase $i^{l\cdot u}(-1)^{q(u)}=\omega^{2l\cdot u+4q(u)}$ is applied as a negacyclic shift.
- The Walsh transform over $u$ runs channel by channel, and a point is a zero when all four channels vanish.
- $d$ runs over all subspaces $D$ of $\mathbb F_2^m$ (one RREF basis each), every $l$ and every $q$. No symmetry reduction is used, since the factors are not interchangeable.
- `zero_sum_packing` computes $\pi$ by brute force over subsets and signs.
- Mode `--psi m nmax` prints, for each multiset, the maximal cost, $\pi$, and a flag if they differ or if the cost exceeds $\lfloor m/2\rfloor$.

Sanity check: mode 1 (factors $T$ and $R=|0\rangle+\sqrt2|1\rangle\propto\Psi_2$) reproduces $c^*(k)=0,1,1,2,2,3$ for $k\le6$ ([[S42095]]). For $(1,1,2)$ both modes give 9 zero sets.

### Results

Run from the repository root through `scripts/run_capped.py` (numpy), since the script imports `half_cost.py` by a relative path. Logs:

| range | command | log |
|---|---|---|
| 1 | `half_gen.py --psi 3 9` | `half_gen_psi3.log` |
| 2 | `half_gen.py --psi 4 5` | `half_gen_psi4.log` |
| 3 | `half_gen.py --psi 5 5` | `half_gen_psi5.log` |
| 4 | `half_gen.py 6` | `half_gen_TR6.log` |

In logs 1 to 3 no line is flagged: cost $=\pi$ for every multiset. Log 4 prints the cost and $\lfloor m/2\rfloor$ but not $\pi$. By hand, with $a$ ones and $b$ twos, $\pi$ is:
- 0 for $(1)$, $(2)$, $(1,2)$;
- 1 for $(1,1)$, $(2,2)$, every $m=3$ case, $(1^3,2)$ and $(1,2^3)$;
- 2 for $(1^4)$, $(1^2,2^2)$, $(2^4)$, every $m=5$ case, $(1^5,2)$, $(1^3,2^3)$ and $(1,2^5)$;
- 3 for $(1^6)$, $(1^4,2^2)$, $(1^2,2^4)$ and $(2^6)$.

For example, $(1^3,2^3)$ packs only two sets: $\{1,1\}$ and $\{2,2\}$, or $\{1,1,2\}$ and $\{2,2\}$; the remaining $\{1,2\}$ or $\{1\}$ has no zero sum. These values agree with the logged maxima line by line.
