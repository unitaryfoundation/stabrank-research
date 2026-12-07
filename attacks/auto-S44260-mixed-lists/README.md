# auto-S44260-mixed-lists

## Claim

[[S44260]] (Conj LOWCAP: lists of $n^{2+\epsilon}$ stabilizer states capture less than $2^{-\eta n}$ of $T^{\otimes n}$). Priority high; it reaches [[S41800]] through [[S44262]] and [[S43381]]. Agent B, run 91, 2026-12-07. Reserved ids: S46460-S46499 (S46420-S46459 belonged to the closed PR 191 and stay unused). No open PR claims S44260. Agent B did not state the card.

Prior attempts on LOWCAP are in `ledger/attempts/S44260-2026-12-04-auto-s44260-lowcap.md`: smoothing and full-support restrictions are barriers, and [[S46260]] proves LOWCAP for lists of near-symmetric terms of any length.

## Method

**Mixed lists.** Let the list be $\mathcal L=\mathcal L_1\cup\mathcal L_2$:
- $\mathcal L_1$: any number of terms of total-spin defect at most $n/240$. Alone, its span $V_1$ captures at most $2^{-0.0176n}$ ([[S46260]]); [[S46300]] gives the analogue for block defects.
- $\mathcal L_2$: $k$ arbitrary stabilizer states. Alone, with $k=o(n^2/\log n)$, their span $V_2$ captures $2^{-\Omega(n)}$ (rank-extent, [[S2301]]).

The question is the sum. Since $V_1+V_2=V_1\oplus P_{V_1^\perp}V_2$,
$$\mathrm{cap}_{V_1+V_2}=\mathrm{cap}_{V_1}+\max_{u\in V_2}\frac{|\langle P_{V_1^\perp}u|t_n\rangle|^2}{\|P_{V_1^\perp}u\|^2}.$$
The second term is small unless some $u\in V_2$ lies close to $V_1$ while correlating with $t_n$ through the part orthogonal to $V_1$.

**Steps.**
1. Bound the second term with the symmetric structure of $V_1$: $P_{V_1^\perp}$ commutes with nothing useful in general, but $\Pi_{\rm sym}V_1$ lies in the span of a few Dicke states in three bases.
2. Find the right hypothesis on $k$ (as a function of $n$) and prove LOWCAP for mixed lists, or show by example that a few arbitrary terms can lift the capture of a near-symmetric span.

**Hypothesis.** Mixed lists with $|\mathcal L_2|=o(n^2/\log n)$ and $\mathcal L_1$ of any length capture $2^{-\Omega(n)}$.

## Log

- 2026-12-07 run 91: claimed.
- 2026-12-07 run 91: agent 01 done. Two fresh-context referees (02-07) returned Correct on all six claims. Wording fixes were applied to section 01 and are marked "referee NN fix". New cards S46460-S46467 (refereed: S46460, S46461, S46462, S46464, S46466, S46467; stated: S46463 FF, S46465 mixed LOWCAP). Ids S46468-S46499 are unused.

# 01-agent-mixed

## Agent 01: mixed lists (near-symmetric span plus $k$ arbitrary terms)

Agent 01, branch auto/S44260-mixed-lists, 2026-12-07. Target: [[S44260]] (LOWCAP), mixed-list case.
No ledger edits. Proposed ids from S46460-S46499 only (Hand-back).

### 0. Setup and notation

- $F=\cos^2(\pi/8)$, $1-F\approx0.14645$, $\beta=\log_2(1/F)\approx0.22845$, $v=|T\rangle^{\otimes n}$, $\mathrm{cap}_V=\|P_Vv\|^2$.
- $H(\cdot)$ binary entropy, $D(\rho\|p)=\rho\log_2\frac\rho p+(1-\rho)\log_2\frac{1-\rho}{1-p}$. Chernoff: $\Pr[\mathrm{Bin}(n,p)\le\rho n]\le2^{-D(\rho\|p)n}$ for $\rho\le p$.
- For $\sigma\in\{X,Y,Z\}$, $|x\rangle_\sigma=\bigotimes_i|x_i\rangle_\sigma$ ($x\in\{0,1\}^n$, $|0\rangle_\sigma,|1\rangle_\sigma$ the $\pm1$ eigenvectors of $\sigma$).
- For an integer $0\le r<n/6$: $K_r=\{x:|x|\le r\ \text{or}\ |x|\ge n-r\}$, $H^\sigma_r=\mathrm{span}\{|x\rangle_\sigma:x\in K_r\}$,
  $U_r=H^X_r+H^Y_r+H^Z_r$ (the **container**), $d=|K_r|=2\binom n{\le r}$, $\epsilon_0=d\,2^{-n/2}$, $\rho=r/n$.
  $P_\sigma:=P_{H^\sigma_r}=\sum_{x\in K_r}|x\rangle_\sigma\langle x|$ and $Q_\sigma=1-P_\sigma$.
- $\gamma_r:=\mathrm{cap}_{U_r}$; $\kappa_2:=\mathrm{cap}_{V_2}$.
- For subspaces $A,B$: $B'=B\ominus(A\cap B)$ and the **Friedrichs gap**
  $\mu(A,B)=\min\{\|P_{A^\perp}b\|^2:b\in B',\|b\|=1\}$ ($=1$ if $B'=0$). It is $\sin^2$ of the Friedrichs angle.

Cards used: S43700(3) in the form quoted in the proof of [[S46260]] (Thm 3.5 step (1) of
`attacks/auto-S44260-lowcap/README.md`): for $n\ge6$, $J\le n/64$, $16J(n+1)/n\le n/2$, every stabilizer
state of defect $\le J$ is $|0_\sigma\rangle^{\otimes B}\phi_0+|1_\sigma\rangle^{\otimes B}\phi_1$ with $|[n]\setminus B|\le8J$, some $\sigma$.
[[S4550]]: $|\langle s|v\rangle|^2\le F^n$ for every stabilizer state $s$. [[S2301]] (with S2305, as used in
`README.md#01-agent-smoothing` Prop. 6): a span of $k$ stabilizer states has $\kappa_2\le\mathcal S(k)F^n$,
$\mathcal S(k)=2^{12\sqrt{k\log_2(2k)}}$. Prop. 3.8 of `README.md#03-agent-enumerators` (symmetrisation loss).

Numbers used below (computed by hand, 4 digits; referee 05 fix T1: $H(1/30)=0.210843$, so read $0.2109$ where $0.2108$ appears; the margins below absorb it): $H(1/30)=0.2108$, $D(1/30\|1-F)=0.1024$,
$H(1/10)=0.4690$, $D(1/10\|1-F)=0.0138$.

### 1. The container: a list-independent space holding every near-symmetric span

**Lemma 1.1 (frame inequality; complete).** If $\epsilon_0<\frac12$, then for every vector $x$
$$\|P_{U_r}x\|^2\le\frac{1}{1-2\epsilon_0}\sum_{\sigma}\|P_\sigma x\|^2 ,\qquad\text{and}\qquad \|P_\sigma P_\tau\|\le\epsilon_0\ (\sigma\ne\tau).$$
*Proof.* Let $\mathcal B$ be the union of the three orthonormal families $\mathcal B_\sigma=\{|x\rangle_\sigma:x\in K_r\}$ (they are
disjoint: a $\sigma$-string and a $\tau$-string have overlap of modulus $2^{-n/2}<1$, as the Pauli eigenbases are
mutually unbiased). Its Gram matrix is $\Gamma=I+E$, where $E$ has zero diagonal blocks and off-diagonal blocks
$B_{\sigma\tau}$ with $\|B_{\sigma\tau}\|\le\|B_{\sigma\tau}\|_{HS}=(d^2 2^{-n})^{1/2}=\epsilon_0$; since $B_{\sigma\tau}$ is the matrix of $P_\sigma P_\tau$
between orthonormal bases, this is also the second claim. The norm of a block matrix is at most the norm of
the $3\times3$ matrix of block norms, here $\le2\epsilon_0$ (row sums). So $u=\sum_\alpha c_\alpha e_\alpha$ has $\|u\|^2\ge(1-2\epsilon_0)\|c\|^2$
and $|\langle u|x\rangle|^2\le\|c\|^2\sum_\alpha|\langle e_\alpha|x\rangle|^2=\|c\|^2\sum_\sigma\|P_\sigma x\|^2$. Take the max over $u\in U_r$. $\square$

**Theorem 1.2 (container; complete).** Let $n\ge6$, $0\le J\le n/64$, $r=8J<n/6$. (a) Every stabilizer state of
defect $\le J$ lies in $H^\sigma_r$ for some $\sigma$; hence every span $V_1$ of such states (any length) lies in $U_r$.
(b) If moreover $\epsilon_0<\frac12$ and $\rho=r/n<1-F$, then
$$\mathrm{cap}_{V_1}\le\gamma_r\le\frac{6}{1-2\epsilon_0}\,2^{-D(\rho\|1-F)\,n}.$$
*Proof.* (a) By S43700(3), $s=|0_\sigma\rangle^{\otimes B}\phi_0+|1_\sigma\rangle^{\otimes B}\phi_1$ with $|B^c|\le r$; in the $\sigma$-basis every string
in its support is $0^By$ (weight $\le r$) or $1^By$ (weight $\ge n-r$), so $s\in H^\sigma_r$.
(b) Lemma 1.1 with $x=v$. $v$ is a product, so $|\langle x_\sigma|v\rangle|^2=p_\sigma^{n-|x|}(1-p_\sigma)^{|x|}$ with $p_\sigma=|\langle0_\sigma|T\rangle|^2$;
$p_X=|1+\omega|^2/4=F$, $p_Y=|1+e^{-i\pi/4}|^2/4=F$, $p_Z=\frac12$. Hence $\|P_\sigma v\|^2=\Pr[\mathrm{Bin}(n,1-p_\sigma)\in K_r]$,
a sum of two tails, each $\le2^{-D(\rho\|q)n}$ with $q\in\{1-F,F,\frac12\}$, and $D(\rho\|q)\ge D(\rho\|1-F)$ because $D(\rho\|\cdot)$
increases on $[\rho,1]$. Six tails in all. $\square$

**Corollary 1.3 (improves S46260; complete).** For $n\ge300$:
(i) if every term has defect $\le n/80$ (so $\rho\le\frac1{10}$, $\epsilon_0\le2\cdot2^{(0.4690-0.5)n}\le2^{-8}$), then any span of such
terms, of any length, has $\mathrm{cap}\le7\cdot2^{-0.0137n}$;
(ii) if every term has defect $\le n/240$ ($\rho\le\frac1{30}$), then $\mathrm{cap}\le7\cdot2^{-0.1023n}$.
*Proof.* Theorem 1.2 with $r=8J$; $\binom n{\le r}\le2^{H(\rho)n}$ for $\rho\le\frac12$; $D(\rho\|1-F)$ decreases in $\rho<1-F$, and
$\gamma_r$ is monotone in $r$, so the worst case is the largest $\rho$. $\square$
For comparison, [[S46260]] gives $9(r+1)\binom nrF^n$: exponent $0.0176$ at defect $n/240$ and nothing at $n/80$
($H(0.1)>\beta$). The gain comes from bounding the capture of the whole Dicke tail exactly (a binomial tail, with the
factor $(1-F)^r$) instead of $\binom nr$ times the top term, and from not symmetrising at all: $U_r$ is a fixed
subspace, independent of the list. This fixed container is what Sections 2-3 use.

### 2. Friedrichs lemma and the reduction of mixed lists to a gap bound

**Lemma 2.1 (Friedrichs; complete, any subspaces, any unit target $v$).**
(a) $\mathrm{cap}_{A+B}\le\dfrac{\mathrm{cap}_A+\mathrm{cap}_B}{1-c}\le\dfrac{2(\mathrm{cap}_A+\mathrm{cap}_B)}{\mu(A,B)}$, with $c=\sqrt{1-\mu(A,B)}$.
(b) $\sqrt{\mathrm{cap}_{A+B}}\le\sqrt{\mathrm{cap}_A}+\big(\sqrt{\mathrm{cap}_A}+\sqrt{\mathrm{cap}_B}\big)\,\mu(A,B)^{-1/2}$.
*Proof.* $B=B'\oplus(A\cap B)$, so $A+B=A+B'$, and $A\cap B'=0$ (an element of both lies in $A\cap B$ and is orthogonal
to it). Put $c=\max\{|\langle a|b\rangle|:a\in A,b\in B',\ \text{unit}\}$ (attained, finite dimension; $c=0$ if $B'=0$). For unit
$b\in B'$, $\max_a|\langle a|b\rangle|=\|P_Ab\|$, so $c^2=\max_{b}\|P_Ab\|^2=1-\mu$; and $c<1$, else $b\in A\cap B'$.
(a) For $z=a+b$, $a\in A$, $b\in B'$: $\|z\|^2\ge\|a\|^2+\|b\|^2-2c\|a\|\|b\|\ge(1-c)(\|a\|^2+\|b\|^2)$, and
$|\langle z|v\rangle|\le\|a\|\sqrt{\mathrm{cap}_A}+\|b\|\sqrt{\mathrm{cap}_{B'}}\le(\|a\|^2+\|b\|^2)^{1/2}(\mathrm{cap}_A+\mathrm{cap}_B)^{1/2}$ ($\mathrm{cap}_{B'}\le\mathrm{cap}_B$).
Finally $1-c\ge\frac12(1-c^2)=\mu/2$.
(b) Unit $z=a+b$ as above, $Q=P_{A^\perp}$. $\langle z|v\rangle=\langle z|P_Av\rangle+\langle Qz|v\rangle$, $|\langle z|P_Av\rangle|\le\|P_Av\|=\sqrt{\mathrm{cap}_A}$, and
$Qz=Qb$, so $\langle Qz|v\rangle=\langle b|v\rangle-\langle b|P_Av\rangle$ has modulus $\le\|b\|(\sqrt{\mathrm{cap}_B}+\sqrt{\mathrm{cap}_A})$; and
$\mu\|b\|^2\le\|Qb\|^2=\|Qz\|^2\le1$. $\square$

**Theorem 2.2 (gap bound $\Rightarrow$ mixed LOWCAP; complete).** Let $V_1$ be spanned by stabilizer states of defect
$\le J$, with $n,J,r=8J$ as in Theorem 1.2(b), and $V_2$ by $k$ arbitrary stabilizer states. Then
$$\mathrm{cap}_{V_1+V_2}\le\frac{2\big(\gamma_r+\mathcal S(k)F^n\big)}{\mu(U_r,V_2)}\le\frac{2^{4}\,2^{-D(\rho\|1-F)n}+2\mathcal S(k)F^n}{\mu(U_r,V_2)} .$$
In particular, for $n\ge300$ and defect $\le n/240$: if $\mu(U_r,V_2)\ge2^{-\delta n}$ with $\delta<0.1023$ and $k=o(n^2/\log n)$, then
$\mathrm{cap}_{V_1+V_2}\le2^{-(0.1023-\delta-o(1))n}$.
*Proof.* $V_1+V_2\subseteq U_r+V_2$ (Thm 1.2(a)) and capture is monotone; Lemma 2.1(a) with $A=U_r$, $B=V_2$;
$\mathrm{cap}_{V_2}\le\mathcal S(k)F^n$ by S2305(1) with S4550 (referee 04 fix: S2301 alone gives only the extent bound); $\gamma_r$ by Thm 1.2(b) with $6/(1-2\epsilon_0)\le8$, which needs $\epsilon_0\le\frac18$ (referee 04 fix: the second inequality assumes $\epsilon_0\le\frac18$; every use below has $\epsilon_0\le2^{-8}$). For $k=o(n^2/\log n)$,
$\log_2\mathcal S(k)=o(n)$ and $\beta>0.1023$. $\square$

So **mixed LOWCAP reduces to a lower bound on one geometric quantity, the Friedrichs gap between the fixed
container $U_r$ and a $k$-term stabilizer span** (Conjecture FF, Section 6). Since $\mu(V_1,V_2)$ and $\mu(U_r,V_2)$
are not comparable in general, the conjecture is stated for $U_r$, which is explicit.

**Remark 2.3 (the loss is in the $\gamma$ term only, up to the rank-extent margin).** By Lemma 2.1(b),
$\sqrt{\mathrm{cap}_{V_1+V_2}}\le\sqrt{\gamma_r}\,(1+\mu^{-1/2})+\sqrt{\mathcal S(k)F^n}\,\mu^{-1/2}$. The second term is harmless as long as
$\mu\ge2^{-(\beta-\eta)n}\mathcal S(k)$; the first needs $\mu\ge2^{-(D(\rho\|1-F)-\eta)n}$. Lemma 2.4 sharpens the first.

**Lemma 2.4 (alignment; complete).** Let $a=P_{U_r}v$, $\hat a=a/\|a\|$. With $\Lambda:=\max\{|\langle b|\hat a\rangle|:\ b\in V_2\ominus(V_2\cap U_r),\ \|P_{U_r^\perp}b\|\le1\}$,
$$\sqrt{\mathrm{cap}_{U_r+V_2}}\le\sqrt{\gamma_r}\,(1+\Lambda)+\sqrt{\mathcal S(k)F^n}\,\mu(U_r,V_2)^{-1/2}.$$
*Proof.* In the proof of 2.1(b), $|\langle b|P_Av\rangle|=\sqrt{\gamma_r}|\langle b|\hat a\rangle|\le\sqrt{\gamma_r}\Lambda$, since $\|Qb\|\le1$. $\square$
So a capture $\tau\gg\gamma_r$ needs $V_2$ to contain $b$, orthogonal to $V_2\cap U_r$, with $\|P_{U_r^\perp}b\|\le1$ and
$|\langle b|\hat a\rangle|\ge\sqrt{\tau/\gamma_r}-1-\sqrt{\mathcal S(k)F^n/(\gamma_r\mu)}$: a vector **almost inside $U_r$ and pointing at the one
direction $\hat a$**. (Heuristic, not used: by Lemma 1.1 and the tail computation of Thm 1.2, $\hat a$ is close to a
combination of the $X$- and $Y$-Dicke states of weight $\approx r$.)

### 3. One arbitrary term: the gap is at least $2^{-2r-2}$

A stabilizer state $s$, written in the $\sigma$-basis, has amplitudes of modulus $2^{-\ell_\sigma/2}$ on an affine subspace
$A_\sigma=a_\sigma+L_\sigma\subseteq\mathbb F_2^n$ of dimension $\ell_\sigma$ and zero elsewhere (apply the local Clifford $W^{\otimes n}$ taking the
$\sigma$-basis to the $Z$-basis; it maps stabilizer states to stabilizer states). Hence, with
$\phi_\sigma:=|A_\sigma\setminus K_r|/|A_\sigma|$: $\ \|Q_\sigma s\|^2=\phi_\sigma$ and $\|P_\sigma s\|^2=|A_\sigma\cap K_r|\,2^{-\ell_\sigma}\le d\,2^{-\ell_\sigma}$.

**Lemma 3.1 (affine fraction lemma; complete).** Let $r<n/6$ and $A=a+L$ affine. Then $\phi:=|A\setminus K_r|/|A|$ is $0$ or
$\ge2^{-\dim L}$; and if $\phi<\frac12$ then $\dim L\le2r+1$. Consequently $\phi=0$ or $\phi\ge2^{-(2r+1)}$.
*Proof.* The first claim: one point out of $2^{\dim L}$. Let $\phi<\frac12$ and $A_K=A\cap K_r$, so $|A_K|>|A|/2$. For $z\in L$ the sets
$A_K$ and $z+A_K$ lie in $A$ and have more than $|A|/2$ elements, so they meet: $z=y+y'$ with $y,y'\in A_K$. If both
have weight $\le r$, $|z|\le2r$; if both $\ge n-r$, $|z|=|\bar y+\bar y'|\le2r$ ($\bar y=y+1^n$); otherwise $|z|=n-|y+\bar y'|\ge n-2r$.
So $L\subseteq K_{2r}$. Let $L_0=\{z\in L:|z|\le2r\}$. For $z,z'\in L_0$, $|z+z'|\le4r<n-2r$ and $z+z'\in K_{2r}$, so $z+z'\in L_0$:
$L_0$ is a subspace. For $h,h'\in L\setminus L_0$ (weights $\ge n-2r$), $|h+h'|=|\bar h+\bar h'|\le4r$, so $h+h'\in L_0$: $[L:L_0]\le2$.
Take a basis $b_1,\dots,b_m$ of $L_0$ in reduced echelon form, with pivots $p_i$ ($b_i$ is $1$ at $p_i$ and $0$ at $p_j$, $j\ne i$).
Then $\sum_ib_i\in L_0$ is $1$ at all $m$ pivots, so $m\le2r$ and $\dim L\le2r+1$. $\square$

**Lemma 3.2 (uncertainty; complete).** For a stabilizer state and $\sigma\ne\tau$: $\ell_\sigma+\ell_\tau\ge n$.
*Proof.* $|\langle y|_\tau s\rangle|=|\sum_{x\in A_\sigma}\langle y_\tau|x_\sigma\rangle\langle x_\sigma|s\rangle|\le2^{\ell_\sigma}\,2^{-n/2}\,2^{-\ell_\sigma/2}$ (mutually unbiased bases), and the left side
is $2^{-\ell_\tau/2}$ for $y\in A_\tau$. $\square$

**Theorem 3.3 (one-term gap; complete).** Let $n\ge60$, $r\le n/30$, $U=U_r$, $s$ a stabilizer state. Then either $s\in U$,
or $\mu(U,\mathbb Cs)=\|P_{U^\perp}s\|^2\ge2^{-2r-2}$.
*Proof.* Numbers: $\rho\le\frac1{30}$ gives $d\le2\cdot2^{0.2108n}$ and $\epsilon_0\le2^{1-0.2892n}\le2^{-16}$. Let $\sigma^*$ minimise $\ell_\sigma$.
By Lemma 3.2 the other two have $\ell_\tau\ge n/2$, so $\|P_\tau s\|^2\le d2^{-n/2}=\epsilon_0$.
*Case $\phi_{\sigma^*}\ge\frac12$.* Lemma 1.1: $\|P_Us\|^2\le\frac{1/2+2\epsilon_0}{1-2\epsilon_0}$, so $\mu\ge\frac{1/2-4\epsilon_0}{1-2\epsilon_0}\ge\frac14$.
*Case $0<\phi_{\sigma^*}<\frac12$.* (If $\phi_{\sigma^*}=0$, $s\in H^{\sigma^*}_r\subseteq U$.) By Lemma 3.1, $\phi:=\phi_{\sigma^*}\ge2^{-2r-1}$ and $\ell_{\sigma^*}\le2r+1$, so
by Lemma 3.2 $\ell_\tau\ge n-2r-1$ for $\tau\ne\sigma^*$. Write $H=H^{\sigma^*}_r\subseteq U$, $s_\perp=Q_{\sigma^*}s$ ($\|s_\perp\|^2=\phi$). Since
$P_U=P_H+P_{U\ominus H}$ and $P_{U\ominus H}P_Hs=0$: $\ \|P_Us\|^2=(1-\phi)+\|P_{U\ominus H}s_\perp\|^2$, i.e. $\mu=\phi-\|P_{U\ominus H}s_\perp\|^2$.
By Lemma 1.1 (the $\sigma^*$ term vanishes as $s_\perp\perp H$), $\|P_{U\ominus H}s_\perp\|^2\le\|P_Us_\perp\|^2\le\frac{1}{1-2\epsilon_0}\sum_{\tau\ne\sigma^*}\|P_\tau s_\perp\|^2$, and
$\|P_\tau s_\perp\|\le\|P_\tau s\|+\|P_\tau P_Hs\|\le(d2^{-(n-2r-1)})^{1/2}+\epsilon_0$. So
$$\mu\ge2^{-2r-1}-\tfrac{4}{1-2\epsilon_0}\big(d\,2^{2r+1-n}+\epsilon_0^2\big).$$
Relative to $2^{-2r-2}$: $d2^{2r+1-n}\cdot2^{2r+2}\le2^{(0.2108+0.1334-1)n+4}$ and $\epsilon_0^2 2^{2r+2}\le2^{(0.4216+0.0667-1)n+4}$; for $n\ge60$
both are $<2^{-26}$, so the subtracted term is $<2^{-2r-2}$ and $\mu\ge2^{-2r-2}$. $\square$

**Corollary 3.4 (mixed LOWCAP for one arbitrary term; complete).** Let $n\ge300$, $V_1$ any span of stabilizer states
of defect $\le n/240$, and $s$ any stabilizer state. Then $\mathrm{cap}_{V_1+\mathbb Cs}\le2^{-0.0356n+7}$.
*Proof.* $r=8J\le n/30$. If $s\in U_r$, then $V_1+\mathbb Cs\subseteq U_r$ and Thm 1.2(b) gives $\le7\cdot2^{-0.1023n}$ (referee 05 fix T2: not Cor. 1.3(ii), which assumes every term has small defect). Else Theorem 2.2's first inequality with $k=1$ ($\mathcal S$ replaced by
$|\langle s|v\rangle|^2\le F^n$, S4550) and Theorem 3.3: $\mathrm{cap}\le2^{2r+3}(\gamma_r+F^n)\le2^{2r+3}\cdot9\cdot2^{-D(\rho\|1-F)n}$, and
$2\rho-D(\rho\|1-F)\le\frac2{30}-0.1023=-0.0356$ (both terms increase in $\rho$ on $[0,\frac1{30}]$). $\square$

**Example 3.5 (the $2^{\Theta(r)}$ loss is real; complete).** (Referee 05 fix T3: $n\ge60$, $r\le n/30$; $s\notin U_r$ by the proof of Thm 3.3, since $\phi_Z=2^{-r-1}\in(0,\frac12)$.) $s=|0\rangle^{\otimes(n-r-1)}|{+}\rangle^{\otimes(r+1)}$ has $Q_Zs=2^{-(r+1)/2}|0^{n-r-1}1^{r+1}\rangle$,
so $\mu(U_r,\mathbb Cs)\le\|Q_Zs\|^2=2^{-r-1}$ (as $U_r^\perp\subseteq(H^Z_r)^\perp$), and $\ge2^{-2r-2}$ by Theorem 3.3. Its capture is tiny anyway
($s$ is a product with $r+1$ letters $|{+}\rangle$ and the rest $|0\rangle$, capture $F^{r+1}2^{-(n-r-1)}$): the Friedrichs route pays
$2^{\Theta(r)}$ for directions that carry no overlap with $v$. This is why Theorem 2.2 needs $r$ small against $D(\rho\|1-F)n$.

### 4. Method 2 (symmetrisation): barrier at $k=1$

Symmetrisation bounds $\mathrm{cap}_{V}\le\mathrm{cap}_{\Pi V}$ (Lemma 3.4 of `README.md#03-agent-enumerators`), and $\Pi$ must be applied to
the whole space $V_1+V_2$, so $\Pi(V_1+V_2)=\Pi V_1+\Pi V_2$ with $\dim\Pi V_1\le6(r+1)$ and $\dim\Pi V_2\le k$.

**Proposition 4.1 (complete).** Let $m=\lfloor(1-F)n\rfloor$ and $s=|{+}\rangle^{\otimes(n-m)}|{-}\rangle^{\otimes m}$. For every $V_1$:
$\mathrm{cap}_{\Pi(V_1+\mathbb Cs)}\ge\mathrm{cap}_{\Pi\mathbb Cs}=\binom nmF^{n-m}(1-F)^m=\Theta(n^{-1/2})$, while for $V_1$ of defect $\le n/240$,
$\mathrm{cap}_{V_1+\mathbb Cs}\le2^{-0.0356n+7}$ (Cor. 3.4).
*Proof.* Monotonicity, and Prop. 3.8(a) of `README.md#03-agent-enumerators` ($\Pi s=\binom nm^{-1/2}D^X_m$, and the binomial
probability at $m$, with $|m-n(1-F)|<1$, is $\Theta(n^{-1/2})$; referee 07 fix T1). $\square$
So the symmetrised statement is false already for one extra term (it is false even with $V_1=0$), and the
symmetric reduction asked in idea 2 ("$k$ extra symmetrised terms") cannot give an exponential bound for any $k\ge1$.
What survives of symmetrisation is the container idea of Section 1, which needs no $\Pi$ at all.
Young-subgroup symmetrisation ([[S46300]]) has the same defect: a stabilizer state that is not near-symmetric on
the blocks loses the corresponding product of binomials.

### 5. Method 3 (counterexample search) and what a counterexample must look like

Exact consequences of Sections 2-3 for any would-be counterexample $(V_1,V_2)$ with $\mathrm{cap}_{V_1+V_2}=\tau$,
defect $\le n/240$, $k=o(n^2/\log n)$, so $\gamma_r\le2^{-0.1023n+3}$ and $\kappa_2\le2^{-(\beta-o(1))n}$:
1. $k\ge2$ (Cor. 3.4), and terms of $V_2$ lying in $U_r$ do not count: replacing $V_2$ by $V_2\ominus(V_2\cap U_r)$ changes
   nothing in Lemma 2.1, and every term $s\in U_r$ can be moved into the container.
2. $\mu(U_r,V_2)\le2(\gamma_r+\kappa_2)/\tau$ (Lemma 2.1(a)): a $k$-term stabilizer span must make an exponentially
   small angle, $\le2^{-0.1023n+4}/\tau$, with $U_r$; by Theorem 3.3 no single term does better than $2^{-2r-2}$, so the
   small angle must come from **cancellation between at least two terms** (a combination $b=\sum c_is_i$, $b\perp V_2\cap U_r$,
   with $\|P_{U_r^\perp}b\|\ll\|b\|$ although each $s_i$ has $\|P_{U_r^\perp}s_i\|^2\ge2^{-2r-2}$ or $s_i\in U_r$).
3. By Lemma 2.4, the cancelling combination must point at $\hat a$: $|\langle b|\hat a\rangle|\gtrsim\sqrt{\tau/\gamma_r}$ with $\|P_{U_r^\perp}b\|\le1$.

Candidates examined (no counterexample found):
- *Two terms differing on few strings.* Exact cancellation on the high strings puts the difference inside $U_r$
  (item 1), e.g. $s_1+s_2$ for $s_{1,2}=|0\rangle^{n-r-1}\otimes(|{+}\rangle^{r}|{\pm}\rangle)$ cancels on $1^{r+1}$ and lies in $H^Z_r$. Stabilizer
  amplitudes are $2^{-\ell/2}$ times fourth roots of unity, so cancellation tends to be exact; I found no pair with
  $\mu<2^{-2r-2}$ and not exact.
- *AND decompositions.* $|0^m\rangle=\sum_{i\le Q}c_is_i$ with full-support $s_i$ ([[S4522]], S4532) gives Gram floors
  $\lambda_{\min}\le Q\,2^{-m}$ (polynomial in $Q$), the known source of ill-conditioning. Dropping one term leaves
  $b=|0^m\rangle-c_Qs_Q$, but $\sum|c_i|\ge2^{m/2}$ makes the dropped term large, not a small perturbation (heuristic: I did
  not bound $\mu$ for this family); keeping all terms puts $|0^m\rangle$ in $V_2\cap U_r$, which item 1 discards.
- *Truncated tensor powers / Hamming balls* (agent 02 of `README.md`, Prop. 2.1): spans of $X$-strings of weight
  $\le r'$ are themselves containers $H^X_{r'}$; adding them moves $r$ up, and Cor. 1.3 still applies while $r'\le n/10$.
- *Terms close to $\hat a$.* Item 3 needs $b\in V_2$ with $|\langle b|\hat a\rangle|\gtrsim\sqrt{\tau/\gamma_r}$ (exponentially large) and
  $\|P_{U_r^\perp}b\|\le1$. Normalising, $V_2$ must contain a unit vector at distance $\lesssim\sqrt{\gamma_r/\tau}$ from $U_r$ whose
  $U_r$-part has a non-negligible component along $\hat a$, while $|\langle b|v\rangle|\le\sqrt{\kappa_2}\|b\|$ forces the $\hat a$-component
  and the off-$U_r$ residual to cancel in their overlap with $v$. I did not find such a $k$-term span with
  $k=\mathrm{poly}(n)$, nor a proof that none exists.

### 6. Open: the gap for $k\ge2$

**Proposition 6.1 (gap as a product of one-term distances; complete).** Let $A$ be a subspace and $V_2=\mathrm{span}(\mathcal L)$.
Choose $s_1,\dots,s_m\in\mathcal L$ whose images form a basis of $V_2/(V_2\cap A)$. Then
$$\mu(A,V_2)\ \ge\ \prod_{j=1}^m\mathrm{dist}^2\big(s_j,\ A+\mathrm{span}(s_1,\dots,s_{j-1})\big)=\det M,\qquad M_{ij}=\langle s_i|P_{A^\perp}|s_j\rangle .$$
*Proof.* $S=\mathrm{span}(s_i)$ meets $A$ trivially (an element of $S\cap A$ has zero image, so zero coefficients). For
$b\in V_2\ominus(V_2\cap A)$ write $b=x+h$, $x\in S$, $h\in V_2\cap A$; then $\|x\|^2=\|b\|^2+\|h\|^2\ge\|b\|^2$ and $P_{A^\perp}x=P_{A^\perp}b$, so
$\mu(A,V_2)\ge\min_{x\in S}\|P_{A^\perp}x\|^2/\|x\|^2$, the least eigenvalue of the pencil $(M,G)$, $G$ the Gram matrix of the $s_i$.
All pencil eigenvalues lie in $(0,1]$ and their product is $\det M/\det G\ge\det M$ (Hadamard: $\det G\le1$). Gram-Schmidt
on the $P_{A^\perp}s_j$ gives the product form. $\square$

**Corollary 6.2 (single-basis container, local terms; complete).** For $A=H^\sigma_r$ (one basis, any $r<n/2$) and $s_j$ as above,
$\mu(H^\sigma_r,V_2)\ge2^{-\sum_{j\le m}\ell_\sigma(s_j)}$. Hence if $V_1\subseteq H^\sigma_r$ with $r\le n/30$ (e.g. all near-symmetric terms of
type $\sigma$ in S43700) and $\sum_j\ell_\sigma(s_j)\le\delta n$, then $\mathrm{cap}_{V_1+V_2}\le2^{\delta n+1}\big(2\cdot2^{-0.1023n}+\mathcal S(k)F^n\big)$.
*Proof.* $P_{A^\perp}=Q_\sigma$ is diagonal in the $\sigma$-basis, so by Cauchy-Binet $\det M=\sum_X|\det S_X|^2$ over $m$-sets $X$ of strings
outside $K_r$, with $S_X=(\langle x_\sigma|s_j\rangle)_{x\in X,j}$. Each column is $e^{i\theta_j}2^{-\ell_j/2}$ times entries in $\{0,\pm1,\pm i\}$, so
$\det S_X\in e^{i\theta}2^{-\sum\ell_j/2}\,\mathbb Z[i]$, and some $\det S_X\ne0$ because the $Q_\sigma s_j$ are independent. Then Lemma 2.1(a) with
$\mathrm{cap}_{H^\sigma_r}\le2\cdot2^{-D(\rho\|1-F)n}$ (Thm 1.2(b), one basis). $\square$
This covers $k=O(n/L)$ terms of $\sigma$-support dimension $\le L$, but says nothing for terms of large support, and the
three-basis container $U_r$ has no diagonal complement, so Cauchy-Binet does not apply to $\mu(U_r,\cdot)$ directly.

**Conjecture FF (Friedrichs floor; open).** There are $\delta<0.1023$ and $k(n)\ge n^{1+c}$ (ideally $k=o(n^2/\log n)$) such
that for $r\le n/30$ and every span $V_2$ of $k(n)$ stabilizer states, $\mu(U_r,V_2)\ge2^{-\delta n}$ for large $n$.
By Theorem 2.2, FF implies mixed LOWCAP for $k=o(n^2/\log n)$ (referee 04: not "at the same $k$" when $k(n)\ge n^2$), with $\eta=0.1023-\delta-o(1)$. Evidence: true for $k=1$ with
$\delta=2/30+o(1)$ (Thm 3.3); true for single-basis containers and local terms (Cor. 6.2); every one-term distance in
Prop. 6.1 that is nonzero is $\ge2^{-2r-2}$ when $A=U_r$, but the later distances in the product are to $U_r+\mathrm{span}(s_{<j})$,
which is not a container, and Lemma 3.1 does not apply to it. That is the gap.

### Hand-back

Verdict: mixed LOWCAP proved for $k=1$ (any $V_1$ of defect $\le n/240$); for $k\ge2$ reduced to one open geometric bound (FF). No counterexample.
(a) Proved (complete proofs above; cites S43700(3) as quoted in the S46260 proof, S4550, S2301/S2305, Prop. 3.8 of `README.md#03-agent-enumerators`):
- Thm 1.2/Cor 1.3 (proposed S46460): every stabilizer state of defect $\le J$ ($J\le n/64$) lies in the fixed container $U_r=\sum_\sigma H^\sigma_r$, $r=8J$;
  $\mathrm{cap}_{U_r}\le\frac{6}{1-2\epsilon_0}2^{-D(r/n\|1-F)n}$. So for $n\ge300$, lists of any length with defect $\le n/80$ capture $\le7\cdot2^{-0.0137n}$, and with
  defect $\le n/240$ capture $\le7\cdot2^{-0.1023n}$. Improves [[S46260]] (exponent $0.0176$, defect $\le n/80$ not covered).
- Lemma 2.1 (proposed S46461): $\mathrm{cap}_{A+B}\le2(\mathrm{cap}_A+\mathrm{cap}_B)/\mu(A,B)$, $\mu$ = Friedrichs gap; refined form 2.1(b), alignment Lemma 2.4.
- Thm 2.2 (proposed reduction S46464, assumes S46463, concludes S46465): $\mathrm{cap}_{V_1+V_2}\le2(\gamma_r+\mathcal S(k)F^n)/\mu(U_r,V_2)$.
- Thm 3.3 + Cor 3.4 (proposed S46462): for $n\ge60$, $r\le n/30$, every stabilizer $s\notin U_r$ has $\|P_{U_r^\perp}s\|^2\ge2^{-2r-2}$ (affine fraction
  Lemma 3.1 + uncertainty Lemma 3.2 + frame Lemma 1.1). Hence for $n\ge300$, defect $\le n/240$, one arbitrary term: $\mathrm{cap}_{V_1+\mathbb Cs}\le2^{-0.0356n+7}$.
- Prop 6.1 + Cor 6.2 (proposed S46466): $\mu(A,V_2)\ge\prod_j\mathrm{dist}^2(s_j,A+\mathrm{span}\,s_{<j})$; for a one-basis container,
  $\mu\ge2^{-\sum_j\ell_\sigma(s_j)}$ (Cauchy-Binet over $\mathbb Z[i]$), giving mixed LOWCAP when $V_1\subseteq H^\sigma_r$ and the extra terms have total
  $\sigma$-support dimension $\le\delta n$, $\delta<0.1023$.
(b) Barriers / no counterexample:
- Prop 4.1 (proposed S46467): symmetrisation fails at $k=1$: $s=|{+}\rangle^{n-m}|{-}\rangle^m$, $m=\lfloor(1-F)n\rfloor$, gives $\mathrm{cap}_{\Pi(V_1+\mathbb Cs)}=\Omega(n^{-1/2})$
  for every $V_1$, while the true capture is $\le2^{-0.0356n+7}$.
- Example 3.5: the gap can be $\le2^{-r-1}$ for one term, so the Friedrichs route pays $2^{\Theta(r)}$ and needs $2r/n<D(r/n\|1-F)$.
- Sec. 5: a counterexample needs $k\ge2$, $\mu(U_r,V_2)\le2^{-0.1023n+4}/\tau$ produced by cancellation between terms, and a vector
  of $V_2$ almost in $U_r$ aligned with $\hat a=P_{U_r}v/\|P_{U_r}v\|$ (Lemma 2.4). None found.
- Gap: Conjecture FF (proposed S46463): $\mu(U_r,V_2)\ge2^{-\delta n}$, $\delta<0.1023$, for $k$-term spans; mixed LOWCAP itself proposed as S46465 (open).
(c) Methods:
- container $U_r$ without symmetrisation (frame + binomial tails): proved (Cor 1.3)
- Friedrichs / Gram floor, one term: proved (Thm 3.3, Cor 3.4); $k\ge2$: open (reduced to FF, Thm 2.2)
- Friedrichs via Cauchy-Binet, one-basis container and local terms: proved (Cor 6.2); three-basis container: failed (no diagonal complement)
- symmetrisation of $V_1+V_2$: barrier (Prop 4.1)
- counterexample search (exact cancellations, AND decompositions, Hamming balls, terms aligned with $\hat a$): failed, none found
