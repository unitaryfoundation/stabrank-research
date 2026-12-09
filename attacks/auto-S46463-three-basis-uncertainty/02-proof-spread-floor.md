# Spread lists satisfy the Friedrichs floor (run 128; draft proof, to be carded)

NORM-BASED. Notation of [[S46460]]: for $\sigma\in\{X,Y,Z\}$, $|x\rangle_\sigma$ is the $\sigma$-eigenbasis; $K_r=\{x:|x|\le r\text{ or }|x|\ge n-r\}$; $H^\sigma_r=\mathrm{span}\{|x\rangle_\sigma:x\in K_r\}$; $U_r=H^X_r+H^Y_r+H^Z_r$. $\mu$ is as in [[S46461]], and $\mathcal B(s)=2^{12\sqrt{s\log_2(2s)}}$ ([[S2303]]).

**Definition.** For a stabilizer state $s$ and a basis $\sigma$, let $c_\sigma(s)=n-\ell_\sigma(s)$ be the codimension of its support in the $\sigma$-basis ($\ell_\sigma$ as in [[S46466]]). For a list $\mathcal L=(s_1,\dots,s_k)$ put $w_\sigma(\mathcal L)=\sum_j2^{c_\sigma(s_j)}$ and $w(\mathcal L)=\max_\sigma w_\sigma(\mathcal L)$.

**Theorem SF.** Let $0\le r<n/6$, $\epsilon=|K_r|2^{-n/2}<\frac12$, and let $V_2$ be spanned by a list $\mathcal L$ with $w(\mathcal L)\le w$. Put $\theta=|K_r|\,\mathcal B(w)\,2^{-n}$. Then every $g\in V_2$ satisfies
$$\|P_{U_r}g\|^2\ \le\ \frac{3\theta}{1-2\epsilon}\,\|g\|^2 .$$
If $3\theta<1-2\epsilon$, then $U_r\cap V_2=0$ and $\mu(U_r,V_2)\ge1-\frac{3\theta}{1-2\epsilon}$.

## Proof

**Step 1 (the three containers are nearly orthogonal).** For $\sigma\ne\tau$ and all $x,y$: $|\langle x|_\sigma|y\rangle_\tau|=2^{-n/2}$. The single-qubit overlaps between eigenvectors of two different Paulis all have modulus $2^{-1/2}$, and the bases are products. So $\|P_{H^\sigma_r}P_{H^\tau_r}\|\le\|P_{H^\sigma_r}P_{H^\tau_r}\|_F=\big(\sum_{x,y\in K_r}|\langle x|_\sigma|y\rangle_\tau|^2\big)^{1/2}=|K_r|2^{-n/2}=\epsilon$.

**Step 2 (frame bound).** Let $u=a_X+a_Y+a_Z\in U_r$ with $a_\sigma\in H^\sigma_r$. Then $|\langle a_\sigma,a_\tau\rangle|=|\langle P_{H^\sigma_r}a_\sigma,P_{H^\tau_r}a_\tau\rangle|\le\epsilon\|a_\sigma\|\|a_\tau\|$, so
$$\|u\|^2\ge\sum_\sigma\|a_\sigma\|^2-2\epsilon\sum_{\sigma<\tau}\|a_\sigma\|\|a_\tau\|\ge(1-2\epsilon)\sum_\sigma\|a_\sigma\|^2,$$
using $\sum_{\sigma<\tau}\|a_\sigma\|\|a_\tau\|\le\sum_\sigma\|a_\sigma\|^2$ for three terms. For any $g$, take $u\in U_r$ a unit vector with $\langle u,g\rangle=\|P_{U_r}g\|$. Then
$$\|P_{U_r}g\|=\Big|\sum_\sigma\langle a_\sigma,P_{H^\sigma_r}g\rangle\Big|\le\Big(\sum_\sigma\|a_\sigma\|^2\Big)^{1/2}\Big(\sum_\sigma\|P_{H^\sigma_r}g\|^2\Big)^{1/2}\le(1-2\epsilon)^{-1/2}\Big(\sum_\sigma\|P_{H^\sigma_r}g\|^2\Big)^{1/2}.$$

**Step 3 (one stabilizer state in one basis is $2^{c}$ phases).** Fix $\sigma$ and a stabilizer state $s$. The function $x\mapsto\langle x|_\sigma|s\rangle$ is the computational amplitude of $U_\sigma^\dagger s$, where $U_Z=I$, $U_X=H^{\otimes n}$ and $U_Y=(SH)^{\otimes n}$ (so that $U_\sigma|x\rangle=|x\rangle_\sigma$). $U_\sigma^\dagger s$ is a stabilizer state, so its amplitude is $\lambda\,i^{q(v)}\mathbf 1_P$ on a flat $P=y_0+V_P$ of codimension $c=c_\sigma(s)$. Here $q$ is a $\mathbb Z_4$-quadratic form in the coordinates $v$ of $P$ ([[S35820]], [[S0001]]). Choose a complement $W$ of $V_P$, and write each $z\in\mathbb F_2^n$ uniquely as $z=y_0+v+w$. Then $\phi(z)=i^{q(v)}$ is a full-support $\mathbb Z_4$-quadratic phase, because $v$ is an affine function of $z$ over $\mathbb F_2$. The class $i^{m\cdot z+2q(z)}$ is closed under affine substitution: for bits, $i^{a\oplus b}=i^{a+b}(-1)^{ab}$ and $i^{1\oplus a}=i\cdot i^{3a}$, so substituting XORs of coordinates and constants keeps the form, up to a constant factor. Also $\mathbf 1_P(z)=2^{-c}\sum_{a\in V_P^\perp}(-1)^{a\cdot(z+y_0)}$. So the amplitude equals $\lambda2^{-c}\sum_{a\in V_P^\perp}(-1)^{a\cdot y_0}\,\phi(z)(-1)^{a\cdot z}$: a combination of $2^c$ full-support $\mathbb Z_4$-quadratic phases, of the class of S2303(2). (This is the expansion in the refereed proof of [[S36820]], step (ii).)

**Step 4 (uncertainty).** Let $g=\sum_jc_js_j\in V_2$ and $G_\sigma(x)=\langle x|_\sigma|g\rangle$. By step 3, $G_\sigma$ is a combination of at most $w_\sigma(\mathcal L)\le w$ full-support $\mathbb Z_4$-quadratic phases. If $G_\sigma\ne0$, S2303(2) and the monotonicity of $\mathcal B$ give $\max_x|G_\sigma(x)|^2\le\mathcal B(w)\,2^{-n}\sum_x|G_\sigma(x)|^2=\mathcal B(w)2^{-n}\|g\|^2$. Hence $\|P_{H^\sigma_r}g\|^2=\sum_{x\in K_r}|G_\sigma(x)|^2\le\theta\|g\|^2$, and this holds trivially if $G_\sigma=0$.

**Step 5.** Steps 2 and 4 give $\|P_{U_r}g\|^2\le3\theta\|g\|^2/(1-2\epsilon)$. If this factor is $<1$, then no nonzero $g\in V_2$ lies in $U_r$. For unit $b\in V_2$, $\|P_{U_r^\perp}b\|^2=1-\|P_{U_r}b\|^2$, which gives the bound on $\mu$. $\square$

## Numbers at $r\le n/30$

$|K_r|\le2\cdot2^{h(1/30)n}$ with $h(1/30)<0.2109$. So $\epsilon\le2^{1-0.289n}<\frac14$ for $n\ge10$. If $12\sqrt{w\log_2(2w)}\le(0.789-\eta)n-4$, then $\theta\le2^{-3-\eta n}$ and $\mu(U_r,V_2)\ge1-2^{-\eta n}$. So FF holds, with any $\delta>0$, for every list of weight $w=o(n^2/\log n)$. That is $k(n)=o(n^2/\log n)$, the range of S46463, restricted to spread lists.

## Corollary (mixed LOWCAP for spread lists; via [[S46464]])

Take $J=\lfloor n/240\rfloor$ and $r=8J\le n/30$. Let $V_1$ be spanned by any number of stabilizer states of defect $\le J$, and $V_2$ by a list $\mathcal L$ of $k$ states with $12\sqrt{w(\mathcal L)\log_2(2w(\mathcal L))}\le(\beta-\eta)n$, where $\beta=\log_2(1/F)>0.2284$. Then $k\le w(\mathcal L)$, $\mathcal S(k)F^n\le2^{-\eta n}$, and $\mu\ge\frac12$. So, by S46464 and [[S46460]](2), $\mathrm{cap}_{V_1+V_2}\le4\big(\mathrm{cap}_{U_r}+2^{-\eta n}\big)=2^{-\Omega(n)}$.

*Proof of the corollary, with constants (checked in run 129).* Let $n\ge300$, $0<\eta<\beta$, $J=\lfloor n/240\rfloor$ and $r=8J$.
1. *The hypotheses of S46464 hold.* $J\le n/64$. $\rho=r/n\le\frac1{30}<1-F=\sin^2(\pi/8)>0.1464$. And $\epsilon_0=2\binom n{\le r}2^{-n/2}\le2^{1+0.2109n-0.5n}\le\frac18$.
2. *Hence* $\mathrm{cap}_{V_1+V_2}\le\big(2^4\cdot2^{-D(\rho\|1-F)n}+2\mathcal S(k)F^n\big)/\mu(U_r,V_2)$.
3. *The entropy term.* $D(\cdot\|p)$ is decreasing on $[0,p]$, so $D(\rho\|1-F)\ge D(\frac1{30}\|1-F)>0.10238$. (In nats: $\frac1{30}\ln\frac{1/30}{0.146447}+\frac{29}{30}\ln\frac{29/30}{0.853553}=-0.049336+0.120301=0.070965$; dividing by $\ln2$ gives $0.10238$.)
4. *The list term.* $k\le w(\mathcal L)$, since every $2^{c}\ge1$. So $\mathcal S(k)\le\mathcal S(w)\le2^{(\beta-\eta)n}$, and $\mathcal S(k)F^n\le2^{-\eta n}$.
5. *The gap.* $\mathcal B(w)\le2^{(\beta-\eta)n}\le2^{0.23n}$ and $|K_r|\le2^{1+0.2109n}$, so Theorem SF applies with $\theta\le2^{1-0.559n}$ and $\epsilon\le2^{1-0.289n}$. Hence $\mu\ge1-3\theta/(1-2\epsilon)\ge\frac12$ for $n\ge300$.
6. *Total.* $\mathrm{cap}_{V_1+V_2}\le2\big(2^4\cdot2^{-0.1023n}+2\cdot2^{-\eta n}\big)\le2^6\cdot2^{-\min(0.1023,\eta)n}$. $\square$

## What this does not cover

Lists containing states with large support codimension in some basis, for example $|0\rangle^{\otimes n/3}|{+}\rangle^{\otimes n/3}|{+i}\rangle^{\otimes n/3}$, where $c_\sigma=n/3$ in every basis. Such a state alone is far from $U_r$: on its support flat the $K_r$-points are a $2^{-\Omega(n)}$ fraction. The difficulty is combining such states when their supports differ.
