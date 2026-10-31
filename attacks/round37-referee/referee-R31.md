# Round 37 referee batch R31

Cards: S4004, S4047, S4065, S4082, S4093, S4111.

Each card was read only up to `## History`. The only referee files opened are N01, N02 and N04, which are proof pointers of S4082, S4093 and S4111.

## Table

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S4004 | Correct | yes | Each move yields a decomposition with at most $\lvert I\rvert-r$ terms; the term form, the target restriction and $\lvert S\rvert\ge2k+1\ge k+2$ all checked; the end sum is a non-zero multiple of $D^{n_{\mathrm{term}}}_k$. |
| S4047 | Correct | yes | S3999(2) at $\mu=3$, $t=1$ applies to the deep proper family, which lies in the pool; S4046 and $\lvert L\rvert+\rho\le M$ give the first bound; size estimates re-derived, including $T_*\ge2k$. |
| S4065 | Correct | yes | S2669(2) at $E_{\mathrm{strat}}=\mathcal E_2$ plus the hypothesis gives $\delta\binom nk\le\lvert L\rvert D_k(T_*)$; the rate follows from S3906 at $e=2$ and $\binom nk\ge(n/k)^k$. |
| S4082 | Minor | yes | Webs, Moebius step, three displays and clause 4 all check for $k\ge2$. The setting allows $k\le1$, where S4060 does not apply; those cases follow at once from $\chi(W_n)=\lceil n/2\rceil$. |
| S4093 | Correct | yes | Smith on $\Omega_T^\circ$ with monotone $s$, Moebius over subsets of size $\ge2$, closure by S4170(3), and the clause 3 arithmetic all re-derived for every $\mu_0$, including $\bar e(4)=5$. |
| S4111 | Correct | yes | Clause 1 is S2562(1) on the flat $A_T$ with the meet law S2560(2); $d_T=0$ checked by hand; clause 2 adds two inequalities. |

## Clauses that stand

No card here is below Minor, so every clause of all six cards stands.

## `uses` corrections

- **S4004.** Invoked, not listed: S4000. Its clause 2 defines "decomposition" in the sealed text and gives the term form. Listed, never invoked: none.
- **S4047.** Invoked, not listed: S4041. The bound $\lvert L(\mathcal Q_R)\rvert+\rho\le M$ is sealed in S4041(2), not in S4046. Listed, never invoked: none.
- **S4065.** None.
- **S4082.** Listed, never invoked: S0425, S2243, S2260, S4240. The proof uses S2100(ii) directly and runs the Moebius step by hand, so none of the four is needed. Invoked, not listed: S0030, only for the repair at $k=1$.
- **S4093.** None. Z2 note section 3 cites S0052, which is refuted; S4170(3), in `uses`, gives the same step at $k\ge2$.
- **S4111.** None.

## Notes

**S4004.**
1. Drop-out: restrict the identity to $\mathcal Q$; zeros off $S'$ give $\mathbf 1_{\Lambda_k^{\lvert S'\rvert}}$. The deleted sum vanishes on $\mathcal Q$ because each $l\in D$ has $W_l\supseteq\mathcal Q$. A restricted term is $\tau_l\mathbf 1_{W_l\cap\mathcal Q}$ or $0$, of the same kind.
2. Contraction: $\lvert S'\rvert=\lvert S\rvert-k-1\ge k$ gives $\lvert S\rvert\ge2k+1\ge k+2$, so S4001, S4002 apply. $\gamma_l$ joins the coefficient.
3. End: at most $M-\sum r_i$ terms sum to $\mathbf 1_{\Lambda_k^{n_{\mathrm{term}}}}\ne0$, which is at least $\chi(D^{n_{\mathrm{term}}}_k)$ by S0001. Zero coefficients, $r=0$ and $m=0$ cause no trouble.

**S4047.**
1. Pool: a piece deleted at $D_j$ contains $\mathcal Q_j\supseteq\mathcal Q_R$, so it is full on $\mathcal Q_R$. Hence $F_{\mathrm{prop}}^{\mathrm{deep}}(\mathcal Q_R)$, computed in $[M]$, lies in the pool's $F_{\mathrm{prop}}^H(\mathcal Q_R)$, and S3999 applies to it.
2. $\alpha$ agrees with S3999(2) at $\mu=3$, $t=1$: $(\delta_0\binom31/\binom M1)^{1/k}$. $M\ge3$ is its hypothesis.
3. S4046 with cone $\le\delta_0\binom{n_R}k$ and the rest hypothesis gives $\delta_0\binom{n_R}k\le(\lvert L\rvert+\rho)D_k(T_*)\le MD_k(T_*)$.
4. $\binom{n_R}k\ge(n_R-k+1)^k/k!$ and $n_R\ge\alpha^Rn$ give the second display, with $\alpha^{Rk}=(3\delta_0/M)^R$.
5. Third display: $T_*\ge\lceil5k/2\rceil-1\ge2k$ gives $1-\frac{k-1}{n_R}\ge\frac12$, and $\delta_0(3\delta_0)^R\ge\delta_0^{R+1}$.

**S4065.**
1. Web behind S2669(2): depth $2$ on high flats, threshold $T(2)=a_N-1+\lceil5k/2\rceil$, matching S4060 at $e=2$. I took S2669 as refereed.
2. If $E_{\max}\le2$ then $\mathcal E_2=\emptyset$, and the claim still reads correctly.
3. $M=\chi$ gives $\chi\ge\lvert L\rvert$. $D_k(T_*)\le(1+T_*)^k$ and $T_*=O_k(\log n)$ give the rate; $n\ge2$ holds since $n\ge k\ge2$.

**S4082.**
1. Off $U_{\le T_*}\cup\mathrm{Ov}_{\mu_0+1}$: $\lvert T_{\mathrm{deep}}(x)\rvert\ne1$ (S2240(2)); triples lie in $\mathcal T_{2+1}$ (S4080(1)); sizes 3, 4 lie in $\mathcal S_4$ (S2400(1)).
2. Local step: $\varpi^2t_{\mathrm{deep}}$ is integral and $c$ solves the system over $\mathbb Q(i)$, so $f\in\varpi^{-2-\epsilon}R$. The bounds $s,s_{\mathbb R}$ hold for any $\mu_4$ or $\pm1$ matrix, so restricting rows is harmless.
3. On a level set $\tau_l/\tau_{l_1}$ is a constant of $\mu_4$ times $\pm1$. Scaling columns by those constants leaves $\epsilon$ fixed, and only then does the real case of S2100(ii) apply.
4. Level sets refine: $\lambda_l-\lambda_{l_1(T)}=(\lambda_l-\lambda_{l_1(Q)})-(\lambda_{l_1(T)}-\lambda_{l_1(Q)})$ is constant on $A_{Q,\bar b}$ for $T\subset Q$. So the three-stage subtraction has constant coefficients.
5. Displays: low web flats go in $\mathcal F$ with $\{A_l\}_{l\in L}$; S4060 at $e=4,5,6$ has $T=a_N-1+\lceil\frac k2(e+3)\rceil<T_*$. Counts $4$, $1$, $(4,8)$ are right.
6. Clause 4: the brackets are at most $\frac23M^3+\frac12M^2+M$ and $\frac13M^4+\frac23M^3+\frac12M^2+M$, so at most $3M^{\mu_0}$.
7. The slip: S2240's setting has no bound on $k$, but S4060 needs $k\ge2$, and S4170's Description shows closure fails at $k=1$.
8. Repair: at $k=1$, $M\ge\chi(W_n)=\lceil n/2\rceil$ (S0030) and $D_1(T_*)\ge5$ give each display and clause 4. At $k=0$, $M\ge1$ and $D_0=1$ suffice.

**S4093.**
1. $s(\rho)\le\bar e(\mu_0)$ for $\rho\le\mu_0$: read off at $\mu_0\le4$ (S2100(ii)); for $\mu_0\ge5$ by Z2 section 1. I rechecked the bordering: $N^{++}$ has last row $(0,\dots,0,-2a_1)$, so $v\mapsto(v,0)$ injects the cokernel of $N$. I also rederived $s(3)=3$ by hand.
2. Moebius: for fixed $l\in T^*$, summing $d_{l,T}$ over $l\in T\subseteq T^*$, $\lvert T\rvert\ge2$, leaves $f_l(T^*)$ only. Every $T'\subseteq T$ with $\lvert T'\rvert\ge2$ has $A_{T'}\ne\emptyset$, so $f_l(T')$ is defined. $\lvert T^*\rvert=1$ is excluded by S2240(2).
3. Clause 2: $G=\widetilde G_{\mathrm{hi}}$, $E=U_{\le T_*}\cup E_{\mathrm{ov}}\cup\bigcup\mathcal F_{\mathrm{lo}}^{\max}$, $a=a_N$ in S4170(3). A low $A_T$ lies in a maximal low flat, so low terms vanish off $E$.
4. Clause 3: left side at most $\sum_{j\le\mu_0}\binom{M'}j\le(M'+1)^{\mu_0}$. With $K=k/\mu_0>2$, $\epsilon<K/2-1$ gives $2+\epsilon<1+K/2<K$. $k>2\mu_0$ gives $k\ge3$, as S0622 needs.
5. "Modifying" is read as giving again an exact decomposition in the card's setting, with $M'\le\chi(D^n_k)+Cn^2$.

**S4111.**
1. S2562(1), second line, at the flat $A_T$; its range $1\le k\le n$ is the card's. $k=1$ checked directly: all $e_i\in A$ lie in one class when $0\notin A$, and in $C_0(A)$ when $0\in A$.
2. $s_0$ and $s_{\max}$ relations: S2560(2). Its proof uses directions only, so $\dim A_l=0$ is fine. A class of $A_T$ lies in one class of each $A_l$, zero or not.
3. $d_T=0$: left side at most $1$, and $D_{k-1}(0)=1$.
4. Clause 2: $\dim A_{l_1}=(\dim A_{l_1}-\dim A_{12})+(\dim A_{12}-\dim A_{123})+\dim A_{123}$.

## Flags outside the batch

- Any card stated "in the setting of S2240/S2400" with no $k\ge2$ that cites S4060 or S4170 drops that hypothesis, as S4082 does. At $k=1$ closure fails.
- Z2-note section 3, the Description of S4093, and the proof of route 19 Theorem 10.1 still cite refuted S0052. S4170 supplies each step at $k\ge2$, so only the prose is stale.
- S2562 states $1\le k$ while route 14 Theorem 3.1 states $k\ge2$; the card's proof omits the route's case $d_{\mathrm{rest}}<m$. The statement held in my checks.
- S2560 assumes $1\le d\le n$, but S2562 and its users apply the invariants at $d=0$. Harmless, not stated.
