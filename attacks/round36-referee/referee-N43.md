# Referee N43

Round 36, batch N43: S4190, S4192, S4196, S4110, S4113, S4114. All six are round 36 successors. I judged each card from its sealed Statement, its route file, `attacks/round36-referee/Y3-note.md` and the cards in `uses`, and wrote the verdicts below before opening any referee file. Section 6 records the later cross-check.

## 1. Verdict table

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S4190 | Correct | yes | Cramer table and normal forms rechecked row by row; no row is missing, phases, $\epsilon$, valuations and the real case all follow. |
| S4192 | Correct | yes | Row restriction, the Gram split, the $s=1$ case and the coset argument for $k>\lceil\log_2|T|\rceil$ all check; $|T|=5$ rests on S2161 and S2100(ii). |
| S4196 | Minor | yes | Inequality chain, arithmetic, Consequence and $k=5$ all check. Two repaired slips: $e^{\min}\le e$ needs S0101, unlisted; monotonicity of $s$ is not in sealed S2100. |
| S4110 | Correct | yes | Parseval, Markov, the Fourier split and the dichotomy all check; $\Delta\ge n$ is excluded by $B_k(n;n)=\binom nk$. |
| S4113 | Correct | yes | Counts follow from $e_i$, $e_i+e_j\in\mathrm{dir}(A)$; the degree floor is the one-line argument from $\Phi(y)=0$ off the layer. |
| S4114 | Correct | yes | Cells are disjoint; the mod $2$ Mobius sum reduces to $\widetilde B_S$; the high part is orthogonal to $\mathrm{RM}(k+a_N,n)$; S0047 applies. Clause 3 needs $\mu_0\ge2$ to be meaningful. |

## 2. Clauses that stand

No card here is Gap, Overclaimed, Wrong or Unverifiable, so every clause of all six stands.

## 3. `uses` corrections

- **S4190:** none missing. S2100 supplies vocabulary only (realised cell); no step rests on it.
- **S4192:** none.
- **S4196:** add S0101, invoked for $\varpi^et\in L_S(V')\Rightarrow e^{\min}(V',t)\le e$. S0041, S0100, S0620, S1620, S2100, S2102 are all invoked.
- **S4110:** none.
- **S4113:** none.
- **S4114:** S0004 is never invoked (the card uses $\mathbf 1_{\Lambda_k}$ and $D_k$ from S0041). S0001 is vocabulary only. Nothing missing.

## 4. Notes

**S4190.** Pointwise $t(x)=u(\omega(x))\tau_1(x)$, $u(\zeta)=b_1+b_2\zeta$, so $u(\omega(x))\in\{0\}\cup\mu_4$. For two values with ratio $w$, all ratios $u_2/u_1$ are covered: $w=-1$ with $u_2/u_1\in\{\pm1,\pm i\}$ or one $u_r=0$; $w=\pm i$ with $u_2/u_1\in\{1,-1,w,-w\}$ or one $u_r=0$. Valuations recomputed. Normal forms: at $(\frac{1-i}2,\frac{1+i}2)$, $u(1)=1$, $u(-1)=-i$, $u(i)=0$, $u(-i)=1-i$; at $(1,\varpi)$, $u(1)=2+i$, $u(-1)=-i$, $u(i)=i$, $u(-i)=2-i$. These give the sealed phases $(i,-i)$, $(-i,1)$. "Exactly one" holds because $\epsilon\in\{2,1,0\}$ is invariant under the $\kappa_l$ and the swap. The example $is_1+(1-i)s_2=(1,1)$ checks.

**S4192.** (1) If $y|_S\in\overline\Lambda_S$, then $\varpi^ey|_S=N_T|_Sf$ with $f\in R^T$, and $\ker(N_T|_S)=\ker N_T$ lifts this to $\Omega_T$. For characters, proportional columns share a linear part, so $\rho_T$ equals the number of distinct characters on $S$, and S0424 with $\Phi$ a coordinate bijection of $S$ gives $2\lceil\log_2\rho_T\rceil$. For $|T|=5$ and $\rho_T\le4$, the values $s(1..4)$ of S2100(ii) suffice. (2) I rederived both identities; $d_sD^{-1}\in R^{s\times s}$ gives the bound. (3) $k\ge1$ is automatic from $S\subsetneq F$. Last claim: a uniformly random $d$-subspace kills a fixed $\alpha\ne0$ with probability $\frac{2^{k-d}-1}{2^k-1}\le2^{-d}$, $\alpha_l\ne0$ by orthogonality, and $d<k$ gives a coset avoiding $x_*$.

**S4196.** Second inequality: S2102(b), first sentence, plus S0620 for $V'\subseteq\mathbb Q(i)^{2^n}$. I rechecked route 22 Theorem 2.1 and Corollary 2.2: flat cells of $W$ are disjoint from $H_\mu$, and $g_{\le\mu}=\varpi^et_0$ off $H_\mu$. Repair 1: S0101 gives $e^{\min}(V',t)=\min\{e:\varpi^et\in L_S(V')\}$. Repair 2, needed at $\mu\ge5$: for $N'$ attaining $s(\rho)$, with first column $c$, first row $r$, the $\mu_4$ matrix $\begin{pmatrix}N'&c\\r&-r_1\end{pmatrix}$ reduces to $N'\oplus(-2r_1)$, so $s(\rho+1)\ge s(\rho)$. Route 22's own bordering sentence is not a proof. First inequality: $D_k(T)\le(T+k)^k/k!$, $N\ge(n-k+1)^k/k!$, $a_N\le k\log_2n$, so $T_e+k\le k(\log_2n+\frac{e+5}2)$; this holds with no hypothesis on $e^{\min}$. Consequence: if $\mu<k/(2+\epsilon)$ then $\mu$ is bounded, so $L=\Theta((n/\log n)^k)$ beats $(\mu+1)(M+1)^\mu$; $\mu=0$ uses $2+\epsilon<k$. Case $k=5$: $L/2\le M^2+2M$ and $4+2\epsilon<5$.

**S4110.** $B_k(b;n)=[t^k](1+t^2)^m(1+t)^b$ matches sealed S2563(2) with $m=(n-b)/2$. Part 2: if the low maximum is empty, every $h\ne0$ is biased and the coefficient is $0$; likewise the high maximum at $\Delta=n$. Part 3 states $\Delta\ge0$ while Part 2 takes $\Delta\le n$: the hypothesis forces $\Delta<n$, since $b=n$ would give $\binom nk\le\frac\eta2\binom nk$. With $p=(N+1)/2^{n-d}$, $\eta\le p+(1-p)\frac\eta2$ gives $p>\frac\eta2$. The boundary example $n=3$, $k=1$, $\eta=1$, $\Delta=1$ checks in every display.

**S4113.** Clause 1: $Q_0(A)=\mathrm{span}\{e_i:i\in C_0(A)\}\subseteq A$. Clause 2: $\mathrm{Even}(C_v(A))\subseteq\mathrm{dir}(A)$ by S2560(1); weight on the coset is $k-r_0+|y\cap C_v(A)|$; the listed weights exhaust $2^{s_v-1}$ points. The case $d=0$, outside S2560's range $d\ge1$, is trivial: $s_0=0$ and every $s_v\le1$. Clause 3: if the active set were exactly $T$, then $\Phi(y)$ would equal the non-zero $T$-sum, against $y\notin\Lambda_k$. The Description's counterexamples concern S2568, not the sealed text, and I did not need them.

**S4114.** Clause 1: $x\in C_{T'}^H$ iff $T_H(x)=T'$, so cells are disjoint; $T_H(x)\ne\emptyset$ since $t(x)=1$ and no low piece is active. Clause 2: for $x\notin U_{\le T_0}\cup\mathrm{Ov}_{\mu_0+1}$ with $S=T_H(x)$, $\sum_{\emptyset\ne T'\subseteq S}\widetilde\Psi_{T'}(x)=\sum_{T''}2^{|S\setminus T''|}\widetilde B_{T''}(x)\equiv\widetilde B_S(x)=\mathbf 1_{\Lambda_k}(x)$, using S2621(1) on active cells and $x\notin\Lambda_k$ on inactive ones; $S=\emptyset$ gives $0$. High terms have degree at most $3(\mu_0-1)+k+a_N=T_0<\dim A_{T'}$ against $\mathrm{RM}(k+a_N,n)$, so $O\perp\mathrm{RM}(k+a_N,n)$. Low terms vanish off $\bigcup\mathcal F_{\mathrm{lo}}^{\max,*}$. Then $O\setminus U=\Lambda_k\setminus U$ and S0047 apply. $h$ is subadditive because evaluation on $U'\cup E$ factors through $\mathbb F_2^{U'}\oplus\mathbb F_2^{E}$. Real case: $\lambda_{l_0,j}=0$, so S2620(1) gives degree $2(|T'|-1)$. Clause 3: $\{l\}$ active iff $\widetilde B_{\{l\}}\equiv1$; S2621(3) gives the $c_l\notin\mu_4$ example. $\widetilde\Psi$ on a pair is defined only for $\mu_0\ge2$, so clause 3 implicitly has that scope; nothing needs repair.

## 5. Flags outside the batch

- **S2161, sealed Consequence:** at $\mu_B=4$ it claims $\varpi^4L_V\subseteq L_{B^{\rm cell}}$, but S2100's Description and route 22 Corollary 1.5(c) give $e(B^{\rm cell})=5$ on the 48 S0425 single-flat sets. Route 25 Theorem 1.4(3) has the same claim. S4192 uses only the first display of S2161, so it is unaffected. Not chased.
- **S2102:** still `refereed` as sealed, although (a)'s $e_4\le\bar e(4)=4$ is false and (b)'s last display is unproved at $\mu=4$ (N41). S4196 uses only the first sentence of (b).
- **S2100:** the monotonicity of $s$ is used by S4196 and others but is not in the sealed text, and route 22 Lemma 1.4's bordering sentence does not prove it. The proof is in N41's note on S2104 and in section 4 above.
- **S1620:** its clean inequality sits inside a conditional and after a ceiling. Users such as S4196 need the unconditional $N/D_k(T_e)\ge(\dots)^k$, which only its Description proves.
- **S2621:** the sealed text cites S2420 for the pivot bound, while `uses` lists S4090. The label is stale, the content is unaffected.
- **Route 14 versus S2563:** Lemma 4.1 of the route defines $B_k$ with $\lfloor n/2\rfloor$, the sealed card with $\lfloor(n-b)/2\rfloor$. The route's $B_k(\Delta_0;n)$ bounds should not be mixed with S4110.

## 6. Cross-check after the verdicts

After section 1 was written I opened only the passages of N04, N05, N38 and N41 on the roots S2564, S2568, S2623, S2122, S2104, S2165. They agree with every verdict here and changed none. Each successor's dropped clauses match those referees' lists, and their clause lists match each sealed successor. N41 gives the same bordering argument for $s$, so repair 2 of S4196 is already reachable from a proof pointer; repair 1, S0101, is not, so the verdict stays Minor. The referee citation on S2122 (N29) in S4190's Evidence was not opened: N1 of `Y3-note.md` and my own table cover the valuations.
