# Referee batch N114 (round 36)

Date 2026-10-31. Cards: S4230, S4231, S4232, S4233, S4234, S4235. No History section was read. The referee files opened (N49, N63, N75, N85) are these cards' own proof pointers, and `attacks/round29-depth/09-referee-01.md` likewise. Private files were not opened. Each Statement was judged clause by clause against its pointers, and every step named below was rederived here, not taken from a pointer.

## 1. Table

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S4230 | Correct | yes | Every value rederived by hand (moments, weight, top forms, polar rank, Arf), no SAT. The optimal-decomposition clause follows from Cramer and reduction mod $\pi$. Exact $\chi$ values are S0371, in `uses`. |
| S4231 | Correct | yes | Both branches rechecked; $k=1$ now polynomial only. $e_T\ge0$ whenever $C_T$ meets the layer, and the case $C_T\cap\Lambda_k=\emptyset$ is S4171(1). Clause 3 rerun on $F_{x^*}$ with $E=\emptyset$. |
| S4232 | Correct | yes | S4171(1) gives $2^{-r}|A\cap\Lambda_k|^2\le\gamma_k$; S1640(b) is quoted exactly; clause 3 is S2360(2),(3) at $\|v\|=1$ with $1-\alpha\le1$; the $o(1)$ exponents check at fixed $k$. |
| S4233 | Correct | yes | Pointer's Cor `cor:beta2`. Transfer rederived: triangle inequality, ancilla projection, instrument averaging over $2^m$ teleportation branches, padding for $m>\tau$. $\delta'<1$ is exactly the condition $\epsilon<1-\delta$. |
| S4234 | Correct | yes | Clauses 1 to 4 rederived at every $k\ge2$; real $T$ survives because $D+k/2>T+1$ when $D>T$; uniform count checked in all cases of $(\epsilon',T)$, including $\epsilon'\ge3/5$ and $T<1$. |
| S4235 | Correct | yes | Clause 1 is S4234(4) by contradiction; clause 2 is S0101 with S4180; clause 3 by $\beta>0$; clause 4 is the per-$n$ dichotomy and needs no statement about (W) above $\theta=3/25$. |

## 2. Clauses that stand

Every card is Correct, so no list is needed: all clauses stand.

## 3. `uses` corrections

- **S4230.** None. S0371 and S4171(1) are both invoked; S0001, S0004 are the definitions.
- **S4231.** None. All four cards are invoked; S4171(1) serves clause 2 and the empty-cell case of clause 1.
- **S4232.** None.
- **S4233.** None. S0040 supplies $\chi_\delta$; the Euclidean-ball form is immediate from $\|\psi-P_S\psi\|^2=1-\|P_S\psi\|^2$.
- **S4234.** None. Route 02 Lemmas 2.1, 5.2 and Def 5.0 have no card and are covered by the `proofs` pointer.
- **S4235.** None. S0041 enters only as notation through S4234; keep it. Monotonicity of $\chi(T^{\otimes m})$ in $m$ has no card, and the two-line proof should stay in the Description.

## 4. Notes

**S4230.**
- $(5,2)$: on $\mathbb F_2^4$ the target is $q=x_1x_2+x_3x_4+1$, weight $10$. Two flats need $|A|+|B|-2|A\cap B|=10$; only hyperplane plus disjoint line survives, of degree $3$. $(6,3)$: $q$ on $\mathbb F_2^5$, weight $20$, same argument with a plane.
- $(6,2)$: $g_5=Q_5+\mathbf 1_{1^5}$, weight $15$, so one point flat $p$. If $p=1^5$: two flats give $Q_5$, rank $4$ forces two independent codimension-$2$ flats, weight $12\ne16$. If $p\ne1^5$: a line $L=\{p,1^5\}$ remains, a parallel line flat merges to a plane, and the same two-flat case fails.
- $(7,2)$, lower bound: $\Omega=J+I$ of rank $6$; with $t$ point flats, $L$ lines, $P$ planes, eliminating $T(p)$ gives $L+P\ge3$ at $t=1$ and $\ge2$ at $t=3$. Weight leaves $t=1$, $L+P=3$, one flat of dimension $d$ with $|A\cap\mathrm{supp}|\ge2^{d-1}+4=8,12,20,36$, against $D_2(d)=7,11,16,22$.
- $(7,3)$: $f=e_2+\mathbf 1_{1^6}$, weight $35$. $t=3$: no hyperplane lies in weights $\{2,3\}$, since it would have to avoid every $e_i$ and $0$. $t=1$, $p=1^6$: three flats give $e_2$; codimension $\ge3$ cancels only in parallel pairs (three flats weigh $\le24$), and three independent codimension-$2$ flats weigh $28\ne36$. $p\ne1^6$: $M_1$ forces lines; rank $6$ quadratics have weight $\ge28$, which kills two or three lines, and one line merges as before.
- $\kappa(3,3)$: $[a\ne0][b\ne0]=q+\mathbf 1_{(0,0)}$ with $q$ as at $(5,2)$; same argument. $\kappa(3,4),\kappa(4,4)$ by monotonicity and the product bound.
- Last clause: independence by optimality, Cramer over $\mathbb Z[i]$, Note 8b Prop 2. Only upper bounds on $\chi$ are needed for it.

**S4231.**
- Polynomial branch, any $k\ge1$: $\deg B_T\le2\rho_T+r_\lambda(T)$ on $A_T$ gives $\mathbf 1_{O_T}\perp\mathrm{RM}(D,n)$ with $D=\dim A_T-\deg B_T-1\ge k+a_T$; $O_T\setminus U_T=C_T\cap\Lambda_k$; S0047.
- 2-adic branch, $k\ge2$: $\dim A_T-a_T\ge\lceil\frac k2(e_T+3)\rceil$ gives $\lceil2(\dim A_T-a_T)/k\rceil+v(c_l)\ge3$, the hypothesis of S3783. Half-integer valuations over $\mathbb Q(\zeta_8)$ are harmless: 2 is totally ramified there, $v$ extends uniquely, and the pairing only needs right side of valuation $>0$.
- If $C_T$ meets the layer, $\sum_{l\in T}c_l\tau_l(x)=1$ forces $\min_lv(c_l)\le0$, so $e_T\ge0$. Negative $e_T$ occurs only with an empty closure claim.
- Clause 3: if $A_l\supseteq A_T$ for some $l\notin T$ then $C_T=\emptyset$, so $J_T$ catches every $l\notin T$ meeting $A_T$. $F_{x^*}$ is a flat in $C_T$; on it $\sum_{l\in T}c_l\tau_l=\mathbf 1_{F\cap\Lambda_k}$, and both branches contradict $x^*\notin\mathrm{cl}_k(\emptyset)$ above $d_{\mathrm{cap}}(T)$.
- Bound chain: $3\rho_T+m_T\le3|T|+M-|T|$ and $a_T\le a_N$.

**S4232.**
- Clause 1: basis $U|x\rangle|0^m\rangle$; $|\langle u|\mathbf 1_{\Lambda_k}\rangle|^2\le2^{-r}D_k(r)^2$. $\gamma_1=9/4$ at $r=2$.
- Clause 2: S1640(b) is stated for $d\ge k\ge1$ with $D_{k-1}$ the ball, which is the card's reading, and $\sigma$ the largest swap class.
- Clause 3 uses S2360's sealed first term $d\sqrt\alpha$, weaker than the route's $\sqrt{d\alpha}$, so it is safe. $\Lambda_S$ is inherited from S2360 by the explicit citation.
- Exponents: $d=o(\binom nk^{1/3})$ gives $d^{3/2}=o(\binom nk^{1/2})$; $d=o(\binom nk^{1/2})$ gives $\alpha=o(\binom nk^{-1/2})$.

**S4233.**
- Count: edge cases $kn\le2$ are Clifford, so $\tau=0$ and the $O$ is sound as $\epsilon\to1$. The circuit and synthesis facts are the pointer's literature citations.
- Teleportation: for $\|\phi-T^{\otimes m}\|\le\delta$, $\sum_x\|\Phi_x(\phi-T^{\otimes m})\|^2\le\delta^2$ over $2^m$ outcomes, and each branch has weight $2^{-m}$ on the target, so some branch has error $\le\delta$ after rescaling. It maps $r$ stabilizer terms to at most $r$.
- $m>\tau$: pad with $T$ gates on an ancilla $|0\rangle$, which act trivially. The pointer's "non-increasing" is a slip, as the card says.
- Implication: $\delta'=n^{-C}$, $m\asymp kn\log(kn^{1+C})$; for fixed $k$, $n=\tilde\Theta(m/k)$. Reduction: S0046 at $k=5$ gives the exact form of S0023, with monotonicity for all $m$.

**S4234.**
- Clause 1: $b$ may be complex; S4170(2) gives a $\mathbb Q(i)$ solution, low pieces vanish off $U$. Scaling by $m\varpi^{e}$, $m$ odd, lands in $\mathcal W_T$ with value of valuation exactly $e^*_T$.
- 2(i): $G(y)=\sum_hg_h\sum_{A_h\cap\{p_2=1\}}\tau_hp_1$, each term $v\ge\lceil2(D-a)/k\rceil-2$ with $D=\dim A_h>T$. Strictness against the threshold is $D+k/2>T+1$.
- 2(ii): $\hat G\in\varpi^{T+1}\mathbb Z[i]$ by S4170(1), second bound with a linear twist; 02 Lemma 5.2 applies with its $a$ at most ours, since $\mathrm{supp}\,G\setminus U\subseteq\Lambda\setminus U$.
- 2(iii): the sum over $\Phi\cap\{p_2=1\}$; an empty flat gives a zero term.
- Clause 3: $\nu_T(y)$ is finite by clause 1, so a $G$ attains it, and $a\le a_N$ transfers the threshold. Clause 4: $\epsilon'<3/5$, $T\ge1$ gives $32n^{5+\epsilon-5\epsilon'}$; otherwise $D_5(\lfloor T\rfloor)\le2$ and $2M=o(N)$ by $\epsilon<3$. Uniform in $T$ and in the decomposition.
- $\epsilon=3$ does fail (point pieces), so the range is needed.

**S4235.**
- Clause 1: (W) forces $T\ge0$, since $e^*_T\ge0$ and $\mathrm{thr}_T<0$ for $T<0$. For $\epsilon<0$ use $\epsilon=0$; $5\epsilon'<3$ gives S4234(4)'s range. $n_0$ is independent of $T$ and of $(V,B)$.
- Clause 2: $t\in L_V$ as $t$ is $0/1$; $L_B=L_S(V)$ gives $e(B,t)=e^{\min}(V,t)$ (S0101); $e^{\min}\le a_{\max}$ (S4180).
- Clause 3: $T+1\ge n^\beta$ with $\beta=\frac35-\epsilon'>0$ and $a_N\le5\log_2n+1$ give $\frac15n^\beta\le\frac25(T+1-a_N)-3$.
- Clause 4: $M<n^{2+\epsilon}$ gives $CM^\theta\le Cn^{(2+\epsilon)\theta_+}\le\frac15n^{3/5-\epsilon'_0}$ for $\theta\le0$ too, as $M\ge1$; clauses 3, 1 at $\epsilon'_0$ are legal since $\epsilon'$ is arbitrary in $(0,\frac35)$. Second sentence: $M\le N\le n^5$.
- Reduction fields: S0112 is clause 4(a), its conclusion is S0045. Sound.

## 5. Flags outside the batch

- S0371 is `proved`, unrefereed, with private pointers: S4230's exact pairs $(\rho_2,\chi)$ rest on it, though its Evidence says those cells are kernel-checked. S4230 stays effective `proved` at best.
- S2360's proof and `uses` cite S0303 for $\Lambda_S(P_{\mathcal C}v)\le d\|P_{\mathcal C}v\|$, but S0303 is the polynomial transfer. The real step is the stabilizer basis of the code (route 04, Sinha-Lovitz Lemma 3.1).
- $\Lambda_S$ is defined in no card that S2360 or S4232 cites; S2301 writes $\xi=\Lambda_S^2$.
- Note 8c Thm 6(2), `attacks/round30-structure/24-layer-cell-pruning.md` Thm 2.2 proof (S0052 at $k=1$) and `10-exact.md` Cor 10.2 keep the old wording; the cards flag this.
- S0045's Description still points at S0054 and S0043 for its reduction; S4234 and S0302 are the live citations.
