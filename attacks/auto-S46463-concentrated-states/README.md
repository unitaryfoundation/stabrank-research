# Claim S46463: the Friedrichs floor for lists with concentrated states

## 01 Claim (run 130)

**Card.** [[S46463]] (Conj FF): for $r\le n/30$, every span $V_2$ of $k=o(n^2/\log n)$ stabilizer states has Friedrichs gap $\mu(U_r,V_2)\ge2^{-\delta n}$ against $U_r=H^X_r+H^Y_r+H^Z_r$ ([[S46460]], [[S46461]]), for some $\delta<0.1023$. Through [[S46464]] it gives mixed LOWCAP ([[S46465]]): near-symmetric spans of any length plus $k$ arbitrary terms. That is LOWCAP ([[S44260]], live) on a class of lists of unbounded length.

**Why this card.** The previous claim on it (PR 216, not merged) proves FF for lists that are *spread* in all three Pauli bases: weight $\sum_j2^{c_\sigma(s_j)}=o(n^2/\log n)$ in each basis, with $c_\sigma$ the support codimension. Its attempt line names the open case: states concentrated in some basis. This claim takes that case. PR 216's cards are unmerged, so nothing here cites them. The one step reused, the per-basis $\ell^\infty$ bound from [[S2303]](2) and the phase expansion of [[S36820]], is rewritten here.

**Method.**
1. *Three-ball reformulation.* The containers are nearly orthogonal: $\|P_{H^\sigma_r}P_{H^\tau_r}\|\le\epsilon=|K_r|2^{-n/2}$. So $\Sigma(g)=\sum_\sigma\|P_{H^\sigma_r}g\|^2$ satisfies $(1-2\epsilon)\|P_{U_r}g\|^2\le\Sigma(g)\le(1+2\epsilon)\|P_{U_r}g\|^2$. Hence FF is equivalent, up to $O(\epsilon)=2^{-0.29n}$, to an uncertainty principle for three mutually unbiased bases restricted to Hamming balls: $\Sigma(g)\le1-2^{-\delta n}$ on $V_2\ominus(U_r\cap V_2)$.
2. *One-basis-concentrated lists.* Suppose every term has small $Z$-support, with $\sum_j\ell_Z(s_j)\le\delta n$ and $\sum_j2^{\ell_Z(s_j)}=o(n^2/\log n)$. Uncertainty gives $c_X,c_Y\le\ell_Z$. So the $X$ and $Y$ terms of $\Sigma$ are $2^{-\Omega(n)}$ by the $\ell^\infty$ bound, and the $Z$ term is at most $1-2^{-\delta n}$ by the Cauchy–Binet floor of [[S46466]](2). Then $U_r\cap V_2=H^Z_r\cap V_2$, and $\mu\ge2^{-\delta n}-2^{-0.28n}$. Unlike [[S46466]](3), this allows any near-symmetric $V_1$, not only $V_1\subseteq H^Z_r$.
3. *Mixing.* Lists that combine spread terms with terms concentrated in different bases. Plan: run the product formula [[S46466]](1) over the sublists, with each sublist's floor coming from step 2 or from the spread bound. The difficulty is that $U_r+\mathrm{span}(\text{earlier terms})$ is no longer a container. Use step 1 to replace it by a near-direct sum.

**Ids reserved.** S47380-S47419.

## Log

- Run 132: PR 217 is back to draft for method step 3, mixing *concentration* bases. That part needs only [[S47380]], from this PR. Spread terms (PR 216) stay out until it merges.
  - Draft `04-proof-mixed-concentration.md`, Theorem M. Partition the list into groups $L_X,L_Y,L_Z$ by the basis in which each term has small support, with $\sum_{L_\sigma}\ell_\sigma\le\delta n$ in each group.
  - *Near-orthogonality.* A $\sigma$-concentrated span lives on at most $w_\sigma$ points of the $\sigma$-basis, and a $\tau$-concentrated span is spread in the $\sigma$-basis. So the group spans are pairwise nearly orthogonal (cosine $\kappa$).
  - *Result.* $U_r\cap V_2=\bigoplus_\sigma(H^\sigma_r\cap V_\sigma)$ and $\mu\ge2^{-\delta n}-6(\kappa^2+\sqrt\theta+\theta)-2\kappa-2\epsilon_0$. This generalizes [[S47380]](2).

  Next: card it (S47382, and S47383 for the mixed LOWCAP corollary) and referee.
- Run 131 (end): the fresh referee found both cards Correct (`referees.md#03-referee-s47380-s47381`). Its three wording fixes are applied: the phase in Lemma B, a modulus in Lemma A, and the value of $D$ cited directly. The cards are set to refereed and the attempt line is written. Method step 3 (mixing concentration bases, and spread terms with concentrated ones) needs S47340 from PR 216, which is unmerged. So PR 217 is marked ready as a result now, and step 3 waits for both to merge.
- Run 131: duplicate check. The lower half of Lemma A is the frame inequality in the proof of [[S46460]] (Lemma 1.1 of the mixed-lists notes). The upper half and the two-sided three-ball form are new, so Lemma A is carded as part 1 of [[S47380]], not alone. Theorem C is [[S47380]](2) and Corollary D is [[S47381]], valid from $n\ge300$ (the margin $2\theta+2\epsilon_0\le2^{-\delta n-1}$ needs only $n\ge22$). Both sent to a fresh referee.
- Run 130: draft `README.md#02-proof-one-basis-concentrated`, covering method steps 1-2.
  - *Lemma A (three-ball form).* $(1-2\epsilon)\|P_{U_r}g\|^2\le\sum_\sigma\|P_{H^\sigma_r}g\|^2\le(1+2\epsilon)\|P_{U_r}g\|^2$.
  - *Theorem C.* Lists with $\sum_j\ell_Z(s_j)\le\delta n$ and $w=\sum_j2^{\ell_Z(s_j)}$ small have $U_r\cap V_2=H^Z_r\cap V_2$ and $\mu\ge2^{-\delta n}-2\theta-2\epsilon$.
  - *Corollary D.* Mixed LOWCAP for such tails with any near-symmetric $V_1$, extending [[S46466]](3), which needed $V_1\subseteq H^Z_r$.

  Next run: duplicate check of Lemma A against the frame inequality of [[S46460]]. Then card C and D, and possibly A. Then step 3 (mixing).
- Run 130: claim opened. Wrote steps 1-3 of the method.

# 02-proof-one-basis-concentrated

## Three-ball form of FF, and lists concentrated in one basis (run 130; draft)

NORM-BASED. Notation of [[S46460]]: $K_r$, $H^\sigma_r$ for $\sigma\in\{X,Y,Z\}$, $U_r=\sum_\sigma H^\sigma_r$. $\mu$ is as in [[S46461]], and $\mathcal B(s)=2^{12\sqrt{s\log_2(2s)}}$ ([[S2303]]). Write $P_\sigma=P_{H^\sigma_r}$, $\epsilon=|K_r|2^{-n/2}$, $\Sigma(g)=\sum_\sigma\|P_\sigma g\|^2$. For a stabilizer state $s$, $\ell_\sigma(s)$ is the dimension of its support in the $\sigma$-basis and $c_\sigma=n-\ell_\sigma$.

### Lemma A (three-ball form). If $\epsilon<\frac12$, then $(1-2\epsilon)\|P_{U_r}g\|^2\le\Sigma(g)\le(1+2\epsilon)\|P_{U_r}g\|^2$ for every $g$.

*Proof.* For $\sigma\ne\tau$, the bases are mutually unbiased product bases, so $|\langle x|_\sigma|y\rangle_\tau|=2^{-n/2}$ and $\|P_\sigma P_\tau\|\le\|P_\sigma P_\tau\|_F=|K_r|2^{-n/2}=\epsilon$. So $|\langle b_\sigma,b_\tau\rangle|\le\epsilon\|b_\sigma\|\|b_\tau\|$ for $b_\sigma\in H^\sigma_r$, $b_\tau\in H^\tau_r$, and for three terms
$$(1-2\epsilon)\textstyle\sum\|b_\sigma\|^2\le\|\sum b_\sigma\|^2\le(1+2\epsilon)\sum\|b_\sigma\|^2,\qquad(*)$$
using $\sum_{\sigma<\tau}\|b_\sigma\|\|b_\tau\|\le\sum_\sigma\|b_\sigma\|^2$.

*Lower bound.* Take a unit $u\in U_r$ with $\langle u,g\rangle=\|P_{U_r}g\|$ and write $u=\sum a_\sigma$, $a_\sigma\in H^\sigma_r$. By $(*)$, $\sum\|a_\sigma\|^2\le(1-2\epsilon)^{-1}$. So $\|P_{U_r}g\|=\big|\sum_\sigma\langle a_\sigma,P_\sigma g\rangle\big|\le(1-2\epsilon)^{-1/2}\Sigma(g)^{1/2}$.

*Upper bound.* Put $u=P_{U_r}g$ and $b_\sigma=P_\sigma u=P_\sigma g$, using $H^\sigma_r\subseteq U_r$. Then $\Sigma(g)=\sum\|b_\sigma\|^2=\langle u,\sum b_\sigma\rangle\le\|u\|(1+2\epsilon)^{1/2}\Sigma(g)^{1/2}$ by $(*)$. Square and divide. $\square$

So for unit $g$: $1-\frac{\Sigma(g)}{1-2\epsilon}\le\|P_{U_r^\perp}g\|^2\le1-\frac{\Sigma(g)}{1+2\epsilon}$. FF is therefore an uncertainty principle for three mutually unbiased bases restricted to Hamming balls, up to an additive $O(\epsilon)$.

### Lemma B (one basis, sup norm). Let $g$ lie in the span of stabilizer states $s_1,\dots,s_k$ and put $w_\sigma=\sum_j2^{c_\sigma(s_j)}$. Then $\|P_\sigma g\|^2\le|K_r|\mathcal B(w_\sigma)2^{-n}\|g\|^2$.

*Proof.* As in steps 3-4 of the draft in PR 216, rewritten here. Let $U_Z=I$, $U_X=H^{\otimes n}$, $U_Y=(SH)^{\otimes n}$, so that $U_\sigma|x\rangle=|x\rangle_\sigma$. Then $x\mapsto\langle x|_\sigma|s_j\rangle$ is the computational amplitude of the stabilizer state $U_\sigma^\dagger s_j$: $\lambda i^{m\cdot v+2q(v)}\mathbf 1_P$ on a flat $P=y_0+V_P$ of codimension $c=c_\sigma(s_j)$, with $v$ the coordinates of a point of $P$, $m$ a vector and $q$ a quadratic form ([[S35820]], [[S0001]]). Extend this phase off $P$ through a complement of $V_P$. This gives a full-support phase $\phi$ of the form $i^{m\cdot z+2q'(z)}$, a class closed under affine substitution. Expand $\mathbf 1_P=2^{-c}\sum_{a\in V_P^\perp}(-1)^{a\cdot(z+y_0)}$. Then $s_j$ is a combination of $2^c$ full-support $\mathbb Z_4$-quadratic phases. This is the expansion in the refereed proof of [[S36820]], step (ii). So $G_\sigma(x)=\langle x|_\sigma|g\rangle$ is a combination of at most $w_\sigma$ such phases. By S2303(2) and the monotonicity of $\mathcal B$, $\max_x|G_\sigma(x)|^2\le\mathcal B(w_\sigma)2^{-n}\|g\|^2$. Summing over the $|K_r|$ points of $K_r$ gives the claim. $\square$

### Theorem C (lists concentrated in $Z$). Let $0\le r<n/6$ with $\epsilon<\frac12$. Let $V_2$ be spanned by stabilizer states $s_1,\dots,s_k$ with $\sum_j\ell_Z(s_j)\le\delta n$, and put $w=\sum_j2^{\ell_Z(s_j)}$ and $\theta=|K_r|\mathcal B(w)2^{-n}$. If $2^{-\delta n}>2\theta+2\epsilon$, then $U_r\cap V_2=H^Z_r\cap V_2$ and
$$\mu(U_r,V_2)\ \ge\ 2^{-\delta n}-2\theta-2\epsilon .$$

*Proof.* By uncertainty, $\ell_X(s)+\ell_Z(s)\ge n$ ([[S46462]], proof Lemma 3.2). So $c_X(s)\le\ell_Z(s)$, and likewise $c_Y(s)\le\ell_Z(s)$. Hence $w_X,w_Y\le w$, and Lemma B gives $\|P_Xg\|^2,\|P_Yg\|^2\le\theta\|g\|^2$ on $V_2$.

Let $I=H^Z_r\cap V_2$ and let $g\in V_2\ominus I$ be a unit vector. By [[S46466]](2), $\mu(H^Z_r,V_2)\ge2^{-\delta n}$: choose the basis of $V_2/I$ among the $s_j$, so the sum in the exponent is at most $\sum_j\ell_Z(s_j)$. So $\|P_Zg\|^2\le1-2^{-\delta n}$ and $\Sigma(g)\le1-2^{-\delta n}+2\theta$. By Lemma A,
$$\|P_{U_r^\perp}g\|^2\ \ge\ 1-\frac{1-2^{-\delta n}+2\theta}{1-2\epsilon}\ =\ \frac{2^{-\delta n}-2\theta-2\epsilon}{1-2\epsilon}\ \ge\ 2^{-\delta n}-2\theta-2\epsilon\ >0.$$
So no nonzero element of $V_2\ominus I$ lies in $U_r$. If $v\in U_r\cap V_2$, write $v=i+g'$ with $i\in I\subseteq U_r$ and $g'\in V_2\ominus I$. Then $g'=v-i\in U_r$, so $g'=0$. Hence $U_r\cap V_2=I$, and the bound above is the bound on $\mu$. $\square$

### Numbers, and the corollary through [[S46464]]

At $r\le n/30$: $|K_r|=2\binom n{\le r}\le2^{1+h(1/30)n}$ with $h(1/30)<0.2109$. So $\epsilon\le2^{1-0.289n}$ (this $\epsilon$ is the $\epsilon_0$ of [[S46460]]), and $\theta\le2^{1-0.289n}$ once $\mathcal B(w)\le2^{0.5n}$. Hence $2\theta+2\epsilon\le2^{3-0.289n}$. For $\delta<0.1023$ and $n\ge22$, $3-0.289n\le-0.1023n-1$, so $\mu\ge2^{-\delta n}-2^{3-0.289n}\ge2^{-\delta n-1}$.

*Corollary D (mixed LOWCAP, $Z$-concentrated tail).* Let $n\ge300$, $0<\delta<0.1023$, $\eta>0$, $J=\lfloor n/240\rfloor$, $r=8J$. Let $V_1$ be spanned by any number of stabilizer states of defect $\le J$, and $V_2$ as in Theorem C with $12\sqrt{w\log_2(2w)}\le(\beta-\delta-\eta)n$. Then $\mathrm{cap}_{V_1+V_2}\le2^6\cdot2^{-\min(0.1023-\delta,\,\eta)n}$.

*Proof.* The hypotheses of S46464 hold at these $J$, $r$, $n$: $J\ge1$ and $J\le n/64$; $\rho\le\frac1{30}<1-F=\sin^2\frac\pi8>0.1464$; and $\epsilon_0\le2^{1-0.289n}\le\frac18$. The entropy term has $D(\rho\|1-F)\ge D(\frac1{30}\|1-F)=0.102375\ldots>0.1023$, the value in [[S46460]], since $D(\cdot\|p)$ decreases on $[0,p]$. Here $\mathcal S$ of S46464 is the same function as $\mathcal B$. We have $k\le w$, so $\mathcal S(k)\le\mathcal B(w)\le2^{(\beta-\delta-\eta)n}\le2^{0.5n}$, and the numbers above give $\mu\ge2^{-\delta n-1}$. So by S46464, $\mathrm{cap}\le2^{\delta n+1}\big(2^4\cdot2^{-0.1023n}+2\cdot2^{-(\delta+\eta)n}\big)\le2^5\cdot2^{-(0.1023-\delta)n}+2^2\cdot2^{-\eta n}$. $\square$

Compared with [[S46466]](3), $V_1$ is now any near-symmetric span, not one inside $H^Z_r$. By symmetry the same holds with $Z$ replaced by $X$ or $Y$. Lists mixing concentration bases are open (method step 3).
