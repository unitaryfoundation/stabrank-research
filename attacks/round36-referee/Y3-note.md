# Y3 note: proofs not already in a repository file

Round 36, second step, group Y3. Ids S4190-S4196. Notation as in `ledger/cards/S0100-*.md`, `S2100-*.md`: $\varpi=1+i$, $v=v_\varpi$, $R=\mathbb Z[i]_{(\varpi)}$.

## N1. Two-term sums with $0/1$ values (S4190, Regime II of S4191) {#n1}

Let $C\ne\emptyset$, $\tau_1,\tau_2:C\to\mu_4$, $b_1,b_2\in K$, $t=b_1\tau_1+b_2\tau_2\in\{0,1\}^C$, $\omega=\tau_2/\tau_1$, $u(\zeta):=b_1+b_2\zeta$.

*Pointwise.* $t(x)=u(\omega(x))\tau_1(x)$. So $u(\omega(x))\in\{0\}\cup\mu_4$ for every $x$. If $u(\omega(x))\ne0$ then $t(x)=1$ and $\tau_1(x)=u(\omega(x))^{-1}$. If $u(\omega(x))=0$ then $t(x)=0$ and $\omega(x)=-b_1/b_2$ when $b_2\ne0$. Item 1 of S4190 is this with $\omega\equiv\omega_0$.

*Valuations.* Let $b_1,b_2\ne0$ and $\omega_1\ne\omega_2$ be values of $\omega$, $u_r=u(\omega_r)$, $w=\omega_2/\omega_1$. Then $u_1\ne u_2$ since $b_2\ne0$, and
$$b_2=\frac{u_1-u_2}{\omega_1-\omega_2},\qquad b_1=\frac{\omega_1u_2-\omega_2u_1}{\omega_1-\omega_2}.$$
Both $u_r$ lie in $\{0\}\cup\mu_4$, and at most one is $0$.

| $w$ | $u_1,u_2$ | $(v(b_1),v(b_2))$ |
|---|---|---|
| $-1$ | one is $0$ | $(-2,-2)$ |
| $-1$ | $u_2=-u_1$ | excluded, $b_1=0$ |
| $-1$ | $u_2=\pm iu_1$ | $(-1,-1)$ |
| $\pm i$ | one is $0$ | $(-1,-1)$ |
| $\pm i$ | $u_2=-u_1$ | $(0,1)$ |
| $\pm i$ | $u_2=wu_1$ | excluded, $b_1=0$ |
| $\pm i$ | $u_2=-wu_1$ | $(1,0)$ |

For the last row: $b_1=u_1(u_2/u_1-w)/(1-w)=-2wu_1/(1-w)$ has valuation $1$, and $v(b_2)=v(1-u_2/u_1)-1=0$.

*Normal forms.* In each row $b_1,b_2$ lie in $\mu_4$ times a power of $\varpi$ (use $\frac12\in\mu_4\varpi^{-2}$, $\frac{1\pm i}2\in\mu_4\varpi^{-1}$, $1+w\in\mu_4\varpi$). Replacing $\tau_l$ by $\kappa_l\tau_l$ and $b_l$ by $\kappa_l^{-1}b_l$ with $\kappa_l\in\mu_4$, and swapping for $(1,0)$:

- $(-2,-2)$ becomes $(\frac12,\frac12)$. Then $\frac12(\tau_1+\tau_2)\in\{0,1\}$ forces $(\tau_1,\tau_2)=(1,1)$ where $t=1$, and $\tau_2=-\tau_1$ where $t=0$. Non-constant $\omega$ gives both.
- $(-1,-1)$ becomes $(\frac{1-i}2,\frac{1+i}2)=(\varpi^{-1},i\varpi^{-1})$. Then $u(1)=1$, $u(-1)=-i$, $u(i)=0$, $u(-i)=1-i\notin\{0\}\cup\mu_4$. So $\omega\ne-i$, and the pointwise step gives $(1,1)$ at $\omega=1$, $(i,-i)$ at $\omega=-1$, $t=0$ at $\omega=i$.
- $(0,1)$ becomes $(1,\varpi)$. Then $u(1)=2+i$, $u(-i)=2-i$ are excluded, $u(-1)=-i$, $u(i)=i$. So $\omega$ takes exactly the values $-1,i$, $t\equiv1$, and $(\tau_1,\tau_2)=(i,-i)$, $(-i,1)$ respectively.

*Local exponent.* Non-constant $\omega$ makes $\tau_1,\tau_2$ independent on $C$, so the coefficients of $t$ are unique and $\epsilon=\max(0,-\min_lv(b_l))$: this is $2,1,0$.

*Real case.* $\omega$ takes $\pm1$, $u(\pm1)=b_1\pm b_2$ are real, so in $\{0,\pm1\}$. Non-zero $b_1,b_2$ force one to be $0$ and the other $\pm1$, so $|b_1|=|b_2|=\frac12$.

*Application to Regime II.* $t=\tilde c\tau_j+c_k\tau_k$ on $\Omega_T$ with $\tau_k/\tau_j$ non-constant is this setting with $(b_1,b_2)=(\tilde c,c_k)$. If $\tilde c=0\ne c_k$ then $t$ is nowhere $0$ on $\Omega_T$, so $t\equiv1$, $\tau_k\equiv c_k^{-1}$, $c_k\in\mu_4$. If $c_k=0$ then $\tilde c\tau_j=t$ and $\tilde c\in\{0\}\cup\mu_4$.

This is N38's third family and N29's list of valuations. The two referees agree: N38 gives the normal form and phases, N29 gives the valuations and the degenerate cases $\tilde c=0$, $c_k=0$. $\square$

## N2. Normal form of a full-support functional under $\mathrm{AGL}_k(\mathbb F_2)\times\mu_4$ (S4193) {#n2}

Let $\varphi(y)=\lambda i^{\ell(y)}(-1)^{q(y)}$ with $\ell$ linear, $q$ quadratic, $q(0)=0$, $\Omega$ the polar form of $q$. From $i^{a\oplus b}=i^ai^b(-1)^{ab}$,
$$\varphi(y+c)=\lambda i^{\ell(c)}(-1)^{q(c)}\;i^{\ell(y)}(-1)^{q(y)+\Omega(y,c)+\ell(c)\ell(y)}.\tag{T}$$
So a translation keeps $\ell$ and $\Omega$, and adds $\Omega(\cdot,c)+\ell(c)\ell$ to $q$.

*A block with $\ell=0$.* On a space $H$ with $\ell|_H=0$ write $H=P\perp\mathrm{rad}(\Omega|_H)$ with $P$ symplectic. On $P$, $q$ is $\sum_mx_my_m$ plus a linear form $L$, and $\Omega(\cdot,c)$ with $c\in P$ is any linear form on $P$, so (T) removes $L$. On the radical $q$ is additive, so it is $0$ or a coordinate. This gives $\varphi_{\rm CZ}^{\otimes r}\otimes(1,-1)^{\otimes\epsilon}\otimes(1,1)^{\otimes s}$.

*$\ell=0$.* Take $H=\mathbb F_2^k$.

*$\ell\ne0$, $\mathrm{rad}(\Omega)\not\subseteq\ker\ell$.* Take $e\in\mathrm{rad}(\Omega)$, $\ell(e)=1$. Then $\mathbb F_2^k=\langle e\rangle\perp\ker\ell$ and $\varphi/\lambda=(1,i(-1)^{q(e)})\otimes(-1)^{q|_{\ker\ell}}$. Apply the block step to $H=\ker\ell$ with $c\in H$; by (T) this leaves the first factor alone.

*$\ell\ne0$, $\mathrm{rad}(\Omega)\subseteq\ker\ell$.* Then $\ell=\Omega(\cdot,f)$ for some $f$, $\ell(f)=0$, $f\ne0$. Choose $e$ with $\ell(e)=1$, so $\Omega(e,f)=1$, and $P=\langle e,f\rangle$, $P^\perp\subseteq\ker\ell$. On $ae+bf$: $\ell=a$, $q=ab+\alpha a+\beta b$. By (T) translation by $f$ adds $a$ to $q$, and translation by $e$ adds $a+b$; neither touches $P^\perp$. So $\alpha=\beta=0$ is reached, which is $i^a(-1)^{ab}=(1,1,i,-i)$. Apply the block step to $P^\perp$.

The unit changes by (T), hence $\lambda'$. Translations are needed: $(1,-1,-1,-1)$ is fixed by $\mathrm{GL}_2$ and is $-\varphi_{\rm CZ}$ translated by $(1,1)$ (N41). $\square$

Odd $k$, $\mathrm{GL}_k$ only: $\Omega$ alternating on odd dimension has $0\ne e\in\mathrm{rad}(\Omega)$. If some such $e$ has $\ell(e)=1$, split along $\ker\ell$. Otherwise $\ell(e)=0$; split along any complement $D$ of $e$: $\varphi=\varphi|_D\otimes(1,(-1)^{q(e)})$.

## N3. Small steps for users {#n3}

*S2507, last bound.* $c_{i_m}\in R$ and $c_{k_m}\in R$ are the proof. If $e_{j_m}\ge1$, then $T_m$ is a realised 3-cell with top depth $\ge1$ and a single top piece, against S2500. So $c_{j_m}\in R$, and the sealed $-v(c_{j_m})\le2$ holds. S3815 is not needed.

*S4196, exponent at $\mu=4$.* S2102(b), first sentence, gives $V'$ with $\varpi^{e_\mu(\mathrm{span}W,W)}t\in L_S(V')$. For $|T|\le4$: $\epsilon_T(V)\le s(\rho_T)\le s(4)=5$ on non-flat cells and $a_{\max}(V_T)\le s(4)=5$ on flat cells, by S2100(ii). So $e_4\le5$, and S0620 with S1620's arithmetic at $e=5$ gives the display, with $\lceil\frac k2\cdot8\rceil=4k$ and $\frac{5+5}2=5$.

*S2106 at $\mu_0=4$.* Its sealed $L$ has $\frac{\bar e(4)+5}2=\frac92$. Let $L'$ be the same with $5$. S4196 gives $L'\le M+|H_4|+4\sum_{j\le4}\binom Mj$, and $|H_4|\le L/2$. For fixed $k$, $L'/L\to1$. Also $M+4\sum_{j\le4}\binom Mj\le\frac54(M+1)^4$. So $(M+1)^4\ge(\frac25-o(1))L\ge\frac1{10}L$ for large $n$, which is the sealed first inequality; the second is unchanged. For $\mu_0\ne4$ the card's proof applies verbatim.

*S4192, end bound for $k>\lceil\log_2|T|\rceil$.* Fix $l_0$, and let $\alpha_l\ne0$ ($l\ne l_0$) be the linear parts of $\tau_l/\tau_{l_0}$ on $F$. With $d=\lceil\log_2|T|\rceil<k$, a random $d$-dimensional $U\le\mathrm{dir}(F)$ kills some $\alpha_l$ with expected count at most $(|T|-1)2^{-d}<1$. Take a coset of $U$ in $F$ avoiding $x_*$. Summing $\overline{\tau_{l_0}}y$ over it gives $2^dc_{l_0}\in R$ (S0423).
