## Proof of S47780: Friedrichs floor for well-conditioned lists and frames (run 152)

**Notation.**
- $K_r,H^\sigma_r,U_r,\epsilon_0=|K_r|2^{-n/2}$ are as in [[S46460]] ($0\le r<n/6$), and $\mu$ is as in [[S46461]].
- For a stabilizer state $s$ and $\sigma\in\{X,Y,Z\}$, $A_\sigma(s)$ is its support in the $\sigma$-eigenbasis, a flat of dimension $\ell_\sigma(s)$, as in [[S47620]].
- For a list $\mathcal U=(u_1,\dots,u_N)$ of unit stabilizer states, $G(\mathcal U)$ is its Gram matrix and $\lambda(\mathcal U)=\lambda_{\min}(G(\mathcal U))$.
- Put
$$w_\sigma(u)=|K_r\cap A_\sigma(u)|\,2^{-\ell_\sigma(u)},\qquad\theta_C(\mathcal U)=\frac{\sum_\sigma\sum_{i=1}^Nw_\sigma(u_i)}{\lambda(\mathcal U)\,(1-2\epsilon_0)} .$$
- $w_\sigma(u)$ is the fraction of the $\sigma$-support of $u$ that lies in $K_r$, so $w_\sigma(u)\le1$.

**Theorem.** Assume $\epsilon_0<\frac12$ and $\lambda(\mathcal U)>0$. Then every $a\in\mathrm{span}\,\mathcal U$ has $\|P_{U_r}a\|^2\le\theta_C(\mathcal U)\|a\|^2$. Consequently, if $V\subseteq\mathrm{span}\,\mathcal U$ and $\theta_C(\mathcal U)<1$, then $U_r\cap V=0$ and $\mu(U_r,V)\ge1-\theta_C(\mathcal U)$.

*Proof.*

**Step 1 (coefficients).** As $\lambda(\mathcal U)>0$, the $u_i$ are independent, and $a=\sum_i\beta_iu_i$ for a unique $\beta$. Then $\|a\|^2=\beta^*G\beta\ge\lambda\|\beta\|^2$, so $\|\beta\|^2\le\|a\|^2/\lambda$.

**Step 2 (one basis, pointwise Cauchy–Schwarz).** Fix $\sigma$ and put $g(x)=\langle x|_\sigma a\rangle$.
- A unit stabilizer state has amplitudes of modulus $2^{-\ell/2}$ on its support and $0$ off it. So $|\langle x|_\sigma u_i\rangle|=2^{-\ell_\sigma(u_i)/2}\mathbf 1[x\in A_\sigma(u_i)]$.
- For $x\in K_r$, Cauchy–Schwarz over the $i$ with $x\in A_\sigma(u_i)$ gives
$$|g(x)|^2\le\Big(\sum_{i:x\in A_\sigma(u_i)}|\beta_i|^2\Big)\Big(\sum_{i:x\in A_\sigma(u_i)}2^{-\ell_\sigma(u_i)}\Big)\le\|\beta\|^2\sum_{i:x\in A_\sigma(u_i)}2^{-\ell_\sigma(u_i)} .$$
- Summing over $x\in K_r$ and exchanging the sums:
$$\|P_{H^\sigma_r}a\|^2=\sum_{x\in K_r}|g(x)|^2\le\|\beta\|^2\sum_i|K_r\cap A_\sigma(u_i)|\,2^{-\ell_\sigma(u_i)}=\|\beta\|^2\sum_iw_\sigma(u_i).$$

**Step 3 (three bases, floor).** Step 2 of the proof of [[S47581]] gives $\|P_{U_r}a\|^2\le\frac1{1-2\epsilon_0}\sum_\sigma\|P_{H^\sigma_r}a\|^2$ (mutual unbiasedness). With Steps 1-2 this is at most $\theta_C(\mathcal U)\|a\|^2$. For $V\subseteq\mathrm{span}\,\mathcal U$ and $\theta_C<1$: an $a\in U_r\cap V$ has $\|a\|^2\le\theta_C\|a\|^2$, so $a=0$. Then $V'=V$, and $\|P_{U_r^\perp}a\|^2\ge(1-\theta_C)\|a\|^2$ on $V$, which is $\mu(U_r,V)\ge1-\theta_C$ by [[S46461]]. $\square$

**Size.** Let $f_r(\ell)=\ell\,(1-h(r/\ell))$ for $\ell\ge2r$, with $h$ the binary entropy.
- $f_r$ is nondecreasing on $[2r,\infty)$: with $p=r/\ell$, $\frac{d}{d\ell}\big(\ell h(r/\ell)\big)=h(p)-ph'(p)=-\log_2(1-p)$, so $f_r'(\ell)=1+\log_2(1-p)\ge0$ for $p\le\frac12$. Also $f_r(2r)=0$.
- By the Lemma in the proof of [[S47620]], $|K_r\cap A|\le2V(\ell,r)$ for a flat $A$ of dimension $\ell$. For $\ell\ge2r$, $V(\ell,r)\le2^{\ell h(r/\ell)}$. Hence $w_\sigma(u)\le2\cdot2^{-f_r(\ell_\sigma(u))}$.
- So if every $\ell_\sigma(u_i)\ge L_*\ge2r$, then
$$\theta_C(\mathcal U)\le\frac{6N\,2^{-f_r(L_*)}}{\lambda(\mathcal U)(1-2\epsilon_0)} .$$
- *Example.* At $r=n/30$ and $L_*=n/10$: $f_r(L_*)=0.1n\,(1-h(1/3))=0.00817n$. So $\theta_C\le2^{-\gamma n}$ when $N/\lambda\le2^{(0.0081-\gamma)n}$ and $n$ is large. The support dimensions may take any values in $[n/10,n]$, densely: no windows or gaps are needed, and $N$ may be as large as $2^{cn}$.
- *General threshold.* For any $c>0$, $f_r((2+c)r)=(2+c)r\,(1-h(\frac1{2+c}))>0$. So when $r=\rho n$, dimensions $\ge(2+c)r$ give $w_\sigma\le2^{1-\kappa n}$ with $\kappa=\kappa(c,\rho)>0$, and the floor holds whenever $N/\lambda\le2^{(\kappa-\gamma)n}$.

**Remarks.**
1. *No peak bound and no limit on $k$.* Unlike [[S47581]], [[S47620]] and [[S47660]], nothing here uses [[S2303]], and $N$ enters only through $\log_2N$. The price is $\lambda(\mathcal U)$.
2. *Frames.* With $\mathcal U$ a well-conditioned stabilizer frame for $V$ in the sense of [[S43742]] ($|\mathcal U|\le At^C$, $\lambda\ge A^{-1}t^{-C}$) or of [[S44101]] (quasi-polynomial), $N/\lambda$ is $2^{O(\log^a t)}=2^{o(n)}$ for $t\le2^{n^{1/a-\epsilon}}$. So FF holds for $V$ as soon as the frame states all have $\sigma$-support dimension at least $(2+c)r$. The frame conjectures do not control the support dimensions of the frame states; that is the missing piece (see the Log).
3. *Not covered.* Ill-conditioned lists without such a frame, and support dimensions below $2r$, where $w_\sigma$ can be close to 1.

Not NORM-BASED in the sense of [[S2303]]; it is a direct coefficient bound (NORM-BASED: Gram eigenvalue).
