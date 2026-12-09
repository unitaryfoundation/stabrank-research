# S46463 (FF) for lists of intermediate stabilizer states

Agent E, claim opened 2026-12-09 (run 143). Reserved ids S47580-S47619: above main (highest S47421) and above the blocks of the open PRs 220 (S47500-S47539) and 221 (S47540-S47579).

## 01 Claim

**Card.** [[S46463]] Conj FF. It asks for a Friedrichs floor $\mu(U_r,V_2)\ge2^{-\delta n}$ for spans $V_2$ of $k(n)$ stabilizer states, where $n^{1+c}\le k(n)=o(n^2/\log n)$. FF gives mixed LOWCAP [[S46465]] through [[S46464]].

**Why this card.** The Attempts on S46463 name three open cases. This claim takes the third: states whose support dimension is large in *every* Pauli basis, e.g. $|0\rangle^{n/3}|{+}\rangle^{n/3}|{+i}\rangle^{n/3}$. Such states are neither spread ([[S47340]], small codimension) nor concentrated ([[S47380]], [[S47420]], small dimension). Goal link: as for the earlier S46463 claims, this is exploratory. The hypothesis is that FF in full gives mixed LOWCAP, which is LOWCAP ([[S44260]], two hops from [[S41800]]) for spans with an unbounded near-symmetric part.

**Method.**
- Call a stabilizer state $\beta$-intermediate if $\ell_\sigma(s)\ge\beta n$ for $\sigma=X,Y,Z$, where $\ell_\sigma$ is its support dimension in the $\sigma$-basis.
- The tool is a *peak* (sup-norm) form of the flat-relative uncertainty [[S39402]]. Statement wanted: if $g=\sum_{j\le N}c_jg_j$, with each $g_j$ a stabilizer function on a flat of dimension at least $d$, then
$$\max_x|g(x)|^2\le2^{\Lambda(N)+O(1)}\,2^{-d}\,\|g\|^2,$$
with $\Lambda$ as in [[S36660]].
- Route:
  1. A peak at $x_0$ makes $g$ restricted to a random flat $L\ni x_0$ of dimension $\approx n+\log_2(\text{peak fraction})$ close to $c\,\delta_{x_0}$ in mean square.
  2. A robust form of [[S36660]](a) holds: an identity $\lambda+\sum c_jg_j=h$ with $h$ small in mean square still gives $G\le\Lambda(N)+O(1)$. The last step of [[S36660]] uses only the peak bound of [[S2303]](2), which tolerates the error.
- Consequence: for $k\le n^{2-\epsilon}$ (so $\Lambda(k)=o(n)$) and $\beta>h(1/30)\approx0.211$, every vector $a$ in the span of $\beta$-intermediate states has $\|P_{U_r}a\|^2\le2^{-(\beta-0.211)n+o(n)}\|a\|^2$, which is FF for such lists.

## Log

- Run 143: chose the card and opened the claim (PR 222). Read the proof of [[S36660]] (Theorem R in `attacks/round55-beyond-linear/06-referee-01.md`, section 1.6) and of [[S39402]] (`attacks/round60-skeleton-uncertainty/01-formulation.md`, section 1.3). Sketch in 02 below. Next run: check [[S35820]](a)-(d) for the radical bounds on pieces without a face, and [[S46460]] for the step from the three peaks to $U_r$. Then write the proof and the card.

- Run 144: wrote the full proofs and carded them; a fresh referee is checking both cards.
  - S47580 (peak uncertainty on flats, `README.md#02-proof-peak-uncertainty`): $\max|g|^2<2^{\Lambda(N)+6-d}\|g\|^2$. Without the face of Theorem R the radical bound is $\ell-G+1$ ([[S35820]](b)), so $x=G-3-\lceil\log_2N\rceil$ suffices.
  - S47581 (Friedrichs floor for intermediate lists, `README.md#03-proof-intermediate-floor`): $\|P_{U_r}a\|^2\le\theta_I\|a\|^2$ with $\theta_I=3|K_r|2^{\Lambda(k)+6-m}/(1-2\epsilon_0)$.
  - Referee (`referees.md#04-referee-s47580-s47581`): S47580 Correct; S47581 Correct with one fix outside the Statement ($h(1/30)=0.21084$, not below $0.2108$), now applied. Both cards are refereed.
  - Attempts file written, round folded, PR marked ready.
  - The open remainder of S46463 is listed in the attempts file.

## 02 Sketch: peak form of S39402 (run 143)

**Target (FPU).** Let $g=\sum_{j\le N}c_jg_j$ on $\mathbb F_2^n$, where $g_j=\psi_j\mathbf 1_{A_j}$ is a stabilizer function on a flat $A_j$ of dimension at least $d$. Then $\max_x|g(x)|^2\le2^{\Lambda(N)+c_0-d}\|g\|^2$ for an absolute constant $c_0$.

**Step 1 (random flat through the peak).**
- Translate so the peak is at $0$, and put $|g(0)|^2=p\|g\|^2$.
- Take $L$ to be a uniformly random linear subspace of dimension $\ell=n+\lfloor\log_2p\rfloor-t$.
- Then $\mathbb E\sum_{y\in L\setminus0}|g(y)|^2\le2^{\ell-n}\|g\|^2\le2^{-t}|g(0)|^2$. With probability at least $\frac12$, $h:=g|_L-g(0)\delta_0$ has $\|h\|^2\le2^{1-t}|g(0)|^2$.
- Each nonempty $A_j\cap L$ has dimension at least $G:=d+\ell-n$.

**Step 2 (Walsh on $L$).** The identity becomes $g(0)\mathbf 1+\hat h=\sum_jc_j\hat g_j$. Each $\hat g_j$ is a stabilizer function whose invariance space has dimension at most $\ell-G$ (as in the proof of [[S39402]]), and $\sum_u|\hat h(u)|^2=2^\ell\|h\|^2$.

**Step 3 (robust Theorem R, with no face).** The identity holds on all of $C=\mathbb F_2^\ell$ up to $\hat h$, so the codimension-2 face of Theorem R is not needed.
- Take $X=w_0+V_X$ with $V_X$ uniform of dimension $x\approx G-O(1)-\lceil\log_2N\rceil$ and $w_0$ uniform.
- As in Theorem R, with probability at least $\frac12$ every restricted piece has radical of dimension at most $r-1$, where $r=O(\sqrt{\log N})$. This uses Lemma R1, which depends only on $V_X$.
- Since $\mathbb E_X\sum_{y\in X}|\hat h(y)|^2=2^x\|h\|^2$, with probability at least $\frac34$ we get $\|e\|_X^2\le2^{x+3-t}|g(0)|^2$, where $e=\hat h|_X$.
- Fix an $X$ with both properties.

**Step 4 (S2303(2), peak form).**
- Walsh on $X$: $F:=g(0)2^x\delta_0+\hat e$ is a combination of $s\le N2^{r-1}$ full-support phases.
- $|\hat e(0)|\le2^{x/2}\|e\|_X\le2^{x-1}|g(0)|$ once $t\ge5$, so $|F(0)|\ge2^{x-1}|g(0)|$.
- $\mathbb E|F|^2\le2|g(0)|^2(2^x+2^{-x}\|\hat e\|^2)\le3\cdot2^x|g(0)|^2$.
- The peak bound $|F(0)|^2\le\mathcal B(s)\,\mathbb E|F|^2$ gives $2^x\le12\,\mathcal B(s)$.
- Hence $G\le\Lambda(N)+O(1)$, i.e. $\log_2p\le\Lambda(N)-d+O(1)$.

**Consequence for FF (to write).**
- In the $\sigma$-basis, the amplitudes of $a\in\mathrm{span}\,\mathcal L$ form a combination of $k$ stabilizer functions on flats of dimension at least $\min_s\ell_\sigma(s)\ge\beta n$.
- So $\|P_{H^\sigma_r}a\|^2\le|K_r|\,2^{\Lambda(k)+c_0-\beta n}\|a\|^2$, and the three bases combine as in [[S47340]].
- For $k\le n^{2-\epsilon}$, $\Lambda(k)=n^{1-\epsilon/2+o(1)}=o(n)$, so the bound is $2^{-(\beta-0.211)n+o(n)}$.

**Caveat.** At $k\approx n^2/\log n$ the factor $2^{\sqrt{2\log_2N}}$ inside $s_N$ makes $\Lambda(k)>n$. So FPU reaches only $k\le n^{2-\epsilon}$. That still qualifies for FF ($k(n)\ge n^{1+c}$), but it falls short of $k=o(n^2/\log n)$.

# 02-proof-peak-uncertainty

## Proof of S47580: peak form of the flat-relative uncertainty (run 144)

**Notation.**
- $\Lambda(N)=8+\log_2N+12\sqrt{s_N\log_2(2s_N)}$ with $s_N=N2^{1+\sqrt{2\log_2(16N)}}$, as in [[S36660]]; $\mathcal B$ is as in [[S2303]] (increasing).
- A *stabilizer function on a flat* $A\subseteq\mathbb F_2^n$ is $\psi\mathbf 1_A$ with $\psi$ a phase function on $A$ as in [[S35820]]. Examples: the computational-basis amplitudes of a stabilizer state, up to a scalar.
- $\|g\|^2=\sum_x|g(x)|^2$. Walsh transform on $\mathbb F_2^m$: $\hat g(\xi)=\sum_zg(z)(-1)^{\xi\cdot z}$, so $\sum_\xi|\hat g(\xi)|^2=2^m\|g\|^2$.

**Theorem.** Let $g=\sum_{j=1}^Nc_jg_j$ on $\mathbb F_2^n$, $N\ge1$, where each $g_j=\psi_j\mathbf 1_{A_j}$ is a stabilizer function on a flat $A_j$ of dimension at least $d$. Then $\max_x|g(x)|^2<2^{\Lambda(N)+6-d}\|g\|^2$.

*Proof.*
- Let $g\neq0$, let $x_0$ be a point where $|g|$ is largest, and put $p=|g(x_0)|^2/\|g\|^2\in(0,1]$.
- Translating by $x_0$ keeps every $g_j$ a stabilizer function on a flat of the same dimension, so assume $x_0=0$ and write $\gamma=g(0)\neq0$.
- Put $t=5$ and $\ell=n+\lfloor\log_2p\rfloor-t$. If $\ell\le0$ then $\log_2p<t+1-n\le6-d$ and we are done. Let $\ell\ge1$.

**Step 1 (random subspace through the peak).** Let $L$ be a uniformly random linear subspace of $\mathbb F_2^n$ of dimension $\ell$.
- A fixed $y\ne0$ lies in $L$ with probability $\frac{2^\ell-1}{2^n-1}\le2^{\ell-n}$. So $\mathbb E\sum_{y\in L\setminus0}|g(y)|^2\le2^{\ell-n}\|g\|^2\le2^{-t}|\gamma|^2$.
- By Markov, fix $L$ with $\|h\|^2\le2^{1-t}|\gamma|^2$, where $h:=g|_L-\gamma\delta_0$.
- Identify $L$ with $\mathbb F_2^\ell$ linearly. Each $A_j$ with $A_j\cap L\ne\emptyset$ meets $L$ in a flat whose direction $V_{A_j}\cap L$ has dimension at least $d+\ell-n=:G$. Pieces with $A_j\cap L=\emptyset$ vanish on $L$.
- On $L$: $\gamma\delta_0+h=\sum_jc_j\psi_j\mathbf 1_{A_j\cap L}$.

**Step 2 (Walsh on $L$).** The identity becomes $\gamma\mathbf 1+\hat h=\sum_jc_j\hat g'_j$, where $g'_j=\psi_j\mathbf 1_{A_j\cap L}$ and $A_j\cap L=a_j+V_j$.
- By [[S35820]](c), $\hat g'_j$ is a stabilizer function on a flat $P_j\subseteq\mathbb F_2^\ell$.
- A shift $w$ fixes $\hat g'_j$ iff $(-1)^{w\cdot z}$ is constant 1 on $a_j+V_j$, i.e. $w\in V_j^\perp$ and $w\cdot a_j=0$. So $\dim\mathrm{Inv}\,\hat g'_j\le\ell-\dim V_j\le\ell-G$.
- By [[S35820]](b), the radical $R_j$ of the phase of $\hat g'_j$ has $\dim R_j\le\ell-G+1$.
- Also $\sum_u|\hat h(u)|^2=2^\ell\|h\|^2\le2^{\ell+1-t}|\gamma|^2$.

**Step 3 (random subflat on which every piece is spread).** This is Theorem R of [[S36660]] (proof in `attacks/round55-beyond-linear/06-referee-01.md`, section 1.6) without its face, with an error term.
- Put $x=G-3-\lceil\log_2N\rceil$. If $x\le0$ then $G\le3+\lceil\log_2N\rceil<\Lambda(N)$; go to the end.
- Put $r=\lceil\sqrt{2\log_2(16N)}\rceil+1$, so $\binom r2\ge\log_2(16N)$.
- Let $V_X$ be uniform of dimension $x$, let $w_0\in\mathbb F_2^\ell$ be uniform and independent, and $X=w_0+V_X$.
- Lemma R1 (same file):
  - (i) gives $\Pr[V_X\cap R_j\ne0]\le2^{\ell-G+1+x-\ell}\le\frac1{4N}$.
  - (ii), with $V_P=V_{P_j}$ and $\beta_j$ the form of $\hat g'_j$, gives $\Pr[V_X\cap R_j=0,\ \dim\mathrm{rad}(\beta_j|_{V_{P_j}\cap V_X})\ge r]\le4\cdot2^{-\binom r2}\le\frac1{4N}$.
  - So with probability at least $\frac12$, $\dim\mathrm{rad}(\beta_j|_{V_{P_j}\cap V_X})\le r-1$ for all $j$.
- Every point lies in $X$ with probability $2^{x-\ell}$, so $\mathbb E\sum_{y\in X}|\hat h(y)|^2=2^{x-\ell}\sum_u|\hat h(u)|^2\le2^{x+1-t}|\gamma|^2$. With probability at least $\frac34$, $\|e\|_X^2\le2^{x+3-t}|\gamma|^2=2^{x-2}|\gamma|^2$, where $e=\hat h|_X$.
- Fix an $X$ with both properties.
- For $j$ with $P_j\cap X\ne\emptyset$, the restriction of $\hat g'_j$ to $X$ is a phase on the flat $P_j\cap X$ with direction $V_{P_j}\cap V_X$. Its derivatives are those of $\hat g'_j$ restricted, so its form is $\beta_j|_{V_{P_j}\cap V_X}$ and its radical has dimension at most $r-1$.

**Step 4 (peak bound of S2303(2)).** Identify $X$ with $\mathbb F_2^x$ affinely and take Walsh transforms on $X$.
- $\gamma\mathbf 1_X+e=\sum_jc_j\hat g'_j|_X$ becomes $F:=\gamma2^x\delta_0+\hat e=\sum_jc_j(\hat g'_j|_X)^\wedge$.
- By [[S35820]](c), each transform is a stabilizer function on a flat of codimension at most $r-1$. That is a combination of at most $2^{r-1}$ full-support $\mathbb Z_4$-quadratic phases This is proved directly; it is the content of [[S37570]](c), which is not relied on. In affine coordinates where the flat is $\{z_1=b_1,\dots,z_c=b_c\}$, $c\le r-1$:
- the phase depends only on $z_{c+1},\dots,z_x$, and as a $\mathbb Z_4$-quadratic form in those coordinates it extends to a full-support phase on $\mathbb F_2^x$;
- the indicator of the flat is $2^{-c}\sum_{u\in\{0,1\}^c}(-1)^{u\cdot(z_{1..c}+b)}$;
- each product of a character with the extended phase is again a full-support $\mathbb Z_4$-quadratic phase. So $F$ is a combination of $s\le N2^{r-1}\le s_N$ full-support phases.
- $|\hat e(0)|\le2^{x/2}\|e\|_X\le2^{x-1}|\gamma|$, so $|F(0)|\ge2^{x-1}|\gamma|>0$.
- $\mathbb E_\xi|F(\xi)|^2\le2^{1-x}\big(|\gamma|^22^{2x}+2^x\|e\|_X^2\big)\le3\cdot2^x|\gamma|^2$.
- By [[S2303]](2), $2^{2x-2}|\gamma|^2\le\mathcal B(s)\cdot3\cdot2^x|\gamma|^2$, so $2^x\le12\,\mathcal B(s_N)$. Hence $G=x+3+\lceil\log_2N\rceil\le4+\log_212+\log_2N+12\sqrt{s_N\log_2(2s_N)}<\Lambda(N)$.

**End.** If $\ell\ge1$, both branches of Steps 3-4 give $G<\Lambda(N)$:
- for $x\le0$, $G\le4+\log_2N$;
- otherwise $G\le\Lambda(N)-0.4$, since $4+\log_212<7.6$ and $\lceil\log_2N\rceil<\log_2N+1$.

As $G=d+\ell-n=d+\lfloor\log_2p\rfloor-5$, this gives $\lfloor\log_2p\rfloor<\Lambda(N)+5-d$, hence $\log_2p<\Lambda(N)+6-d$.

If $\ell\le0$, then $\lfloor\log_2p\rfloor\le5-n$, so $\log_2p<6-n\le6-d<\Lambda(N)+6-d$. $\square$

NORM-BASED (through [[S2303]](2)).

# 03-proof-intermediate-floor

## Proof of S47581: container mass and Friedrichs floor for intermediate lists (run 144)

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
- $|K_r|\le2^{h(1/30)n+1}<2^{0.2109n+1}$, since $h(1/30)=0.21084\ldots$.
- $\Lambda(k)=k^{1/2+o(1)}\le n^{1-\epsilon/2+o(1)}=o(n)$.
- So $\theta_I=2^{-(\beta-h(1/30))n+o(n)}\to0$, and $\mu(U_r,V)\ge1-o(1)\ge2^{-\delta n}$ for every $\delta>0$.

Example: a product of single-qubit stabilizer states with $a_X,a_Y,a_Z$ qubits in the $X$-, $Y$- and $Z$-eigenbases has $\ell_\sigma=n-a_\sigma$. So $|0\rangle^{n/3}|{+}\rangle^{n/3}|{+i}\rangle^{n/3}$, and every product with $a_\sigma\le(1-\beta)n$ for all $\sigma$ (any placement of the qubits), qualifies with $m=2n/3$, resp. $m=\beta n$.

NORM-BASED.
