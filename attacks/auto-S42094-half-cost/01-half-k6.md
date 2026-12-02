# 01: HALF for k <= 6, and what HALF gives for S42084

Notation as in [[S42094]]: $\omega=e^{i\pi/4}$; a postselected-Clifford image of $|T\rangle^{\otimes k}$ as in [[S42260]]; for $G\subseteq\mathbb F_2^n$, $g\in G$ and an affine $P\supseteq G$, $c_g(G;P)$ is the least $\dim P-\dim B$ over affine $B$ with $g\in B\subseteq G$; $c^*(k)$ is the maximum of $c_g(\mathrm{supp}\,\psi;\mathrm{aff}\,\mathrm{supp}\,\psi)$ over all images $\psi$ of $|T\rangle^{\otimes k}$ and all $g$.

## Lemma 1 (parametrisation; run 15)

Every image is $\psi(z)=\kappa(z)F(\varphi(z))$ on an affine $P'\supseteq\mathrm{supp}\,\psi$, $\psi=0$ off $P'$, with $|\kappa|$ a nonzero constant, $\varphi:P'\to\mathbb F_2^{k+d}$ affine and
$$F(a,\nu)=\sum_{u\in\mathbb F_2^d}\omega^{|a+Eu|}\,i^{\,l\cdot u}\,(-1)^{q(u)+\nu\cdot u},$$
$E$ a basis ($k\times d$, rank $d$) of a subspace $D\subseteq\mathbb F_2^k$, $l\in\{0,1\}^d$, $q$ a quadratic form without linear part. Proof: `attacks/auto-S42084-gadget-cost/README.md#01-gadget-cost` (pull request 79), Lemma 1: $\psi(z)\propto\sum_x\omega^{|x|}S(x,z)$ for a stabilizer vector $S$; write $S$ in standard form on its affine support, split coordinates into the fibre direction $u$ and $z$; the $z$-only factors form $\kappa$, the cross terms and the even part of the $\mathbb Z_4$ form give $\nu$, the odd part gives $l$. One basis per subspace suffices: another basis changes $u\mapsto Au$, and $i^{l\cdot(Au)}$ equals $i^{l'\cdot u}$ times a sign $(-1)^{\text{quadratic}+\text{linear}}$, since $x\oplus y=x+y-2xy$. Conversely each $F$ (with $\varphi=\mathrm{id}$) is an image on $k+d$ qubits.

## Lemma 2 (pull-back)

If $G'=\varphi^{-1}(G)$ for an affine $\varphi:P'\to\mathbb F_2^n$ and $g'\in G'$, then $c_{g'}(G';P')\le c_{\varphi(g')}(G;\mathbb F_2^n)$: the preimage of an affine $B\subseteq G$ through $\varphi(g')$ is affine, lies in $G'$ and has codimension in $P'$ at most that of $B$. If $P\subseteq P'$ is the affine hull of $G'$, then $c_{g'}(G';P)\le c_{g'}(G';P')$ (intersect $B'$ with $P$: the codimension does not grow). So $c^*(k)\le\max_{(E,l,q)}\max_g c_g(\mathrm{supp}\,F;\mathbb F_2^{k+d})$.

## Lemma 3 (quotient)

Let $B_q$ be the symmetric matrix of $q$ (zero diagonal, $q(u+v)=q(u)+q(v)+u^TB_qv$) and $M=\mathrm{diag}(l)+B_q$. For $v\in\mathbb F_2^d$,
$$F(a,\nu)=i^{\,l\cdot v}(-1)^{q(v)+\nu\cdot v}\,F(a+Ev,\ \nu+Mv).$$
Proof: substitute $u\mapsto u\oplus v$ in the sum; $|a+E(u\oplus v)|=|(a+Ev)+Eu|$; $l\cdot(u\oplus v)=l\cdot u+l\cdot v-2\sum_jl_ju_jv_j$ as integers, so $i^{l\cdot(u\oplus v)}=i^{l\cdot u}i^{l\cdot v}(-1)^{u\cdot\mathrm{diag}(l)v}$; $q(u\oplus v)=q(u)+q(v)+u^TB_qv$; $\nu\cdot(u\oplus v)=\nu\cdot u+\nu\cdot v$. Collect the factors that do not depend on $u$. $\square$

So $Z=\{F=0\}$ and $G=\mathrm{supp}\,F$ are invariant under the subgroup $\Gamma=\{(Ev,Mv)\}$, of dimension $d$ since $E$ has rank $d$. If $B\subseteq G$ is affine then $B+\Gamma=\bigcup_{\gamma\in\Gamma}(B+\gamma)\subseteq G$ is affine and contains $B$. Hence a largest affine subspace through $g$ inside $G$ may be taken $\Gamma$-invariant. Choose $d$ coordinates $J$ of $\mathbb F_2^k$ on which the rows of $E$ are independent and let $R=\{(a,\nu):a_J=0\}$, a complement of $\Gamma$ of dimension $k$. Every $\Gamma$-orbit meets $R$ in exactly one point, $\Gamma$-invariant affine subspaces of $\mathbb F_2^{k+d}$ correspond to affine subspaces of $R$ with the same codimension, so
$$\max_gc_g(G;\mathbb F_2^{k+d})=\max_{g\in G\cap R}c_g(G\cap R;R).$$
In particular $c^*(k)\le k$, and the computation happens in $R\cong\mathbb F_2^k$ (coordinates: the bits of $a$ outside $J$, then $\nu$).

## Lemma 4 (cost by functionals; run 15 Lemma 3)

For $W=Z+g$ (with $g\notin Z$), $c_g(G;\mathbb F_2^n)\le c$ iff there are linear functionals $f_1,\dots,f_c$ such that every $w\in W$ has $f_i(w)=1$ for some $i$ (then $g+\bigcap_i\ker f_i$ avoids $Z$, and conversely every affine $B\ni g$ of codimension $c$ is of this form). Branching: if $W\ne\emptyset$ and $w_0\in W$, some $f_i$ has $f_i(w_0)=1$, so it suffices to try those $2^{n-1}$ functionals at each level. This is a complete search.

## Lemma 5 (lower bound)

$c^*(2m)\ge m$. The two-way check $\psi_2$ of [[S42261]] is an image of $|T\rangle^{\otimes2}$ with support $A=\{00,01,10\}$, affine hull $\mathbb F_2^2$. Then $\psi_2^{\otimes m}$ is an image of $|T\rangle^{\otimes2m}$ with support $A^m$ and hull $\mathbb F_2^{2m}$. A linear subspace $V$ with $0\in V\subseteq A^m$ projects in each block onto a linear subspace of $\mathbb F_2^2$ avoiding $11$, of dimension at most $1$, so $\dim V\le m$ and $c_0(A^m;\mathbb F_2^{2m})\ge m$. Padding (tensor one more $|T\rangle$, postselect it on $\langle0|$, a nonzero scalar) makes $c^*$ nondecreasing, so $c^*(2m+1)\ge m$.

## Computation

`half_cost.py kmin kmax` (numpy) enumerates one RREF basis $E$ per subspace $D\subseteq\mathbb F_2^k$ of each dimension $d$, every $l$ and every $q$ ($2^{\binom d2}$ forms), evaluates $F$ on $R$ by a Walsh transform in $u$ of the four integer channels of $\omega^{e}$ ($\omega^e=-\omega^{e-4}$ for $e\ge4$; $1,\omega,\omega^2,\omega^3$ are independent over $\mathbb Q$, so a sum is zero iff all four channels vanish), stores each zero set as a $2^k$-bit mask, and for every distinct mask computes $\max_{g\notin Z}c_g$ by the complete search of Lemma 4. Runs through `scripts/run_capped.py`: `uv run --with numpy python -u scripts/run_capped.py --gib 2 attacks/auto-S42094-half-cost/half_cost.py 1 5` (seconds) and `... --gib 3 ... half_cost.py 6 6` (minutes, peak 0.22 GiB). Output (`half_cost.log`):

| $k$ | functions | distinct quotient zero sets | cost histogram | max |
|---|---|---|---|---|
| 1 | 3 | 1 | 0:1 | 0 |
| 2 | 15 | 3 | 0:1, 1:2 | 1 |
| 3 | 135 | 7 | 0:1, 1:6 | 1 |
| 4 | 2295 | 55 | 0:1, 1:36, 2:18 | 2 |
| 5 | 75735 | 348 | 0:1, 1:257, 2:90 | 2 |
| 6 | 4922775 | 10323 | 0:1, 1:3206, 2:6250, 3:866 | 3 |

The function counts equal $\sum_d\binom kd_2\,2^d\,2^{\binom d2}$, and the rows $k\le5$ reproduce the maxima of run 15 (computed there without the quotient, in $\mathbb F_2^{k+d}$). The $k=6$ witness of cost $3$ is $g=0$, $Z=\{e_i+e_j:1\le i<j\le5\}$ in the coordinates of $R$ (bits $1$ to $5$), support hull of dimension $6$. Observation: for $k\le6$ the case $d=k$ adds no zero set beyond $d<k$.

Conclusion (with Lemmas 1 to 5): $c^*(k)=\lfloor k/2\rfloor$ for $k\le6$; [[S42094]] holds for $k\le6$.

## Theorem (HALF bounds every ball-supported synthesis)

Let $1\le t\le K/2$, let $\psi=\sum_{j=1}^R\psi_j$ where each $\psi_j$ is an output on at most $n$ copies (Clifford gates, stabilizer ancillas and Pauli postselections applied to $|T\rangle^{\otimes n}$, as in [[S42089]]; this is a postselected-Clifford image as in [[S42260]]) with $\mathrm{supp}\,\psi_j\subseteq B(K,t)$, and let $|\mathrm{supp}\,\psi\cap L_t|\ge2^{-e}\binom Kt$ with $2^{2t}<2^{-e}\binom Kt/R$. If every $\psi_j$ satisfies the inequality of [[S42094]] (for instance if [[S42094]] holds, or if $n\le6$), then
$$n\ \ge\ 2\Big(K-t-\frac{e+\log_2R+\log_2(t+1)}{\log_2(K/(K-t))}\Big).$$
Proof. $\mathrm{supp}\,\psi\subseteq\bigcup_j\mathrm{supp}\,\psi_j$, so some $j$ has $|\mathrm{supp}\,\psi_j\cap L_t|\ge2^{-e}\binom Kt/R$. Let $U$ be the affine hull of $\mathrm{supp}\,\psi_j$, codimension $c$. As in the proof of [[S42089]] (3): if $c>K-2t$ then $|U|<2^{2t}$, excluded by hypothesis; otherwise $|U\cap L_t|\le(t+1)(1-t/K)^c\binom Kt$, so $c\le(e+\log_2R+\log_2(t+1))/\log_2(K/(K-t))$. Take $g\in\mathrm{supp}\,\psi_j$; [[S42094]] gives an affine $B\ni g$ inside $\mathrm{supp}\,\psi_j\subseteq B(K,t)$ with $\dim B\ge K-c-\lfloor n/2\rfloor$, and $\dim B\le t$ by [[S42088]] (1). So $\lfloor n/2\rfloor\ge K-t-c$, and $n\ge2\lfloor n/2\rfloor\ge2(K-t-c)$, which with the bound on $c$ is the display. $\square$

## Corollary (S42084 under HALF)

With $t=t_K$, $t_K/K\to\rho=\alpha\theta=0.197359895$ ([[S42163]]), $e=\varepsilon K+o(K)$, $\log_2R=o(K)$, $n\le\tau K+o(K)$ and $\varepsilon<0.3$ (so that $2^{2t}$ is negligible, $2\rho<0.3948$ and $h(\rho)=0.71662$): under [[S42094]], every synthesis as in [[S42084]] whose summands are supported in the ball has
$$\tau\ \ge\ 2(1-\rho)-\frac{2\varepsilon}{\log_2(1/(1-\rho))}\ \ge\ 1.60528021-6.3056702\,\varepsilon,$$
using $\log_2(1/(1-\rho))=0.3171748508$ ([[S42089]]). The inequality $0.014\tau<0.02298134-\varepsilon$ of [[S42084]] means $\tau<1.64152428\ldots-71.428571\ldots\varepsilon$; both hold only if $(71.428571-6.3056702)\varepsilon<1.64152429-1.60528021$, i.e. $\varepsilon<0.00055655$. So under HALF, ball-supported syntheses for [[S42084]] are confined to $\tau\in[1.6053,1.6415)$ and $\varepsilon<0.00056$, the window already known for circuit models ([[S42091]]); the nullity bound [[S42089]] gives only $\tau\ge0.8026$. Not covered, as in [[S42089]]: sums whose summands leave the ball and cancel outside it.
