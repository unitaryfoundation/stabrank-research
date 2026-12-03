# 01 Exponent barrier: closed ill-conditioned lists force large IN-SPAN and IN-FID exponents

**Setting.** A list $L=(\phi_1,\dots,\phi_k)$ of unit stabilizer states is *closed* (S43820, S44220) if every stabilizer state in its span $W$ is a scalar multiple of some $\phi_i$. Let $\Phi$ be the matrix with columns $\phi_i$, $G=\Phi^*\Phi$ the Gram matrix, and for $u\in\mathbb C^k$ with $|u_i|=1$ put $R(u)=u^*G^{-1}u$.

**Lemma 1 (closed lists).** Let $L$ be linearly independent and closed. Then:
- (a) every basis of $W$ made of unit stabilizer states lying in $W$ is $(\omega_i\phi_{\pi(i)})$ for a permutation $\pi$ and unimodular $\omega_i$, so its Gram matrix has the same eigenvalues as $G$;
- (b) for every $u$ with $|u_i|=1$, the unit vector $v=\Phi G^{-1}u/\sqrt{R(u)}$ lies in $W$ and has $|\langle s|v\rangle|^2\le1/R(u)$ for every unit stabilizer state $s$ in $W$, with equality for $s=\phi_i$.

*Proof.*
- (a) A basis has $k=\dim W$ elements. Each is a scalar multiple of some $\phi_i$ by closedness, and two of them cannot be multiples of the same $\phi_i$. The Gram matrix of $(\omega_i\phi_{\pi(i)})$ is $D^*P^TGPD$ with $P$ a permutation matrix and $D$ a unitary diagonal, which is unitarily similar to $G$.
- (b) $\|\Phi G^{-1}u\|^2=u^*G^{-1}GG^{-1}u=R(u)$, so $v$ is a unit vector. Moreover $\langle\phi_i|v\rangle=(\Phi^*\Phi G^{-1}u)_i/\sqrt{R(u)}=u_i/\sqrt{R(u)}$, of modulus $R(u)^{-1/2}$. A unit stabilizer state in $W$ is $\omega\phi_i$ by closedness. $\square$

**Lemma 2 (tensor powers).** By S44220(2), $L^{\otimes m}$ is linearly independent and closed, with Gram matrix $G^{\otimes m}$. So $\lambda_{\min}(G^{\otimes m})=\lambda_{\min}(G)^m$ and, for $u^{\otimes m}$, $R(u^{\otimes m})=(u^*G^{-1}u)^m=R(u)^m$, since $(G^{\otimes m})^{-1}=(G^{-1})^{\otimes m}$.

**Theorem.** Let $L$ be a linearly independent closed list of $k\ge2$ unit stabilizer states with $\lambda=\lambda_{\min}(G)$, and let $|u_i|=1$.
1. If IN-SPAN (S43822) holds with constants $(A,C)$, then $C\ge\log(1/\lambda)/\log k$.
2. If IN-FID (S44540) holds with constants $(A,C)$, then $C\ge\log R(u)/\log k$. Hence also $C\ge\log(\|a\|_1^2/a^*Ga)/\log k$ for every nonzero $a\in\mathbb C^k$. To see this, take $u_i=a_i/|a_i|$ (and $u_i=1$ where $a_i=0$). Then $u^*a=\|a\|_1$, and Cauchy–Schwarz for the inner product $\langle x,y\rangle_G=x^*Gy$, applied to $G^{-1}u$ and $a$, gives $\|a\|_1^2=|u^*a|^2\le(u^*G^{-1}u)(a^*Ga)$.

*Proof.* Apply the hypothesis to $W_m=\mathrm{span}\,L^{\otimes m}$, a span of $k^m$ stabilizer states.
1. By Lemma 1(a) for $L^{\otimes m}$, every in-span stabilizer basis has least eigenvalue $\lambda^m$. So $\lambda^m\ge A^{-1}k^{-Cm}$, that is $C\ge\log(1/\lambda)/\log k-\log A/(m\log k)$. Let $m\to\infty$.
2. By Lemma 1(b) for $L^{\otimes m}$ and $u^{\otimes m}$, some unit $v\in W_m$ has in-span fidelity $R(u)^{-m}$. So $R(u)^{-m}\ge A^{-1}k^{-Cm}$. Let $m\to\infty$. $\square$

**The witness** (`witness-k15.txt`, checked by `verify_witness.py`; log below). It is a closed linearly independent list of $k=15$ stabilizer states on $n=4$ qubits.
- Closedness is exhaustive: all 36720 four-qubit stabilizer states are generated, and the only ones at distance $<10^{-8}$ from $W$ are the 15 list states (residual $6\times10^{-16}$). The next nearest is at distance $0.0062$.
- $\lambda_{\min}(G)=0.000995250$, so $\log_{15}(1/\lambda)=2.5526$.
- The vector $a$ printed in `verify-k15.log` (six decimals) has $\|a\|_1^2/a^*Ga=11773.57$, so $\log_{15}$ of it is $3.4614$. The search found it as $a=G^{-1}u$ by coordinate ascent of $u^*G^{-1}u$ over phases.

**Corollary.** IN-SPAN needs $C\ge2.55$, and IN-FID needs $C\ge3.46$. This improves the bound $C\ge1$ of S44220(5) for both.
- Through S43823, IN-SPAN with $C$ gives rank-extent of degree $C+1\ge3.55$.
- Through S44541(2), IN-FID with $C$ gives degree $C\ge3.46$.
- Neither route can therefore give rank-extent of degree 3 (EXT_3, S43110), which reaches S43105 through FID_3 (S43106, S43107). Polynomial rank-extent (S42120) and degree 16 (S42122) are untouched.
- The bound concerns in-span decompositions only. The global extent of $v$ may be smaller, using stabilizer states outside $W$.

**NORM-BASED.** The step from the hypotheses to $C$ is a Gram and fidelity argument.

**Numerics.** The floating-point margins are 12 orders of magnitude: in-span residuals $\le10^{-15}$ against the next distance $6\times10^{-3}$, and $\lambda$ is computed from a $15\times15$ Hermitian matrix with entries of size at most 1.
