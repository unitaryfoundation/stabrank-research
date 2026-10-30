# succ-05a note: proofs for S3680-S3689

Round 35, agent succ-05a. Roots S3341, S3342, S3344; sibling S3340. This note holds what the route does not prove: the lock for every $m_1$, the coefficient-bit lock, the realization lemma, and the invocation audit of S3346 and S3347.

## 0. Setup {#setup}

Notation of S2240 ($L$, $H$, $U_{\le T_*}$, $H_{\mathrm{deep}}$), S2400 ($C_T^{\mathrm{deep}}$), S2342(1) (normalization $c_l=\varpi^{-e_l}(1+\varpi^3r_l)$, $e_l=-v_\varpi(c_l)$), S2860 ($\omega_{ab}=\overline{\tau_{l_a}}\tau_{l_b}=i^{\ell_{ab}}(-1)^{\beta_{ab}}$). Put $\Omega_T^\circ:=C_T^{\mathrm{deep}}\setminus U_{\le T_*}$, so $x\in\Omega_T^\circ$ means $T_{\mathrm{deep}}(x)=T$ and $x\notin U_{\le T_*}$.

**Balance.** By S2240(1), at $x\in\Omega_T^\circ$, $\sum_{l\in T}c_l\tau_l(x)\in\varpi^{-e_{\mathrm{sh}}}R$. For $T=\{l_1,\dots,l_m\}$ with $e_1=\max_je_j$, multiplying by $\varpi^{e_1}\overline{\tau_{l_1}(x)}$ gives
$$\sum_{j=1}^m\varpi^{e_1-e_j}(1+\varpi^3r_{l_j})\,\omega_{1j}(x)\in\varpi^{e_1-e_{\mathrm{sh}}}R,\qquad\omega_{11}:=1.\tag{0.1}$$

**Three facts on $\omega=i^\ell(-1)^\beta\in\mu_4$** ($\ell,\beta\in\{0,1\}$):

- (F1) $\omega\equiv1\pmod{\varpi}$.
- (F2) $\omega\equiv1+\ell\varpi\pmod{\varpi^2}$. Indeed $-1\equiv1$, and $i-1=i\varpi$, $-i-1=-\varpi$.
- (F3) If $\ell=0$ then $1+\omega\equiv(1\oplus\beta)\varpi^2\pmod{\varpi^3}$, since $2=-i\varpi^2$. If $\ell=1$ then $1+\omega=\varpi(-i)^\beta$ exactly, and $(-i)^\beta\equiv1+\beta\varpi\pmod{\varpi^2}$.

Also $\omega_{14}=\omega_{13}\omega_{34}$ on $A_{134}$, and $\ell_{13}\oplus\ell_{14}=\ell_{34}$ as affine forms on $A_{134}$, since $\ell_{ab}=\tilde\lambda_{l_a}\oplus\tilde\lambda_{l_b}$.

Throughout a *leader-pair tuple* is $T=\{l_1,\dots,l_m\}\subseteq H_{\mathrm{deep}}$, $m\ge3$, $A_T\ne\emptyset$, $e_1=e_2>e_3\ge\dots\ge e_m$. Put $J_s:=\{j\ge3:e_j=e_1-s\}$ and $m_s:=|J_s|$.

## 1. Linear and shifted-quadric locks (S3680, S3681) {#lock}

**Linear lock (S3680).** Let $e_1\ge e_{\mathrm{sh}}+2$. Reduce (0.1) mod $\varpi^2$. Terms with $e_j\le e_1-2$ vanish; the remainders $\varpi^3r$ vanish. By (F1), $1+\omega_{12}+m_1\varpi\equiv0\pmod{\varpi^2}$. By (F3), $1+\omega_{12}\equiv\ell_{12}\varpi\pmod{\varpi^2}$. So $(\ell_{12}+m_1)\varpi\equiv0$, i.e. $\ell_{12}=m_1\bmod2$. $\square$

**Shifted-quadric lock (S3681).** Let $e_1\ge e_{\mathrm{sh}}+3$. Reducing (0.1) mod $\varpi^3$ kills the remainders and every $j$ with $e_j\le e_1-3$:
$$1+\omega_{12}+\varpi\sum_{J_1}\omega_{1j}+\varpi^2\sum_{J_2}\omega_{1j}\equiv0\pmod{\varpi^3}.\tag{1.1}$$

*Case $m_1$ even.* Then $\ell_{12}=0$. By (F3) the first two terms are $(1\oplus\beta_{12})\varpi^2$. By (F2) the $J_1$ sum contributes $m_1\varpi+\varpi^2\sum_{J_1}\ell_{1j}$, and $m_1\varpi\in\varpi^3R$ because $m_1\in2\mathbb Z\subseteq\varpi^2R$. By (F1) the $J_2$ sum contributes $m_2\varpi^2$. Hence $\beta_{12}\oplus\bigoplus_{J_1}\ell_{1j}=1\oplus(m_2\bmod2)$.

*Case $m_1$ odd.* Then $\ell_{12}=1$ and $1+\omega_{12}=\varpi(-i)^{\beta_{12}}$. Divide (1.1) by $\varpi$:
$$(-i)^{\beta_{12}}+\sum_{J_1}\omega_{1j}+\varpi\sum_{J_2}\omega_{1j}\equiv0\pmod{\varpi^2}.$$
By (F2), (F3) the left side is $(1+m_1)+\varpi\bigl(\beta_{12}+\sum_{J_1}\ell_{1j}+m_2\bigr)$, and $1+m_1\in2\mathbb Z\subseteq\varpi^2R$. Hence $\beta_{12}\oplus\bigoplus_{J_1}\ell_{1j}=m_2\bmod2$.

Both cases read $\beta_{12}\oplus\bigoplus_{J_1}\ell_{1j}=(1+m_1+m_2)\bmod2$. $\square$

The route (Thm 1.3(2)) stops at $m_1$ even or $m_1=1$ and leaves odd $m_1\ge3$ as a fibre statement; the odd case above needs no such restriction.

**Specializations.** For $m=4$:

| type | $(m_1,m_2)$ | lock from S3680, S3681 |
|---|---|---|
| (2+1+1), $\delta_{13}=1$ | $(1,\mathbf 1_{\delta_{34}=1})$ | $\ell_{12}=1$, $\beta_{12}\oplus\ell_{13}=\mathbf 1_{\delta_{34}=1}$ |
| (2+1+1), $\delta_{13}=2$ | $(0,1)$ | $\ell_{12}=0$, $\beta_{12}=0$ |
| (2+1+1), $\delta_{13}\ge3$ | $(0,0)$ | $\ell_{12}=0$, $\beta_{12}=1$ |
| (2+2), $\delta=1$ | $(2,0)$ | $\ell_{12}=0$, $\beta_{12}\oplus\ell_{34}=1$ |
| (2+2), $\delta=2$ | $(0,2)$ | $\ell_{12}=0$, $\beta_{12}=1$ |
| (2+2), $\delta\ge3$ | $(0,0)$ | $\ell_{12}=0$, $\beta_{12}=1$ |

Type (2+1+1) with $e_4\ge e_{\mathrm{sh}}+1$ has $e_1\ge e_{\mathrm{sh}}+3$ automatically, so rows 1-3 are exactly parts 1, 2 (first sentence) and 3 of S3340 as sealed. Type (2+2) with $\delta\ge2$ also has $e_1\ge e_{\mathrm{sh}}+3$ automatically; only $\delta=1$ needs the hypothesis.

## 2. Type (2+2): lock and coefficient bit (S3682, S3685) {#type22}

**Lock (S3682).** Let $T$ be Type (2+2) with gap $\delta$ and $e_1\ge e_{\mathrm{sh}}+3$. Rows 4-6 of the table, with $\ell_{13}\oplus\ell_{14}=\ell_{34}$ for $\delta=1$, give $\Omega_T^\circ\subseteq\{\ell_{12}=0,\ \beta_{12}\oplus\ell'=1\}$, where $\ell'=\ell_{34}$ if $\delta=1$ and $\ell'=0$ if $\delta\ge2$. This is route Thm 1.2(1) and S2683(3a), (3b) in pair notation. $\square$

**The coefficient bit.** For $l_1,l_2$ at equal depth put $\rho_{12}:=(r_{l_1}+r_{l_2})\bmod\varpi\in\mathbb F_2$. It is a constant of the two coefficients: $\rho_{12}=0$ iff $c_{l_1}-c_{l_2}\in\varpi^{4-e_1}R$.

**Secondary lock (S3685).** Let $T$ be Type (2+2), $\delta=1$, $e_3\ge e_{\mathrm{sh}}+3$, so $e_1\ge e_{\mathrm{sh}}+4$. Reduce (0.1) mod $\varpi^4$. The remainders of $l_3,l_4$ carry $\varpi^4$ and vanish, and by S3682 $\omega_{12}=\pm1$, so by (F1)
$$1+\omega_{12}+\rho_{12}\varpi^3+\varpi\,\omega_{13}(1+\omega_{34})\equiv0\pmod{\varpi^4}.\tag{2.1}$$

*Fibre $\ell_{34}(x)=0$.* By S3682, $\omega_{12}=-1$, so $1+\omega_{12}=0$. If $\beta_{34}=1$ the last term of (2.1) is $0$, so $\rho_{12}=0$. If $\beta_{34}=0$ the last term is $2\varpi\omega_{13}=-i\varpi^3\omega_{13}\equiv\varpi^3$, so $\rho_{12}=1$. Hence $\beta_{34}(x)=1\oplus\rho_{12}$.

*Fibre $\ell_{34}(x)=1$.* By S3682, $\omega_{12}=+1$, so $1+\omega_{12}=-i\varpi^2$, and $1+\omega_{34}=\varpi(-i)^{\beta_{34}}$. Dividing (2.1) by $\varpi^2$:
$$-i+\rho_{12}\varpi+\omega_{13}(-i)^{\beta_{34}}\equiv0\pmod{\varpi^2}.$$
By (F2), $-i\equiv1+\varpi$ and $\omega_{13}(-i)^{\beta_{34}}\equiv1+(\ell_{13}\oplus\beta_{34})\varpi$. The sum is $2+\varpi(1+\rho_{12}+\ell_{13}+\beta_{34})$, so $\beta_{34}(x)\oplus\ell_{13}(x)=1\oplus\rho_{12}$. $\square$

*Why this replaces the $\gamma$ clauses.* S3340(2) defines $\gamma_{12}$ by $u_{l_1}+u_{l_2}=\varpi^{1+\ell_{12}}(1+2\beta_{12}+2\varpi\gamma_{12})\pmod{\varpi^4}$. At $\ell_{12}=0$ the left side has valuation $\ge2$ and the right side has valuation $1$, so no $\gamma_{12}$ exists; the clause is ill-defined exactly where it is applied. The level-$\varpi^3$ information is the constant $\rho_{12}$, not a function of $x$: in every $\gamma$ clause of S3340, S3341, S3345 read $\gamma_{12}=1\oplus\rho_{12}$.

*Depth is sharp and the sealed $+2$ is off by one.* At $e_3=e_{\mathrm{sh}}+2$ only (1.1) is available. With $r=0$, $\omega_{12}=1$, $\omega_{34}=i$ and either $\omega_{13}\in\{1,i\}$, the left side of (0.1) is $2+2i=2\varpi$ or $0$, both in $\varpi^3R$, so $\ell_{13}$ is free. The route's Thm 1.2(3) has the case $\rho_{12}=0$ under the stronger hypothesis $c_{l_1}-c_{l_2}\in\varpi^{-e_{\mathrm{sh}}}R$.

*Not carded.* The analogous bits: Type (2+2), $\delta=2$, $e_3\ge e_{\mathrm{sh}}+2$ gives $\ell_{34}=\rho_{12}$; Type (2+1+1), $\delta_{13}=2$, $\delta_{34}=1$ gives $\ell_{13}=\rho_{12}$. Each is one line from (0.1) mod $\varpi^4$. No card uses them.

## 3. Forcing and isotropy (S3683, S3684) {#forcing}

Let $T$ be a leader-pair tuple with $e_1\ge e_{\mathrm{sh}}+3$. Put $U^0:=\operatorname{dir}(A_T)\cap W_{12}^0$, let $2\rho$ be the rank of $B_{\beta_{12}}$ on $U^0$, and put $c:=\mathrm{codim}_{A_{12}}(A_T)$. By S2860(2), $\rho\ge r_{12}-c$.

**Forcing (S3683).** Claim: $|A_T\cap(U_{\le T_*}\cup\mathrm{Ov}_{m+1}(H_{\mathrm{deep}}))|\ge\frac12(1-2^{-\rho})|A_T|$.

If $x\in A_T\setminus\Omega_T^\circ$ then $x\in U_{\le T_*}$ or $T_{\mathrm{deep}}(x)\supsetneq T$. So it suffices to bound $|A_T\setminus\Omega_T^\circ|$. By S3680, S3681, $\Omega_T^\circ\subseteq\{x\in F:f(x)=b\}$, where $F:=A_T\cap\{\ell_{12}=a\}$, $a=m_1\bmod2$, $f:=\beta_{12}\oplus\ell'$, $\ell':=\bigoplus_{J_1}\ell_{1j}$ is affine on $A_T$, and $b=(1+m_1+m_2)\bmod2$.

- If $\ell_{12}|_{A_T}$ is nonconstant or constant $\ne a$, then at least $\frac12|A_T|$ lies off $F$. Done.
- Otherwise $F=A_T$ with direction $U^0$, and $f$ is quadratic on $F$ with polar form $B_{\beta_{12}}|_{U^0}$ of rank $2\rho$. Dickson's theorem, as in S2860(1) and (3), gives $|\{f=1\oplus b\}|\ge\frac12(1-2^{-\rho})|F|$. $\square$

When $c<r_{12}$ this is S2860(3) directly, and the bound is $\ge\frac12(1-2^{-(r_{12}-c)})|A_T|\ge\frac14|A_T|$. This is route Thm 1.3(3), first half, for all $m_1$; it also gives route Thm 1.1(2) and 1.2(2).

**Isotropy (S3684).** Claim: if $|A_T\setminus\Omega_T^\circ|<\frac14|A_T|$ then $\ell_{12}|_{A_T}$ is constant, $\operatorname{dir}(A_T)$ is totally isotropic for $B_{\beta_{12}}$, and $\mathrm{codim}_{A_{12}}(A_T)\ge r_{12}+\mathrm{codim}_{W_{12}}(W_{12}^0)$.

By S3680 a nonconstant $\ell_{12}|_{A_T}$ leaves $\frac12|A_T|$ off $\Omega_T^\circ$; so it is constant and $\operatorname{dir}(A_T)=U^0\le W_{12}^0$. By the proof of S3683, $\rho\ge1$ would leave at least $\frac14|A_T|$ off $\Omega_T^\circ$; so $\rho=0$. A totally isotropic subspace of $(W_{12}^0,B_{\beta_{12}})$ has dimension at most $\dim W_{12}^0-r_{12}$, which is the bound. $\square$

The route writes the hypothesis as $|A_T\setminus C_T^{\mathrm{deep}}|<\frac14|A_T|$. That is not enough: points of $U_{\le T_*}\cap C_T^{\mathrm{deep}}$ are outside $\Omega_T^\circ$ and the lock says nothing about them. The hypothesis must be on $\Omega_T^\circ$.

## 4. Type (4) (S3686, S3687) {#type4}

Let $T$ be Type (4) at depth $e\ge e_{\mathrm{sh}}+3$. Since $e-2\ge e_{\mathrm{sh}}+1$, $\Omega_T^\circ\subseteq C_T^{\ge e-2}\setminus U_{\le T_*}$, so S2683(2) gives $\Lambda_T(x)=0$ and $Q_T(x)=0$ at every $x\in\Omega_T^\circ$, where $\Lambda_T:=\bigoplus_j\tilde\lambda_{l_j}$ and $Q_T:=\bigoplus_j\tilde q_{l_j}$.

**Pairing lock (S3686).** Fix $x\in\Omega_T^\circ$. For a pairing $\{a,b\}\sqcup\{c,d\}$ of $\{1,2,3,4\}$, $\ell_{ab}(x)\oplus\ell_{cd}(x)=\Lambda_T(x)=0$. The vector $(\tilde\lambda_{l_j}(x))_j$ has even weight, so some pairing has equal values inside each pair: exactly one at weight 2, all three at weight 0 or 4. For such a pairing $\omega_{ab}=(-1)^{\tilde q_{l_a}\oplus\tilde q_{l_b}}$ and likewise for $cd$, so $\beta_{ab}\oplus\beta_{cd}=Q_T(x)=0$. $\square$

*What was wrong with S3344.* Branch A of the seal reads $\beta_{12}\oplus\beta_{34}\oplus\ell_{13}=0$; the term $\ell_{13}$ does not belong. At $\tau=(1,-1,i,-i)$ the sum is $0$, $\beta_{12}=\beta_{34}=1$ and $\ell_{13}=1$. Branch B of the seal reads $\beta_{13}\oplus\beta_{24}=1$; the constant is wrong too, a fault the review does not list. At $\tau=(1,i,1,i)$ the sum is $2\varpi\in\varpi^3R$, $\ell_{12}=\ell_{34}=1$, $\ell_{13}=\ell_{24}=0$, $\beta_{13}=\beta_{24}=0$. And the seal's depth $e_*\ge e_{\mathrm{sh}}+2$ is too weak for either quadratic clause: at $\tau=(1,1,1,-1)$ the sum is $2\in\varpi^2R\setminus\varpi^3R$ with $\beta_{12}=0$, $\beta_{34}=1$. All three are realized by S3688 (section 5).

**Forcing (S3687).** Let $W_T^0:=\ker(\Lambda_T^{\mathrm{lin}})\le\operatorname{dir}(A_T)$ and let $2r_T$ be the rank of $B_{Q_T}$ on $W_T^0$. Claim: $|A_T\cap(U_{\le T_*}\cup\mathrm{Ov}_5(H_{\mathrm{deep}}))|\ge\frac12(1-2^{-r_T})|A_T|$.

As in S3683, it suffices to bound $|A_T\setminus\Omega_T^\circ|$, and $\Omega_T^\circ\subseteq\{\Lambda_T=0,\ Q_T=0\}$. If $\Lambda_T|_{A_T}$ is nonconstant or constant $1$, at least $\frac12|A_T|$ lies off $\{\Lambda_T=0\}$. If $\Lambda_T|_{A_T}\equiv0$, Dickson gives $|\{Q_T=1\}|\ge\frac12(1-2^{-r_T})|A_T|$. $\square$ This is route Thm 2.2(1).

*Not carded.* Route Thm 2.2(2), second bullet (depth $e\ge e_{\mathrm{sh}}+4$, fibre $a=(0,1,1)$): its first half is the pairing lock; the rest has no user among the cards.

## 5. Realization lemma and sharpness of $e_{\mathrm{sh}}+3$ (S3688, S3689) {#sharp}

**Realization lemma (S3688).** Fix $n\ge k$, $T_*\ge k$, $e_{\mathrm{sh}}\ge0$. Let $D$ be a finite family of pieces $(c_l,\tau_l,A_l)$ with $\tau_l:A_l\to\mu_4$ stabilizer phases, $\dim A_l>T_*$, $v_\varpi(c_l)\le-e_{\mathrm{sh}}-1$. Suppose $f:=\sum_{l\in D}c_l\tau_l\mathbf 1_{A_l}$ takes values in $\varpi^{-e_{\mathrm{sh}}}R$ and is constant on each block of a partition $\mathcal B$ of $\mathbb F_2^n$ into flats of dimension $>T_*$. Then
$$\mathbf 1_{\Lambda_k}=\sum_{l\in D}c_l\tau_l\mathbf 1_{A_l}\;-\sum_{B\in\mathcal B:\,f|_B\ne0}f|_B\,\mathbf 1_B\;+\sum_{y\in\Lambda_k}\mathbf 1_{\{y\}}$$
is a decomposition with $H_{\mathrm{deep}}=D$ and $U_{\le T_*}=\Lambda_k$. The blocks are shallow high pieces (constant phase, coefficient in $\varpi^{-e_{\mathrm{sh}}}R$), the singletons are the low pieces ($\dim0\le T_*$). So for every $x\notin\Lambda_k$: $x\notin U_{\le T_*}$ and $T_{\mathrm{deep}}(x)=\{l\in D:x\in A_l\}$. $\square$

In words: off $\Lambda_k$ the balance (0.1) is the only constraint, whenever $f$ is piecewise constant on high flats. No cell-level statement can be stronger than what the balance implies pointwise at the given depth. It also disposes of the route's alternative hypothesis "or restrict to $A\setminus\Lambda_k$ at $e_{\mathrm{sh}}=0$": S2240(1) gives $t_{\mathrm{deep}}(x)=-t^H_{\mathrm{sh}}(x)$ there, not $0$, and shallow high pieces may be active. The examples below all live at such points. No successor carries that alternative.

**Family.** Let $r\ge0$, $n\ge\max(k,\,2r+2,\,r+T_*+4)$, $x=(y,z,w)$ with $y,z\in\mathbb F_2^r$, $w\in\mathbb F_2^{n-2r}$, $q(x):=y\cdot z$. Blocks: fix $y$ and $(w_1,w_2)$ and split by the value of $q$, which is affine on that slice. Each block has dimension $\ge n-r-3>T_*$, and every function of $(q,w_1,w_2)$ is constant on blocks. Note $2=-i\varpi^2$, $\varpi^{-2}(1+i)=\varpi^{-1}$, $2\varpi^{-1}=1-i$, $(1-i)\varpi^{-1}=-i$. Normalized coefficients have $r_l=0$; write $E:=e_{\mathrm{sh}}$.

- **E1, Type (2+2), $e_1=E+2$, $e_3=E+1$.** $A_{l_j}=\mathbb F_2^n$, $\tau=(1,(-1)^q,1,-1)$, $c=\varpi^{-E}(\varpi^{-2},\varpi^{-2},\varpi^{-1},\varpi^{-1})$. Then $f=-i\varpi^{-E}\mathbf 1_{q=0}$. So $\Omega_T^\circ=\mathbb F_2^n\setminus\Lambda_k$, $\ell_{12}\equiv0$, $\ell_{34}\equiv0$, $\beta_{12}=q$ of rank $2r$, and $\mathrm{Ov}_5(H_{\mathrm{deep}})=\emptyset$.
- **E2, $m=3$, $e_1=E+2$, $e_3=E+1$, codimension 1.** $A_{l_1}=A_{l_2}=\mathbb F_2^n$, $A_{l_3}=\{w_1=1\}$, $\tau=(1,i^{w_1}(-1)^q,1)$, $c=\varpi^{-E}(\varpi^{-2},\varpi^{-2},\varpi^{-1})$. Off $A_{l_3}$: $f=-i\varpi^{-E}\mathbf 1_{q=0}$. On $A_{l_3}$: $f=\varpi^{-E}(1-i)$ if $q=0$, and $f=-i\varpi^{-E}$ if $q=1$. So $\Omega_T^\circ=\{w_1=1\}\setminus\Lambda_k$, $\ell_{12}\equiv1$ and $\ell_{13}\equiv0$ on $A_T$, $\beta_{12}=q$ of rank $2r$, and $\mathrm{Ov}_4(H_{\mathrm{deep}})=\emptyset$.
- **E3, $m=3$, codimension 2.** As E2 with $l_3$ replaced by two pieces $l_3,l_3'$ on $\{w_1=1,w_2=0\}$ and $\{w_1=1,w_2=1\}$; $f$ unchanged. For $T=\{l_1,l_2,l_3\}$: $\mathrm{codim}_{A_{12}}(A_T)=2$, $\Omega_T^\circ=A_T\setminus\Lambda_k$, $\beta_{12}=q$ of rank $2r$ on $\operatorname{dir}(A_T)\cap W_{12}^0$. Since $A_{l_3}\cap A_{l_3'}=\emptyset$, at most three deep pieces are active anywhere, so $\mathrm{Ov}_4(H_{\mathrm{deep}})=\emptyset$.
- **E4, constant phases, all flats $\mathbb F_2^n$, $f$ constant.** $e=(E+2,E+2,E+1,E+1)$ with $\tau=(1,1,1,1)$ (review's S3341 point, $f=\varpi^{-E}(1-2i)$). $e=(E+2,E+2,E+1)$ with $\tau=(1,i,i)$ (review's S3342 point, $f=\varpi^{-E}$). Type (4) at depth $E+3$ with $\tau=(1,-1,i,-i)$ ($f=0$) or $\tau=(1,i,1,i)$ ($f=-i\varpi^{-E}$). Type (4) at depth $E+2$ with $\tau=(1,1,1,-1)$ ($f=-i\varpi^{-E}$). Each point of $\mathbb F_2^n\setminus\Lambda_k$ then lies in $\Omega_T^\circ$ with the stated phases, so every counterexample of section 4 and of the review is realized.

**Sharpness (S3689).** E1 and E2 at $r\ge1$: both values of $\beta_{12}$ occur on $\Omega_T^\circ$ on the single fibre of $\ell_{12}$, and $|A_T\cap(U_{\le T_*}\cup\mathrm{Ov}_{m+1})|\le\binom nk$, which is below $\frac14|A_T|$ for $n$ large, while $\rho=r\ge1$. So $e_1\ge e_{\mathrm{sh}}+3$ cannot be relaxed in S3681, S3682 (at $\delta=1$), S3683 or S3684. S3680 survives at $e_1=e_{\mathrm{sh}}+2$: in E1, $m_1=2$ and $\ell_{12}\equiv0$; in E2, $m_1=1$ and $\ell_{12}\equiv1$ on $A_T$.

## 6. Invocation audit of S3346 and S3347 {#audit}

Neither card invokes any clause of S3341, S3342 or S3344. Their taint is the chain S3346 $\to$ S3345 $\to$ S3341 and S3347 $\to$ S3345 $\to$ S3341, S3344 (`uses` of S3345 lists S3340, S3341, S3344).

**S3346.** The Proof Summary, clause by clause. (1) Is the displayed identity plus $c_{l_j}(u_{l_j}-\zeta_ju_{l_1})\in\varpi^{-e_{\mathrm{sh}}}R$, which is the definition of the atom. (2) Is S2240(1) minus (1), then S2400(1) for $T'(x)$. (3) Is (2). (4) Is (1)-(3) at $m=2,3,4$; its parenthetical "holds automatically whenever $\Omega\cap Q\ne\emptyset$" is S2240(1) at one point of the atom, for every depth. S3345 is named only by the route, in a parenthetical on when the hypothesis holds, with $\min_je_j\ge e_{\mathrm{sh}}+3$; the card takes the congruence as a hypothesis and does not need it. So nothing depends on S3345 or on a depth floor, and a successor at $e_{\mathrm{sh}}+3$ would be a needless restriction. Recommended `uses`: [S2240, S2400].

**S3347.** The one citation "By `S3345`" is clause 1 of S3345, used at $x\in\Omega_{T(l_4)}^\circ\cap Q_{123}(\boldsymbol\zeta_{\mathrm{stem}})$ to get $\kappa_{123}+\zeta_4c_{l_4}\in\varpi^{-e_{\mathrm{sh}}}R$. That is S2240(1) divided by the unit $u_{l_1}(x)$. Clause 1 of S3345 itself reads nothing from S3340-S3344. The rest of the proof is ultrametric. The final clause (no pure 5-cell) is the same balance at the 5-cell. S3346 is not invoked. The hypothesis $e_3\ge e_{\mathrm{sh}}+2$ is never used, so there is no depth issue. Recommended `uses`: [S2240].
