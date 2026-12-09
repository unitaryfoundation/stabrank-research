# Proof of S47581: container mass and Friedrichs floor for intermediate lists (run 144)

**Notation.**
- $K_r,H^\sigma_r,U_r,\epsilon_0$ are as in [[S46460]] ($0\le r<n/6$), with $\epsilon_0=2\binom n{\le r}2^{-n/2}=|K_r|2^{-n/2}$. $\mu$ is as in [[S46461]], $\Lambda$ as in [[S36660]].
- For a stabilizer state $s$ and $\sigma\in\{X,Y,Z\}$, $\ell_\sigma(s)$ is the dimension of its support in the $\sigma$-eigenbasis.
- Let $\mathcal L=(s_1,\dots,s_k)$ be stabilizer states with $\ell_\sigma(s_j)\ge m$ for all $j,\sigma$. Put $V=\mathrm{span}\,\mathcal L$ and
$$\theta_I=\frac{3\,|K_r|\,2^{\Lambda(k)+6-m}}{1-2\epsilon_0}.$$

**Theorem.** Assume $\epsilon_0<\frac12$. Every $a\in V$ has $\|P_{U_r}a\|^2\le\theta_I\|a\|^2$. If $\theta_I<1$, then $U_r\cap V=0$ and $\mu(U_r,V)\ge1-\theta_I$.

*Proof.*

**Step 1 (peaks in each basis).** Fix $\sigma$. Let $C_\sigma$ be the product of single-qubit Cliffords with $C_\sigma|x\rangle_\sigma=|x\rangle$. Then $C_\sigma s_j$ is a stabilizer state whose computational support is a flat of dimension $\ell_\sigma(s_j)\ge m$. Its amplitudes there are, up to a scalar, a phase function in the sense of [[S35820]]: the standard form $2^{-\ell/2}i^{q}(-1)^{\cdots}$ of a stabilizer state on its support.
- So for $a=\sum_j\alpha_js_j$, the function $g(x)=\langle x|_\sigma a\rangle=\langle x|C_\sigma a\rangle$ is a combination of $k$ stabilizer functions on flats of dimension at least $m$, and $\|g\|^2=\|a\|^2$.
- By S47580, $|\langle x|_\sigma a\rangle|^2<2^{\Lambda(k)+6-m}\|a\|^2$ for every $x$. Hence
$$\|P_{H^\sigma_r}a\|^2=\sum_{x\in K_r}|\langle x|_\sigma a\rangle|^2\le|K_r|\,2^{\Lambda(k)+6-m}\|a\|^2 .$$

**Step 2 (the three bases together).**
- For $\sigma\ne\tau$, $|\langle x|_\sigma|y\rangle_\tau|=2^{-n/2}$. So for $u\in H^\sigma_r$ and $u'\in H^\tau_r$,
$$|\langle u|u'\rangle|\le2^{-n/2}\|u\|_1\|u'\|_1\le|K_r|2^{-n/2}\|u\|\|u'\|=\epsilon_0\|u\|\|u'\| .$$
- Every $u\in U_r$ is $u=\sum_\sigma u_\sigma$ with $u_\sigma\in H^\sigma_r$, and $\|u\|^2\ge\sum_\sigma\|u_\sigma\|^2-2\epsilon_0\sum_{\sigma<\tau}\|u_\sigma\|\|u_\tau\|\ge(1-2\epsilon_0)\sum_\sigma\|u_\sigma\|^2$.
- Hence for $a\in V$,
$$|\langle u|a\rangle|\le\sum_\sigma\|u_\sigma\|\|P_{H^\sigma_r}a\|\le\Big(\sum_\sigma\|u_\sigma\|^2\Big)^{1/2}\Big(\sum_\sigma\|P_{H^\sigma_r}a\|^2\Big)^{1/2}\le\frac{\|u\|}{\sqrt{1-2\epsilon_0}}\Big(\sum_\sigma\|P_{H^\sigma_r}a\|^2\Big)^{1/2}.$$
- Taking $u=P_{U_r}a$ gives $\|P_{U_r}a\|^2\le\frac1{1-2\epsilon_0}\sum_\sigma\|P_{H^\sigma_r}a\|^2\le\theta_I\|a\|^2$.

**Step 3 (floor).** If $\theta_I<1$ and $a\in U_r\cap V$, then $\|a\|^2=\|P_{U_r}a\|^2\le\theta_I\|a\|^2$, so $a=0$. Then $V'=V\ominus(U_r\cap V)=V$, and $\|P_{U_r^\perp}a\|^2=\|a\|^2-\|P_{U_r}a\|^2\ge(1-\theta_I)\|a\|^2$. So $\mu(U_r,V)\ge1-\theta_I$ by the definition in [[S46461]]. $\square$

**Size.** Let $r\le n/30$, $k\le n^{2-\epsilon}$ and $m\ge\beta n$ with $\beta>h(1/30)$, where $h$ is the binary entropy.
- $|K_r|\le2^{h(1/30)n+1}<2^{0.2108n+1}$.
- $\Lambda(k)=k^{1/2+o(1)}\le n^{1-\epsilon/2+o(1)}=o(n)$.
- So $\theta_I=2^{-(\beta-h(1/30))n+o(n)}\to0$, and $\mu(U_r,V)\ge1-o(1)\ge2^{-\delta n}$ for every $\delta>0$.

Example: a product of single-qubit stabilizer states with $a_X,a_Y,a_Z$ qubits in the $X$-, $Y$- and $Z$-eigenbases has $\ell_\sigma=n-a_\sigma$. So $|0\rangle^{n/3}|{+}\rangle^{n/3}|{+i}\rangle^{n/3}$, and every product with $a_\sigma\le(1-\beta)n$ for all $\sigma$ (any placement of the qubits), qualifies with $m=2n/3$, resp. $m=\beta n$.

NORM-BASED.
