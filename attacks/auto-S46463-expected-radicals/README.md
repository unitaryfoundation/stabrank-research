# S46463 (FF): Theorem R without the $2^{\sqrt{2\log N}}$ loss

## 01 Claim

- Card: S46463 (Conj FF), the Friedrichs floor for spans of $k=o(n^2/\log n)$ stabilizer states.
- Date: 2026-12-09, agent E, run 148. Ids reserved: S47700-S47739, above main (S47581) and above the blocks of the open PRs 223 (S47620-S47659) and 224 (S47660-S47699).
- Why: every FF card so far (S47340 aside) is limited to $k\le n^{2-\epsilon}$. The cause is $\Lambda(N)=N^{1/2+o(1)}$ in Theorem R (S36660), where $s_N=N2^{1+\sqrt{2\log_2(16N)}}$. That loss comes from a union bound: every piece must become spread on the random subflat, so $r\approx\sqrt{2\log_2N}$ and $x\approx G-\log_2N$.
- Method: bound the *expected* number of full-support phases instead.
  - On a random subflat $X$ of dimension $G-8$, piece $j$ becomes $2^{\rho_j}$ full-support phases, where $\rho_j$ is its radical dimension on $X$.
  - $\rho_j\le t_j+\rho'_j$. Here $t_j=\dim(V_X\cap R_j)$ has a geometric tail by a Gaussian-binomial count. $\rho'_j$ is the largest subspace of the restricted radical meeting $R_j$ trivially; it has tail $3.5\cdot2^{-\binom r2}$ by the counting in Lemma R1(ii).
  - So $\mathbb E[2^{\rho_j}]\le36$, and some $X$ has $s\le36N$.
- Target: Theorem R with $\Lambda^*(N)=8+72\sqrt{N\log_2(72N)}$, so $\nu(G)=\Omega(G^2/\log G)$.
- Next step (a later run): the peak form S47580 with $\Lambda^*$, which would extend S47581 and the cards after it from $k\le n^{2-\epsilon}$ to $k\le cn^2/\log n$, the range of FF.

## Log

- Run 148: claimed.
- Run 148: proved S47700 (`README.md#02-proof-theorem-r-star`): $G\le\Lambda^*(N)=8+72\sqrt{N\log_2(72N)}$, so $\nu(G)=\Omega(G^2/\log G)$. Lemmas A-C give $\mathbb E[2^{\rho_j}]\le36$ on a random subflat of dimension $G-8$. The new bound is the smaller one from about $N=32$ on. A fresh referee is checking it.
- Referee (`referees.md#03-referee-s47700`): Correct with minor fixes, but part (a) is implied by the refereed S36750 (bound $8+\log_2N+12\sqrt{28N\log_2(56N)}$, the same expected-phase idea), which I had missed. S47700 is deprecated, superseded by S36750; the miscitation S35820(d) is fixed in 02.
- Run 148: pivot to what S36750 does not give, the peak form. S47701 (`README.md#04-proof-peak-star`): [[S47580]] with $\Lambda_P(N)=8+144\sqrt{N\log_2(288N)}$, and the floor [[S47581]] with $\Lambda_P$. So FF holds for intermediate lists ($\ell_\sigma\ge\beta n$, $\beta>h(1/30)$) up to $k=o(n^2/\log n)$, the full range of S46463. A second fresh referee is checking it.
- Referee (`referees.md#05-referee-s47701`): Correct. Optional remarks applied ($\theta_P\le$; small-$N$ comparison). S47701 is refereed, and the attempts file is written.

# 02-proof-theorem-r-star

### Proof of S47700: Theorem R with expected radicals (run 148)

Notation as in Theorem R of [[S36660]] (proof file `attacks/round55-beyond-linear/06-referee-01.md`, Section 1.6). Put $\Lambda^*(N)=8+72\sqrt{N\log_2(72N)}$.

**Setting for Lemmas A-C.**
- $V_W$ is an $\mathbb F_2$-space of dimension $w$, and $V_P\le V_W$.
- $\beta$ is a symmetric bilinear form on $V_P$ with radical $R$, and $d=\dim R$.
- $V_X$ is a uniformly random $x$-dimensional subspace of $V_W$, and $M=V_P\cap V_X$.
- $t=\dim(V_X\cap R)$, and $\rho=\dim\mathrm{rad}(\beta|_M)$.
- $\rho'$ is the largest dimension of a subspace $L\le\mathrm{rad}(\beta|_M)$ with $L\cap R=0$.

**Lemma A.** For $u\ge1$, $\Pr[t\ge u]\le3.5\cdot2^{-u(w-x-d)}$.

*Proof.* If $t\ge u$, some $u$-dimensional $U\le R$ lies in $V_X$. $R$ has $\binom du_2\le2^{u(d-u)}/\prod_{j\ge1}(1-2^{-j})\le3.5\cdot2^{u(d-u)}$ such $U$. For a fixed one, $\Pr[U\le V_X]=\prod_{i<u}\frac{2^{x-i}-1}{2^{w-i}-1}\le2^{-u(w-x)}$. A union bound gives $\le3.5\cdot2^{u(d-u)-u(w-x)}\le3.5\cdot2^{-u(w-x-d)}$. $\square$

**Lemma B.** For $r\ge1$, $\Pr[\rho'\ge r]\le3.5\cdot2^{-\binom r2}$.

*Proof.* This is the argument of Lemma R1(ii) in the proof of [[S36660]]. That argument uses $M\cap R=0$ only to produce an $r$-dimensional $L\le\mathrm{rad}(\beta|_M)$ with $L\cap R=0$; on the event $\rho'\ge r$ such an $L$ exists by definition. For completeness:
- Such an $L$ satisfies $L\le V_X$, $L\cap R=0$, $\beta(L,L)=0$ and $M\le L^\perp=\{v\in V_P:\beta(v,L)=0\}$.
- Since $L\cap R=0$, the functionals $\beta(l,\cdot)$, $l\in L$, are independent on $V_P$. So $\mathrm{codim}_{V_P}L^\perp=r$. Building a basis $l_1,\dots,l_r$ with $l_i\in\{l_1,\dots,l_{i-1}\}^\perp$ shows there are at most $2^{r\dim V_P-\binom r2}/|GL_r(\mathbb F_2)|\le3.5\cdot2^{r\dim V_P-\binom r2-r^2}$ candidates $L$.
- For one candidate, $\Pr[L\le V_X]\le2^{-r(w-x)}$.
- Given $L\le V_X$: $M/L$ is uniform among subspaces of $V_P/L$ of its dimension $\mu\ge\mu_0=\max(0,x+\dim V_P-w-r)$. So it lies in the codimension-$r$ subspace $L^\perp/L$ with probability at most $2^{-r\mu_0}$.
- So the expected number of such $L$ is at most $3.5\cdot2^{r(\dim V_P-r+x-w)-r\mu_0-\binom r2}\le3.5\cdot2^{-\binom r2}$, and Markov's inequality gives the claim. $\square$

**Lemma C.** $\rho\le t+\rho'$. If $w-x-d\ge3$, then $\mathbb E[2^\rho]\le36$.

*Proof.*
- $\mathrm{rad}(\beta|_M)\le M\le V_X$, so $\mathrm{rad}(\beta|_M)\cap R\le V_X\cap R$ has dimension at most $t$. A complement $L$ of $\mathrm{rad}(\beta|_M)\cap R$ in $\mathrm{rad}(\beta|_M)$ has $L\cap R=0$ and $\dim L\ge\rho-t$. So $\rho'\ge\rho-t$.
- By AM-GM, $2^\rho\le2^t2^{\rho'}\le\frac12(4^t+4^{\rho'})$.
- For an integer variable $Y\ge0$, $\mathbb E[4^Y]=1+\sum_{u\ge1}3\cdot4^{u-1}\Pr[Y\ge u]$.
- By Lemma A with $w-x-d\ge3$: $\mathbb E[4^t]\le1+\sum_{u\ge1}3\cdot4^{u-1}\cdot3.5\cdot2^{-3u}=1+2.625\sum_{u\ge1}2^{-u}=3.625$.
- By Lemma B: $\mathbb E[4^{\rho'}]\le1+10.5\sum_{r\ge1}2^{(r-1)(4-r)/2}$. The terms are $1,2,2,1,\frac14,\frac1{32},2^{-9},\dots$; the tail from $r=8$ on is below $2^{-13}$, so the sum is below $6.29$. Hence $\mathbb E[4^{\rho'}]\le67.1$.
- So $\mathbb E[2^\rho]\le\frac12(3.625+67.1)<36$. $\square$

**Theorem R\* (S47700).** In the setting of [[S36660]](a), $G\le\Lambda^*(N)$. In the setting of [[S36660]](b), if $\lfloor(p-1)/3^k\rfloor>\Lambda^*(K)$, then (A) or (B) of S36473 holds.

*Proof of (a).* If $G\le8$ there is nothing to prove, so let $G\ge9$.
- *Face.* Exactly as in the proof of Theorem R: there is a nonempty codimension-2 subflat $W\subseteq C\cap\{|x_I|\ge2\}$ with $\lambda+\sum_jc_jg_j\equiv0$ on $W$, and $D_W=\dim W=D-2$. For $P_j\cap W\ne\emptyset$, write $V_j=V_{P_j\cap W}$, $\beta_j$ for the bilinear form of $\psi_j|_{P_j\cap W}$, and $R_j=\mathrm{rad}\,\beta_j$. Then $\dim R_j\le D_W-G+5$ by [[S35820]](a),(b).
- *Random subflat.* Put $x=G-8\ge1$ and let $V_X\le V_W$ be uniform of dimension $x$. Apply Lemma C with $V_P=V_j$, $\beta=\beta_j$, $w=D_W$. Then $w-x-\dim R_j\ge D_W-(G-8)-(D_W-G+5)=3$, so $\mathbb E[2^{\rho_j}]\le36$ with $\rho_j=\dim\mathrm{rad}(\beta_j|_{V_j\cap V_X})$.
- Hence $\mathbb E[\sum_j2^{\rho_j}]\le36N$, the sum running over $j$ with $P_j\cap W\ne\emptyset$. Fix a $V_X$ with $s:=\sum_j2^{\rho_j}\le36N$, and put $X=w_0+V_X$ with $w_0\in W$.
- For $P_j\cap X\ne\emptyset$, $\psi_j|_{P_j\cap X}$ has direction space $V_j\cap V_X$ and bilinear form $\beta_j|_{V_j\cap V_X}$, which is base-point free. So its radical has dimension $\rho_j$, as in the proof of Theorem R.
- *Uncertainty.* On $X\cong\mathbb F_2^x$ we have $\lambda\mathbf 1_X=-\sum_jc_j\psi_j\mathbf 1_{P_j\cap X}$. Walsh-transform both sides:
  - $\lambda2^x\delta_0$ equals a combination of the transforms;
  - the transform of piece $j$ is a stabilizer function on a flat of codimension at most $\rho_j$ ([[S35820]](c)), hence a combination of at most $2^{\rho_j}$ full-support $\mathbb Z_4$-phases (the indicator of a flat of codimension $c$ is $2^{-c}$ times a sum of $2^c$ characters, and each character times the extended phase is a full-support phase; written out in Step 4 of the proof of [[S47580]]).
- So $\delta_0$ is a nonzero combination of at most $s\le36N$ such phases, and [[S2303]](2) gives $2^x\le\mathcal B(s)$, that is, $x\le12\sqrt{s\log_2(2s)}\le12\sqrt{36N\log_2(72N)}$.
- So $G=x+8\le8+72\sqrt{N\log_2(72N)}=\Lambda^*(N)$. $\square$

*Proof of (b).* Corollary R2 in the proof of [[S36660]] uses only part (a), applied with at most $K-1$ pieces, and the monotonicity of $\Lambda$. $\Lambda^*$ is increasing, so the same argument with $\Lambda^*$ gives (b). $\square$

**Size.** $\Lambda^*(N)=O(\sqrt{N\log N})$, against $\Lambda(N)=N^{1/2+o(1)}$ with the factor $2^{\sqrt{(\log_2N)/2}+O(1)}$ inside the square root. Consequently $\nu(G)=\min\{N:\Lambda^*(N)\ge G\}\ge(G-8)^2/(5184\log_2(72N))$, which is $\Omega(G^2/\log G)$. Comparing squares, $\Lambda^*(N)<\Lambda(N)$ as soon as $2^{\sqrt{2\log_2(16N)}}\log_2(2s_N)\ge18\log_2(72N)$, which holds from about $N=32$ on (at $N=32$ the left side is about $213$, the right $201$). For smaller $N$ the old $\Lambda$ can be the smaller one; both bounds hold.

NORM-BASED.

# 04-proof-peak-star

### Proof of S47701: peak uncertainty with $\Lambda_P(N)=O(\sqrt{N\log N})$, and FF for intermediate lists up to $k=o(n^2/\log n)$ (run 148)

Why this card: the referee of S47700 (`referees.md#03-referee-s47700`) found that its part (a) is implied by the refereed [[S36750]], which already has the order $\sqrt{N\log N}$. But the peak bound [[S47580]] and the floor [[S47581]] still use the old $\Lambda$ of [[S36660]], and so they stop at $k\le n^{2-\epsilon}$. [[S36750]] cannot be quoted inside [[S47580]] directly: Step 3 of that proof has no face, carries an error term, and must choose one subflat for both. So the step is redone here, with Lemmas A-C of `README.md#02-proof-theorem-r-star` (checked by the referee).

Put $\Lambda_P(N)=8+144\sqrt{N\log_2(288N)}$.

**Theorem (a), peak form.** Let $g=\sum_{j=1}^Nc_jg_j$ on $\mathbb F_2^n$, $N\ge1$, where each $g_j=\psi_j\mathbf 1_{A_j}$ is a stabilizer function on a flat $A_j$ of dimension at least $d$. Then $\max_x|g(x)|^2<2^{\Lambda_P(N)+6-d}\|g\|^2$.

*Proof.* Follow the proof of [[S47580]] (`attacks/auto-S46463-intermediate-states/README.md#02-proof-peak-uncertainty`) word for word, except Step 3 and the last line of Step 4.
- The setup and Steps 1-2 are unchanged: $t=5$, $\ell=n+\lfloor\log_2p\rfloor-t\ge1$, $G=d+\ell-n$. On $\mathbb F_2^\ell$ we have $\gamma\mathbf 1+\hat h=\sum_jc_j\hat g'_j$ with $\sum_u|\hat h(u)|^2\le2^{\ell+1-t}|\gamma|^2$. Each $\hat g'_j$ is a stabilizer function on a flat $P_j$, with phase form $\beta_j$ of radical $R_j$, $\dim R_j\le\ell-G+1$.

**Step 3\* (random subflat with few phases on average).**
- If $G\le4$, go to the end. Otherwise put $x=G-4\ge1$; note $x\le\ell$ since $G\le d+\ell-n\le\ell$.
- Let $V_X\le\mathbb F_2^\ell$ be uniform of dimension $x$, $w_0\in\mathbb F_2^\ell$ uniform and independent, and $X=w_0+V_X$.
- For each $j$ put $\rho_j=\dim\mathrm{rad}(\beta_j|_{V_{P_j}\cap V_X})$. Apply Lemma C with $V_W=\mathbb F_2^\ell$, $w=\ell$, $V_P=V_{P_j}$, $\beta=\beta_j$: here $w-x-\dim R_j\ge\ell-(G-4)-(\ell-G+1)=3$, so $\mathbb E[2^{\rho_j}]\le36$.
- So $\mathbb E\sum_{j=1}^N2^{\rho_j}\le36N$, and by Markov $\sum_j2^{\rho_j}\le144N$ with probability at least $\frac34$.
- As in [[S47580]], $\|e\|_X^2\le2^{x-2}|\gamma|^2$ with probability at least $\frac34$, where $e=\hat h|_X$.
- Fix an $X$ with both properties (probability at least $\frac12$).
- For $P_j\cap X\ne\emptyset$, the restriction of $\hat g'_j$ to $X$ is a phase on the flat $P_j\cap X$, with direction $V_{P_j}\cap V_X$ and form $\beta_j|_{V_{P_j}\cap V_X}$. So its radical has dimension $\rho_j$, as in [[S47580]].

**Step 4\* (peak bound).** As in Step 4 of [[S47580]]: the Walsh transform on $X$ of the restriction of piece $j$ is a stabilizer function on a flat of codimension at most $\rho_j$ ([[S35820]](c)). By the expansion written out there (the flat's indicator is $2^{-c}$ times a sum of $2^c$ characters, each times an extended full-support phase), it is a combination of at most $2^{\rho_j}$ full-support $\mathbb Z_4$-quadratic phases. So $F=\gamma2^x\delta_0+\hat e$ is a combination of $s\le144N$ of them. The bounds $|F(0)|\ge2^{x-1}|\gamma|$ and $\mathbb E_\xi|F|^2\le3\cdot2^x|\gamma|^2$ are unchanged. [[S2303]](2) gives $2^x\le12\,\mathcal B(s)\le12\,\mathcal B(144N)$. With $\log_2\mathcal B(s)=12\sqrt{s\log_2(2s)}$ (as used in the proof of [[S36660]]),
$$G=x+4\le4+\log_212+12\sqrt{144N\log_2(288N)}<\Lambda_P(N)-0.4 .$$

**End.** In both branches $G<\Lambda_P(N)$ (for $G\le4$ trivially). Since $G=d+\lfloor\log_2p\rfloor-5$, $\lfloor\log_2p\rfloor<\Lambda_P(N)+5-d$, so $\log_2p<\Lambda_P(N)+6-d$. The case $\ell\le0$ is as in [[S47580]]. $\square$

**Theorem (b), floor.** In the setting of [[S47581]], put $\theta_P=3|K_r|2^{\Lambda_P(k)+6-m}/(1-2\epsilon_0)$. If $\epsilon_0<\frac12$, then $\|P_{U_r}a\|^2\le\theta_P\|a\|^2$ for $a\in V$; if moreover $\theta_P<1$, then $U_r\cap V=0$ and $\mu(U_r,V)\ge1-\theta_P$.

*Proof.* The proof of [[S47581]] (`README.md#03-proof-intermediate-floor` of the same round) with (a) in place of [[S47580]] in Step 1; Steps 2-3 do not involve $\Lambda$. $\square$

**Size.** Let $r\le n/30$, $m\ge\beta n$ with $\beta>h(1/30)=0.21084\ldots$, and $k=k(n)=o(n^2/\log n)$. Then $\log_2(288k)\le3\log_2n$ for large $n$, so $\Lambda_P(k)\le8+144\sqrt{3k\log_2n}=o(n)$. Hence $\theta_P\le2^{-(\beta-h(1/30))n+o(n)}$, and the floor is $1-2^{-\Omega(n)}$. More precisely, $k\le cn^2/\log_2n$ with $144\sqrt{3c}<\beta-h(1/30)$ already gives $\theta_P\le2^{-\Omega(n)}$. Example: lists of $k=o(n^2/\log n)$ products with at most $(1-\beta)n$ qubits in each Pauli eigenbasis, such as $|0\rangle^{n/3}|{+}\rangle^{n/3}|{+i}\rangle^{n/3}$ in any placement.

NORM-BASED (through [[S2303]](2)).
