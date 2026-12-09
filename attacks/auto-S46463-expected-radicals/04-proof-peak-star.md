## Proof of S47701: peak uncertainty with $\Lambda_P(N)=O(\sqrt{N\log N})$, and FF for intermediate lists up to $k=o(n^2/\log n)$ (run 148)

Why this card: the referee of S47700 (`03-referee-S47700.md`) found that its part (a) is implied by the refereed [[S36750]], which already has the order $\sqrt{N\log N}$. But the peak bound [[S47580]] and the floor [[S47581]] still use the old $\Lambda$ of [[S36660]], and so they stop at $k\le n^{2-\epsilon}$. [[S36750]] cannot be quoted inside [[S47580]] directly: Step 3 of that proof has no face, carries an error term, and must choose one subflat for both. So the step is redone here, with Lemmas A-C of `02-proof-theorem-R-star.md` (checked by the referee).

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

**Size.** Let $r\le n/30$, $m\ge\beta n$ with $\beta>h(1/30)=0.21084\ldots$, and $k=k(n)=o(n^2/\log n)$. Then $\log_2(288k)\le3\log_2n$ for large $n$, so $\Lambda_P(k)\le8+144\sqrt{3k\log_2n}=o(n)$. Hence $\theta_P=2^{-(\beta-h(1/30))n+o(n)}$, and the floor is $1-2^{-\Omega(n)}$. More precisely, $k\le cn^2/\log_2n$ with $144\sqrt{3c}<\beta-h(1/30)$ already gives $\theta_P\le2^{-\Omega(n)}$. Example: lists of $k=o(n^2/\log n)$ products with at most $(1-\beta)n$ qubits in each Pauli eigenbasis, such as $|0\rangle^{n/3}|{+}\rangle^{n/3}|{+i}\rangle^{n/3}$ in any placement.

NORM-BASED (through [[S2303]](2)).
