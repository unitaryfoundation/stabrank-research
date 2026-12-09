# Proof of S47580: peak form of the flat-relative uncertainty (run 144)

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
- By [[S35820]](c), each transform is a stabilizer function on a flat of codimension at most $r-1$. That is a combination of at most $2^{r-1}$ full-support $\mathbb Z_4$-quadratic phases (write the flat's indicator as $2^{-c}$ times a sum of $2^c$ characters and extend the phase, as in [[S37570]](c)). So $F$ is a combination of $s\le N2^{r-1}\le s_N$ full-support phases.
- $|\hat e(0)|\le2^{x/2}\|e\|_X\le2^{x-1}|\gamma|$, so $|F(0)|\ge2^{x-1}|\gamma|>0$.
- $\mathbb E_\xi|F(\xi)|^2\le2^{1-x}\big(|\gamma|^22^{2x}+2^x\|e\|_X^2\big)\le3\cdot2^x|\gamma|^2$.
- By [[S2303]](2), $2^{2x-2}|\gamma|^2\le\mathcal B(s)\cdot3\cdot2^x|\gamma|^2$, so $2^x\le12\,\mathcal B(s_N)$. Hence $G=x+3+\lceil\log_2N\rceil\le4+\log_212+\log_2N+12\sqrt{s_N\log_2(2s_N)}<\Lambda(N)$.

**End.** If $\ell\ge1$, both branches of Steps 3-4 give $G<\Lambda(N)$:
- for $x\le0$, $G\le4+\log_2N$;
- otherwise $G\le\Lambda(N)-0.4$, since $4+\log_212<7.6$ and $\lceil\log_2N\rceil<\log_2N+1$.

As $G=d+\ell-n=d+\lfloor\log_2p\rfloor-5$, this gives $\lfloor\log_2p\rfloor<\Lambda(N)+5-d$, hence $\log_2p<\Lambda(N)+6-d$.

If $\ell\le0$, then $\lfloor\log_2p\rfloor\le5-n$, so $\log_2p<6-n\le6-d<\Lambda(N)+6-d$. $\square$

NORM-BASED (through [[S2303]](2)).
