# Three-ball form of FF, and lists concentrated in one basis (run 130; draft)

NORM-BASED. Notation of [[S46460]]: $K_r$, $H^\sigma_r$ for $\sigma\in\{X,Y,Z\}$, $U_r=\sum_\sigma H^\sigma_r$. $\mu$ is as in [[S46461]], and $\mathcal B(s)=2^{12\sqrt{s\log_2(2s)}}$ ([[S2303]]). Write $P_\sigma=P_{H^\sigma_r}$, $\epsilon=|K_r|2^{-n/2}$, $\Sigma(g)=\sum_\sigma\|P_\sigma g\|^2$. For a stabilizer state $s$, $\ell_\sigma(s)$ is the dimension of its support in the $\sigma$-basis and $c_\sigma=n-\ell_\sigma$.

## Lemma A (three-ball form). If $\epsilon<\frac12$, then $(1-2\epsilon)\|P_{U_r}g\|^2\le\Sigma(g)\le(1+2\epsilon)\|P_{U_r}g\|^2$ for every $g$.

*Proof.* For $\sigma\ne\tau$, the bases are mutually unbiased product bases, so $|\langle x|_\sigma|y\rangle_\tau|=2^{-n/2}$ and $\|P_\sigma P_\tau\|\le\|P_\sigma P_\tau\|_F=|K_r|2^{-n/2}=\epsilon$. So $|\langle b_\sigma,b_\tau\rangle|\le\epsilon\|b_\sigma\|\|b_\tau\|$ for $b_\sigma\in H^\sigma_r$, $b_\tau\in H^\tau_r$, and for three terms
$$(1-2\epsilon)\textstyle\sum\|b_\sigma\|^2\le\|\sum b_\sigma\|^2\le(1+2\epsilon)\sum\|b_\sigma\|^2,\qquad(*)$$
using $\sum_{\sigma<\tau}\|b_\sigma\|\|b_\tau\|\le\sum_\sigma\|b_\sigma\|^2$.

*Lower bound.* Take a unit $u\in U_r$ with $\langle u,g\rangle=\|P_{U_r}g\|$ and write $u=\sum a_\sigma$, $a_\sigma\in H^\sigma_r$. By $(*)$, $\sum\|a_\sigma\|^2\le(1-2\epsilon)^{-1}$. So $\|P_{U_r}g\|=\sum_\sigma\langle a_\sigma,P_\sigma g\rangle\le(1-2\epsilon)^{-1/2}\Sigma(g)^{1/2}$.

*Upper bound.* Put $u=P_{U_r}g$ and $b_\sigma=P_\sigma u=P_\sigma g$, using $H^\sigma_r\subseteq U_r$. Then $\Sigma(g)=\sum\|b_\sigma\|^2=\langle u,\sum b_\sigma\rangle\le\|u\|(1+2\epsilon)^{1/2}\Sigma(g)^{1/2}$ by $(*)$. Square and divide. $\square$

So for unit $g$: $1-\frac{\Sigma(g)}{1-2\epsilon}\le\|P_{U_r^\perp}g\|^2\le1-\frac{\Sigma(g)}{1+2\epsilon}$. FF is therefore an uncertainty principle for three mutually unbiased bases restricted to Hamming balls, up to an additive $O(\epsilon)$.

## Lemma B (one basis, sup norm). Let $g$ lie in the span of stabilizer states $s_1,\dots,s_k$ and put $w_\sigma=\sum_j2^{c_\sigma(s_j)}$. Then $\|P_\sigma g\|^2\le|K_r|\mathcal B(w_\sigma)2^{-n}\|g\|^2$.

*Proof.* As in steps 3-4 of the draft in PR 216, rewritten here. Let $U_Z=I$, $U_X=H^{\otimes n}$, $U_Y=(SH)^{\otimes n}$, so that $U_\sigma|x\rangle=|x\rangle_\sigma$. Then $x\mapsto\langle x|_\sigma|s_j\rangle$ is the computational amplitude of the stabilizer state $U_\sigma^\dagger s_j$: $\lambda i^{q(v)}\mathbf 1_P$ on a flat $P=y_0+V_P$ of codimension $c=c_\sigma(s_j)$ ([[S35820]], [[S0001]]). Extend $i^{q(v)}$ off $P$ through a complement of $V_P$. This gives a full-support phase $\phi$ of the form $i^{m\cdot z+2q'(z)}$, a class closed under affine substitution. Expand $\mathbf 1_P=2^{-c}\sum_{a\in V_P^\perp}(-1)^{a\cdot(z+y_0)}$. Then $s_j$ is a combination of $2^c$ full-support $\mathbb Z_4$-quadratic phases. This is the expansion in the refereed proof of [[S36820]], step (ii). So $G_\sigma(x)=\langle x|_\sigma|g\rangle$ is a combination of at most $w_\sigma$ such phases. By S2303(2) and the monotonicity of $\mathcal B$, $\max_x|G_\sigma(x)|^2\le\mathcal B(w_\sigma)2^{-n}\|g\|^2$. Summing over the $|K_r|$ points of $K_r$ gives the claim. $\square$

## Theorem C (lists concentrated in $Z$). Let $0\le r<n/6$ with $\epsilon<\frac12$. Let $V_2$ be spanned by stabilizer states $s_1,\dots,s_k$ with $\sum_j\ell_Z(s_j)\le\delta n$, and put $w=\sum_j2^{\ell_Z(s_j)}$ and $\theta=|K_r|\mathcal B(w)2^{-n}$. If $2^{-\delta n}>2\theta+2\epsilon$, then $U_r\cap V_2=H^Z_r\cap V_2$ and
$$\mu(U_r,V_2)\ \ge\ 2^{-\delta n}-2\theta-2\epsilon .$$

*Proof.* By uncertainty, $\ell_X(s)+\ell_Z(s)\ge n$ ([[S46462]], proof Lemma 3.2). So $c_X(s)\le\ell_Z(s)$, and likewise $c_Y(s)\le\ell_Z(s)$. Hence $w_X,w_Y\le w$, and Lemma B gives $\|P_Xg\|^2,\|P_Yg\|^2\le\theta\|g\|^2$ on $V_2$.

Let $I=H^Z_r\cap V_2$ and let $g\in V_2\ominus I$ be a unit vector. By [[S46466]](2), $\mu(H^Z_r,V_2)\ge2^{-\delta n}$: choose the basis of $V_2/I$ among the $s_j$, so the sum in the exponent is at most $\sum_j\ell_Z(s_j)$. So $\|P_Zg\|^2\le1-2^{-\delta n}$ and $\Sigma(g)\le1-2^{-\delta n}+2\theta$. By Lemma A,
$$\|P_{U_r^\perp}g\|^2\ \ge\ 1-\frac{1-2^{-\delta n}+2\theta}{1-2\epsilon}\ =\ \frac{2^{-\delta n}-2\theta-2\epsilon}{1-2\epsilon}\ \ge\ 2^{-\delta n}-2\theta-2\epsilon\ >0.$$
So no nonzero element of $V_2\ominus I$ lies in $U_r$. If $v\in U_r\cap V_2$, write $v=i+g'$ with $i\in I\subseteq U_r$ and $g'\in V_2\ominus I$. Then $g'=v-i\in U_r$, so $g'=0$. Hence $U_r\cap V_2=I$, and the bound above is the bound on $\mu$. $\square$

## Numbers, and the corollary through [[S46464]]

At $r\le n/30$: $|K_r|=2\binom n{\le r}\le2^{1+h(1/30)n}$ with $h(1/30)<0.2109$. So $\epsilon\le2^{1-0.289n}$ (this $\epsilon$ is the $\epsilon_0$ of [[S46460]]), and $\theta\le2^{1-0.289n}$ once $\mathcal B(w)\le2^{0.5n}$. Hence $2\theta+2\epsilon\le2^{3-0.289n}$. For $\delta<0.1023$ and $n\ge22$, $3-0.289n\le-0.1023n-1$, so $\mu\ge2^{-\delta n}-2^{3-0.289n}\ge2^{-\delta n-1}$.

*Corollary D (mixed LOWCAP, $Z$-concentrated tail).* Let $n\ge300$, $0<\delta<0.1023$, $\eta>0$, $J=\lfloor n/240\rfloor$, $r=8J$. Let $V_1$ be spanned by any number of stabilizer states of defect $\le J$, and $V_2$ as in Theorem C with $12\sqrt{w\log_2(2w)}\le(\beta-\delta-\eta)n$. Then $\mathrm{cap}_{V_1+V_2}\le2^6\cdot2^{-\min(0.1023-\delta,\,\eta)n}$.

*Proof.* The hypotheses of S46464 at these $J$, $r$, $n$ hold as in the PR 216 check: $\rho\le\frac1{30}<1-F$, $\epsilon_0\le\frac18$, and $D(\frac1{30}\|1-F)>0.1023$. Here $\mathcal S$ of S46464 is the same function as $\mathcal B$. We have $k\le w$, so $\mathcal S(k)\le\mathcal B(w)\le2^{(\beta-\delta-\eta)n}\le2^{0.5n}$, and the numbers above give $\mu\ge2^{-\delta n-1}$. So by S46464, $\mathrm{cap}\le2^{\delta n+1}\big(2^4\cdot2^{-0.1023n}+2\cdot2^{-(\delta+\eta)n}\big)\le2^5\cdot2^{-(0.1023-\delta)n}+2^2\cdot2^{-\eta n}$. $\square$

Compared with [[S46466]](3), $V_1$ is now any near-symmetric span, not one inside $H^Z_r$. By symmetry the same holds with $Z$ replaced by $X$ or $Y$. Lists mixing concentration bases are open (method step 3).
