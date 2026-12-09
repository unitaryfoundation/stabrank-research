# Lists that mix concentration bases (run 132; draft)

NORM-BASED. Notation of [[S47380]] and its proof (`attacks/auto-S46463-concentrated-states/README.md#02-proof-one-basis-concentrated`, PR 217): $K_r$, $H^\sigma_r$, $U_r$, $\epsilon_0$ as in [[S46460]]; $P_\sigma=P_{H^\sigma_r}$; $\Sigma(g)=\sum_\sigma\|P_\sigma g\|^2$; $\mathcal B(s)=2^{12\sqrt{s\log_2(2s)}}$. For a stabilizer state $s$, $\ell_\sigma(s)$ is its support dimension in the $\sigma$-basis and $c_\sigma=n-\ell_\sigma$.

## Theorem M

Let $0\le r<n/6$ with $\epsilon_0<\frac12$. Let $V_2$ be spanned by a list of stabilizer states that is partitioned into three groups $L_X,L_Y,L_Z$ (some possibly empty), with
$$\sum_{s\in L_\sigma}\ell_\sigma(s)\le\delta n\quad(\sigma=X,Y,Z),\qquad w=\sum_\sigma\sum_{s\in L_\sigma}2^{\ell_\sigma(s)} .$$
Put $\theta=|K_r|\mathcal B(w)2^{-n}$, $\kappa=\big(w\,\mathcal B(w)\,2^{-n}\big)^{1/2}$, $\varphi=2^{-\delta n}$ and $\eta=6(\kappa^2+\sqrt\theta+\theta)$. If $\kappa<\frac12$ and $\varphi>\eta+2\kappa+2\epsilon_0$, then $U_r\cap V_2=\bigoplus_\sigma(H^\sigma_r\cap V_\sigma)$, where $V_\sigma=\mathrm{span}\,L_\sigma$, and
$$\mu(U_r,V_2)\ \ge\ \varphi-\eta-2\kappa-2\epsilon_0 .$$

With one nonempty group this is [[S47380]](2), with slightly worse constants.

## Proof

**Step 1 (spread across groups).** Let $\tau\ne\sigma$ and $s\in L_\tau$. Support uncertainty $\ell_\sigma(s)+\ell_\tau(s)\ge n$ (proof of [[S46462]], Lemma 3.2) gives $c_\sigma(s)\le\ell_\tau(s)$. By the expansion of Lemma B in the proof of [[S47380]], $s$ written in the $\sigma$-basis is a combination of $2^{c_\sigma(s)}\le2^{\ell_\tau(s)}$ full-support $\mathbb Z_4$-quadratic phases. So every $v\in V_\tau$ is, in the $\sigma$-basis, a combination of at most $w_\tau=\sum_{L_\tau}2^{\ell_\tau}\le w$ such phases. By S2303(2), $\max_x|\langle x|_\sigma|v\rangle|^2\le\mathcal B(w)2^{-n}\|v\|^2$. In particular $\|P_\sigma v\|^2\le\theta\|v\|^2$.

**Step 2 (the group spans are nearly orthogonal).** Every $u\in V_\sigma$ is supported, in the $\sigma$-basis, on the union $S_\sigma$ of the supports of the $s\in L_\sigma$, and $|S_\sigma|\le\sum_{L_\sigma}2^{\ell_\sigma}\le w$. For $v\in V_\tau$, $\tau\ne\sigma$, step 1 gives $|\langle u,v\rangle|=|\langle u,P_{S_\sigma}v\rangle|\le\|u\|\,(|S_\sigma|\mathcal B(w)2^{-n})^{1/2}\|v\|\le\kappa\|u\|\|v\|$. As in $(*)$ of Lemma A in the proof of [[S47380]], for $g_\sigma\in V_\sigma$:
$$\Big\|\sum_\sigma g_\sigma\Big\|^2\ \ge\ (1-2\kappa)\sum_\sigma\|g_\sigma\|^2 .$$
Since $\kappa<\frac12$, the sum $V_X+V_Y+V_Z$ is direct. So every $g\in V_2$ is uniquely $g=\sum_\sigma g_\sigma$ with $g_\sigma\in V_\sigma$, and $N:=\sum_\sigma\|g_\sigma\|^2\le\|g\|^2/(1-2\kappa)$.

**Step 3 (one ball).** Let $I_\sigma=H^\sigma_r\cap V_\sigma$, $I=\bigoplus_\sigma I_\sigma\subseteq U_r\cap V_2$, and let $g\in V_2\ominus I$. Write $g_\sigma=i_\sigma+r_\sigma$ with $i_\sigma\in I_\sigma$ and $r_\sigma\in V_\sigma\ominus I_\sigma$.
- (a) By [[S46466]](2) for $A=H^\sigma_r$ and the span $V_\sigma$ of $L_\sigma$, $\mu(H^\sigma_r,V_\sigma)\ge2^{-\sum_{L_\sigma}\ell_\sigma}\ge\varphi$. So $\|P_\sigma r_\sigma\|^2\le(1-\varphi)\|r_\sigma\|^2$.
- (b) $\langle i_\sigma,P_\sigma r_\sigma\rangle=\langle i_\sigma,r_\sigma\rangle=0$, so $\|P_\sigma g_\sigma\|^2=\|i_\sigma\|^2+\|P_\sigma r_\sigma\|^2$.
- (c) $g\perp i_\sigma$ and $r_\sigma\perp i_\sigma$ give $0=\|i_\sigma\|^2+\sum_{\tau\ne\sigma}\langle i_\sigma,g_\tau\rangle$. With step 2, $\|i_\sigma\|\le\kappa\sum_{\tau\ne\sigma}\|g_\tau\|$, so $\|i_\sigma\|^2\le2\kappa^2N$.
- (d) $\|P_\sigma g\|\le\|P_\sigma g_\sigma\|+\sqrt\theta\sum_{\tau\ne\sigma}\|g_\tau\|$ by step 1. Using $\|g_\sigma\|\sum_{\tau\ne\sigma}\|g_\tau\|\le N$ and $(\sum_{\tau\ne\sigma}\|g_\tau\|)^2\le2N$:
$$\|P_\sigma g\|^2\le\|P_\sigma g_\sigma\|^2+2\sqrt\theta N+2\theta N\le(1-\varphi)\|g_\sigma\|^2+(2\kappa^2+2\sqrt\theta+2\theta)N .$$
In the last step $\|P_\sigma g_\sigma\|$ is bounded by $\|g_\sigma\|$ in the cross term, and (a)-(c) with $\|r_\sigma\|\le\|g_\sigma\|$ are used.

**Step 4 (sum).** Summing over $\sigma$: $\Sigma(g)\le(1-\varphi+\eta)N\le\frac{1-\varphi+\eta}{1-2\kappa}\|g\|^2$. By [[S47380]](1), with $x=2\kappa+2\epsilon_0$ and $(1-2\kappa)(1-2\epsilon_0)\ge1-x$,
$$\|P_{U_r^\perp}g\|^2\ \ge\ 1-\frac{\Sigma(g)}{1-2\epsilon_0}\ \ge\ 1-\frac{1-\varphi+\eta}{1-x}\|g\|^2\ =\ \frac{\varphi-\eta-x}{1-x}\|g\|^2\ \ge\ (\varphi-\eta-x)\|g\|^2$$
for $g\in V_2\ominus I$. This is positive, so $(V_2\ominus I)\cap U_r=0$. As in [[S47380]](2), $U_r\cap V_2=I$, and the bound is the bound on $\mu$. $\square$

## Numbers and the corollary

At $r\le n/30$, $|K_r|\le2^{1+0.2109n}$ and $\epsilon_0\le2^{1-0.289n}$. Suppose $\mathcal B(w)\le2^{0.23n}$ and $w\le2^{0.1n}$. Then:
- $\theta\le2^{1-0.559n}$, so $\sqrt\theta\le2^{0.5-0.2795n}$;
- $\kappa^2\le2^{-0.67n}$, so $\kappa\le2^{-0.335n}$;
- hence $\eta\le18\cdot2^{0.5-0.2795n}\le2^{5-0.2795n}$, $2\kappa\le2^{1-0.335n}$, $2\epsilon_0\le2^{2-0.289n}$, and $\eta+2\kappa+2\epsilon_0\le2^{6-0.2795n}$.

For $\delta<0.1023$ this is at most $2^{-\delta n-1}$ as soon as $0.177n\ge7$, so for $n\ge300$ we get $\mu\ge2^{-\delta n-1}$.

*Corollary N (mixed LOWCAP).* Let $n\ge300$, $0<\delta<0.1023$, $\eta'>0$, $J=\lfloor n/240\rfloor$, $r=8J$. Let $V_1$ be spanned by any number of stabilizer states of defect $\le J$, and $V_2$ as in Theorem M with $12\sqrt{w\log_2(2w)}\le(\beta-\delta-\eta')n$. Then $\mathrm{cap}_{V_1+V_2}\le2^6\cdot2^{-\min(0.1023-\delta,\,\eta')n}$.

*Proof.* As for [[S47381]]: [[S46464]] with $\mu\ge2^{-\delta n-1}$ and $\mathcal S(k)\le\mathcal B(w)$, using $k\le w$. The side conditions of the numbers above hold. First, $\mathcal B(w)\le2^{(\beta-\delta-\eta')n}\le2^{0.23n}$. Second, $12\sqrt{w}\le12\sqrt{w\log_2(2w)}\le0.23n$ gives $w\le n^2\le2^{0.1n}$ for $n\ge300$. Then $\mathrm{cap}\le2^{\delta n+1}\big(2^4\cdot2^{-0.1023n}+2\cdot2^{-(\delta+\eta')n}\big)\le2^6\cdot2^{-\min(0.1023-\delta,\eta')n}$. $\square$
