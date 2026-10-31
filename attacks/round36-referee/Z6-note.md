# Z6 note: the cut-out behind S4132

Round 36, agent Z6. This note carries the one proof not already in a repository file: the cut-out and the containment of S4132, stated for an explicit $Z_T^{\mathrm{mod}}$. S2744 defines $Z_T^{\mathrm{mod}}$ only in its route, and the route's $\delta=1$ case rests on the second bullet of S2401(4), which is false as sealed (N01). The argument below does not use that bullet, or S2401 at all.

## Setting

As in S4132: $c_{l_j}=\varpi^{-e_j}u_j$ with $u_j\in R^\times$, $e_1=e_2$, and for $|T|=3$ put $\delta:=e_1-e_3\ge1$. Put $\omega_{1j}:=\bar\tau_{l_1}\tau_{l_j}$ on $\mathcal Q_0(A_T)$ and
$$Z_T^{\mathrm{mod}}:=\{y\in\mathcal Q_0(A_T):g_T^{\mathrm{deep}}(y)\in\varpi^{3-e_1}R\}.$$
Since $\tau_{l_1}(y)$ is a unit, $y\in Z_T^{\mathrm{mod}}$ iff $h(y)\equiv0\pmod{\varpi^3}$, where $h:=u_1+u_2\omega_{12}$ for $|T|=2$ and $h:=u_1+u_2\omega_{12}+\varpi^\delta u_3\omega_{13}$ for $|T|=3$.

## Containment

Let $x\in(C_T^{\mathrm{deep}}\setminus U_{\le T_*})\cap\mathcal Q_0(A_T)$. The deep pieces through $x$ are exactly $T$, so S2240(1) gives $g_T^{\mathrm{deep}}(x)\in\varpi^{-e_{\mathrm{sh}}}R$. Also $e_1\ge e_{\mathrm{sh}}+3$ in both cases: for $|T|=3$, $e_1\ge e_3+1\ge e_{\mathrm{sh}}+3$. So $x\in Z_T^{\mathrm{mod}}$.

## Cut-out

The map $\mu_4\to(R/\varpi^3R)^\times$ is bijective (N01, S2401 note 1), so there is a unique $\zeta_{12}\in\mu_4$ with $u_2\equiv-u_1\bar\zeta_{12}\pmod{\varpi^3}$; this is the $\zeta_{12}$ of S2242(2). Put $\eta:=\bar\zeta_{12}\omega_{12}=i^{w}$ on $\mathcal Q_0(A_T)$, where $w$ is a $\mathbb Z_4$-quadratic form. Its low bit $w_0$ has degree $\le1$ and its high bit $w_1$ has degree $\le2$ (route 23, Theorem 3.1(1)). Then
$$h\equiv u_1(1-\eta)+\varpi^\delta u_3\omega_{13}\pmod{\varpi^3},$$
with the last term absent for $|T|=2$. Recall $v_\varpi(1-\eta)=\infty,1,2,1$ for $\eta=1,i,-1,-i$.

- **$|T|=2$, or $|T|=3$ with $\delta\ge3$.** The last term vanishes mod $\varpi^3$, so $Z_T^{\mathrm{mod}}=\{\eta=1\}=\{w_0=0,\ w_1=0\}$.
- **$\delta=2$.** Every unit is $\equiv1\pmod\varpi$, so the last term is $\equiv\varpi^2\pmod{\varpi^3}$. Hence $u_1(1-\eta)$ must have valuation exactly 2, and $\eta=-1$ does cancel it: $2u_1=-i\varpi^2u_1\equiv\varpi^2$. So $Z_T^{\mathrm{mod}}=\{\eta=-1\}=\{w_0=0,\ w_1=1\}$.
- **$\delta=1$.** The last term has valuation exactly 1, so $\eta=\pm i$, that is $w_0=1$. Write $\eta=i^{1+2t}$ with $t=w_1$. Then $1-\eta=\varpi\kappa_t$ with $\kappa_0=-i$, $\kappa_1=1$, and $h\equiv0\pmod{\varpi^3}$ reads $u_1\kappa_t+u_3\omega_{13}\equiv0\pmod{\varpi^2}$. In $R/\varpi^2R=R/2R$ the units are $1,i$, with $-1\equiv1$ and $-i\equiv i$, and two units sum to 0 iff they are equal. So the condition reads $w_1+\ell_{13}=c$, where $\ell_{13}$ is the low bit of the exponent of $\omega_{13}$, of degree $\le1$, and $c\in\mathbb F_2$ depends only on $u_1,u_3$. Thus $Z_T^{\mathrm{mod}}=\{w_0=1,\ w_1+\ell_{13}=c\}$.

In every regime $Z_T^{\mathrm{mod}}$ is the common zero locus of two polynomials of degree $\le2$. $\blacksquare$

## Remark

The constant $c$ is the only place where the sign in S2401(4), second bullet, would enter. N01 finds that sign swapped; the proof above computes $\kappa_t$ directly. The density $\le1/4$ of that bullet is never used: S4132 draws $\ge\frac14$ from Reed-Muller on a non-zero $P_T$ only.
