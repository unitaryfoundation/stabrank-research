# Referee R16 (round 35)

Batch: S3102, S3104, S3105, S3106 (route 41); S3120-S3125 (route 42).

## Verdicts

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S3102 | Overclaimed | no | "Any threshold $T$" is false (2-point flats, $T=0$); proved only at $T=T_*$, $T_*^{(2)}$ with Hilbert $h$, by repair via route 26 Thm 3.1. Route's $\Delta_T$ step and S2668 citation fail. |
| S3104 | Gap | unknown | S3103 bounds $|\mathcal E\cap\Lambda_7|$; S3102 needs Hilbert $h_{\mathcal E}(7)$, which can be $\ge N$ when the first is 0. Closure-to-containment is missing. Rest of the reduction checks. |
| S3105 | Overclaimed | unknown | S2624 at threshold $5+\bar e$ gives $\mathrm{Ov}_{\mu_0+1}(v_\varpi\le-1)$, not $H_{\ge3}$; $\bar e_{\mathrm{acell}}(7)\le6$ contradicts S2260 (8); removing $2^{j-1}$ via S2623(1) is a non sequitur. Parts 2, 3 inherit. |
| S3106 | Overclaimed | unknown | $H_{\mathrm{deep}}$ undefined. Route's $H_{\ge3}$ at $a_N+17$ leaves defects with shallow third pieces uncovered; S2803/S2805 give only $H_{\mathrm{deep}}=\{v_\varpi\le-1\}$, where Part 1 holds. Part 2 arithmetic fine. |
| S3120 | Overclaimed | no | (1), (2) correct. On the deep branch a shallow piece can contain $x_i$ (Ex A), so $W_{l'}\cap\Lambda_1\ne\emptyset$. $F_*(T)\subseteq A_T^{(k)}$ is false. $C_T^H$ branch otherwise Correct. |
| S3121 | Overclaimed | no | $u_i\ne0$ fails for shallow $l'$ on the deep branch; strict $<\binom p3$ fails at $p=3$. $C_T^H$ branch true; route's tripartite proof unjustified, repaired here. |
| S3122 | Overclaimed | no | (1), (2) correct. (3) needs $d_{\mathrm{sf}}(|T|+1)\ge T_*$, dropped from the card: false with vacuous hypothesis and $d_{\mathrm{sf}}=0$. With it (3) holds; skipped case $p-1<r_T+2$ repaired. |
| S3123 | Overclaimed | no | (1), (3) and the covering in (2) correct. Codimension $\ge2$ for $l'\in H\setminus T$ fails for shallow $l'$ on the deep branch (Ex A, codimension 0); S2844 has $H_{\mathrm{deep}}\setminus T$. |
| S3124 | Minor | no | (1), (3) correct, Erdos-Rado proof checked. In (2) the link $9(p-1)(p-2)/(2p^2)\ge3$ is false for $5\le p\le8$; $N_{\mathrm{ext}}\ge3$ holds by integrality. |
| S3125 | Wrong | no | (2) refuted by Ex B: cube minus decision-tree subcubes, $T=\{l\}$, no $(\mu_0+1)$-cells, $p_{\max}\ge n-k+1\gg O(\log nM)$. Induction confuses $p_{\max}$ with $\dim(A_{T'}\cap F_p)$. (1) sum drops off-layer defects. |

## Notes per card

Common facts used below. $h_S(k)=\dim E_k(S)$ is the Hilbert function (S0047; route 26 §4; `round24-k5/04-slack.md` Thm 4.2), so closure gives $N\le h_{U\cup E}(k)$, not $\Lambda_k\subseteq U\cup E$. S0052's proof runs verbatim with an exception set: if a depth-$\le e$ web on flats of dimension $>T$ equals $\mathbf 1_{\Lambda_k}$ off $U\cup E$, then $\Lambda_k\subseteq\mathrm{cl}_k(U\cup E)$ for $T\ge a_N-1+\lceil\frac k2(e+3)\rceil$. The sealed S2802, S2803, S2805 are written for $f|_{\Lambda_k}=\delta_{0^n}$ with $a_2=e_{\max}$; what routes 41 and 42 use is route 26 Thm 3.1/6.1 ($\mathbf 1_{\Lambda_k}$, $a_N$, $H_{\mathrm{deep}}=\{v_\varpi\le-e_{\mathrm{sh}}-1\}$). I checked route 26 Thm 3.1 line by line (cases, Smith step $f_l\in\varpi^{-(e_{\mathrm{sh}}+2)}R$, S0052) against `round24-k5/07-referee-04.md` §2.1, as the review section 5 asks: the pairing needs web $=\mathbf 1_{\Lambda_k}$ at every point off $U\cup E$, on and off the layer. Thm 3.1(1) has that, so it is sound, and the S3261 failure does not apply to it. Any step giving vanishing only on $\Lambda_k$ does not suffice.

Two examples used below.
- **Ex A** ($n=4$, $k=1$, $e_{\mathrm{sh}}=0$, $1\le T_*\le3$): $\mathbf 1_{\Lambda_1}=\psi+\sum_S(\hat f(S)-\hat\psi(S))\chi_S$ with $\psi=(-1)^{x_1x_2}$, $\hat f(S)=(2-|S|)/8$. The 11 nonzero character coefficients have $v_\varpi\in\{-2,-4,-6\}$, $\psi$ has coefficient 1. All 12 pieces are full-dimensional, $U=\emptyset$. $T:=$ the 11 characters is deep, $\Omega_T^\circ=\mathbb F_2^4$, $E_T=\Lambda_1$ is a 4-sunflower with $r=0$, and the shallow $\psi\notin T$ contains every $x_i$.
- **Ex B** ($k\in\{3,5,7\}$): a decision tree on the coordinates splits $\mathbb F_2^n\setminus\Lambda_k$ into at most $n\binom nk+1$ subcubes $B$ avoiding $\Lambda_k$; $\mathbf 1_{\Lambda_k}=\mathbf 1_{\mathbb F_2^n}-\sum_B\mathbf 1_B$. Put $l$ for the cube: $T=\{l\}$ has $E_T=\Lambda_k$, the $B$ are pairwise disjoint, $\log_2M=O_k(\log n)$.

### S3102

- Literal quantifier: "any dimension threshold $T$" with $L,H$ taken at $T$ is false. Take $\mathbf 1_{\Lambda_7}$ split into 2-point flats with $c_l=1$ (one singleton if $N$ is odd) and $T=0$: $|L|\le1$, $H_{\ge1}=\emptyset$, so (1) reads $\binom n7\le D_7(T_*)$, false for large $n$. The proof only treats $T=T_*$ in (1) and $T=T_*^{(2)}$ in (2).
- Part 1 at $T=T_*$: the route's step "by S2800 $\Delta_T=0$ on $C_T^\circ\cap\Lambda_7$ when $\dim F_*(T,a)>T_*$" is in neither S2800 nor route 26, and $\Delta_T\mathbf 1_{C_T}$ is not a web on flats. S2802 covers $T\in\binom{H_{\mathrm{deep}}}3$ with the S2343 web, not the S2669 web.
- Repair of Part 1 (holds with Hilbert $h$): on $S2669$'s web (depth-$\le2$ pieces untouched, S2664) add route 26's $\tilde h_{T,a}$ for $T\in\mathcal T_{\mathrm{strat}}$ with $\dim F_*(T,a)>T_*$; parity by S2401 at $e_{\mathrm{sh}}=0$, $f_l\in\varpi^{-2}R$ since $g_T\in R$ on $\Omega_T$ (S2240(1)). Corrections live on $A_T$ with $|T\cap H_{\ge3}|\ge2$, so they are silent where $|T_{\ge3}(x)|\le1$. Defects lie in $U$, low $F_*$, $\mathcal E_4^{\mathrm{strat}}$.
- Part 2 at $T=T_*^{(2)}$: route 26 Thm 3.1(2) at $e_{\mathrm{sh}}=2$ gives the inequality with $\mathrm{Ov}_4(H_{\ge3})\setminus U\subseteq\mathcal E_4^{\mathrm{cut}}$, and $h$ is monotone; threshold $a_N-1+25=a_N+24$ checks. $\mathcal E_4^{\mathrm{cut}}\subseteq\mathcal E_4^{\mathrm{strat}}$ checks.
- Clause "degree $\le4+2=6$ by S2668": S2668(2) is sealed only for $e\le2$; the citation does not reach $e=4$. True anyway: $D^m\tau\in\varpi^mR$ (Gauss sums), so digit $e$ of $\sum u_l\tau_l$ has degree $\le e$. Decorative: Part 2 does not use it.
- Route Thm 3.1(2) and S3103 write $h_E(7)=|E\cap\Lambda_7|$; with that reading neither inequality is proved (closure is not containment).

### S3104

- The proof feeds S3103's bound into S3102. S3103 seals $h_{\mathcal E}(7):=|\mathcal E\cap\Lambda_7|$; S3102 is proved only for the Hilbert $h$. These differ wildly: for $E=\mathbb F_2^n\setminus\Lambda_7$, $|E\cap\Lambda_7|=0$ but $\Lambda_7\subseteq\mathrm{cl}_7(E)$ for large $n$ (a nonzero degree-7 polynomial has $\ge2^{n-7}>N$ support points), so $h_E(7)\ge N$. Overlaps of high flats are mostly off-layer, so this is the generic case, and $\delta N\le N-h$ does not follow from S3103. Missing step: closure-to-containment, or an S3103 stated with the Hilbert $h$.
- Everything else is fine. $M\le\chi+Cn^2$; $M^3$ count (the proof writes $2\binom M3$ where S3102(1) has $2\binom{|H_{\ge3}|}2|H_{\ge1}|\le M^3$, harmless); arithmetic; $\chi(D^n_7)\le\chi(T^{\otimes4n-4})$ by S0302 plus projection monotonicity, though the route's quoted form "$\chi(T^{\otimes n})\ge\frac14\chi(D^{4n}_k)$" is not S0302.
- Literal slip: $\Omega(n^{7/3}/\log^{7/3}n)=\Omega(n^{2.333\dots})$ is false; read $n^{7/3-o(1)}$.

### S3105

- Part 1, first inequality: sealed $H_{\mathrm{deep}}=\{-v_\varpi\ge3\}$ with $T_*$ built on $5+\bar e$. S2624 at that threshold ($e_{\mathrm{sh}}=0$) has $E_{\mathrm{ov}}\supseteq\mathrm{Ov}_{\mu_0+1}(\{v_\varpi\le-1\})$, a larger locus; S2624 with $H_{\mathrm{deep}}=H_{\ge3}$ is $e_{\mathrm{sh}}=2$, threshold $7+\bar e$. So the sealed pairing is neither. The $j=2$ Mobius term cannot be dropped for $H_{\ge3}$ cells at depth $2+\bar e$: $r_{\mathrm{deep}}$ vanishes on 2-cells of $H_{\ge1}$, not on points with two $H_{\ge3}$ pieces and a third of depth 1 or 2 (S2669 $\mathcal E_2$).
- $\bar e_{\mathrm{acell}}(7)\le6$: S2260(b) gives 6 only when top phase-cells avoid $H_7(W)$, and $s_{\mathbb R}(7)=8$ unconditionally; S2624 sets $\bar e_{\mathrm{acell}}=s_{\mathbb R}$. Top cells here are punctured by $\mathrm{Ov}_{\mu_0+1}$, so the clause fails its citations at $\mu_0=7$. Values at $\mu_0\ne7$ check.
- Second inequality: S2623(1) sums $D_k(\dim A_T)$ over all active $T\subseteq H$, $|T|\ge1$; it gives neither $j\ge3$, nor deep, nor dimension $\le T_{\max}$. Dropping $2^{j-1}$ fails for phase subflats of $\dim\le T_{\max}$ inside $A_J$ with $\dim A_J>T_{\max}$: $T_{\max}=T_*$ typically ($k=7,\mu_0=3$: $a_N+31$), with no slack. Also $L$ is fixed at $T_*(\mu_0)$ while $U$ moves to $T_{\max}$ ($k=3$, $\mu_0=8$ has $T_0>T_*$).
- Parts 2, 3 are correct arithmetic given Part 1; they inherit it. Provable replacement: $\mathrm{Ov}_{\mu_0+1}(H_{\ge1})$ with S2624 as sealed, $\bar e=s_{\mathbb R}$, factor kept.

### S3106

- $H_{\mathrm{deep}}$ is undefined in the Statement; the route inherits $\{-v_\varpi\ge3\}$ from Thm 3.1, and `uses` has S3101. On that reading Part 1 is not proved: at $T_*=a_N+17$ the depth-2 web has defects at points with two $H_{\ge3}$ pieces and further pieces of depth 1 or 2 (S2669 $\mathcal E_2$). Such points are in neither $\mathrm{Ov}_4(H_{\ge3})$ nor $m_{\mathrm{lo}}$ (which counts $l_3\in H_{\mathrm{deep}}$); removing them needs $a_N+24$ (S2643).
- The proof's "S2803 and S2805(2) immediately" uses $H_{\mathrm{deep}}=\{v_\varpi\le-1\}$ (route 26 Thm 6.1), and sealed S2805(2) has extra terms $M_{\mathrm{deep}}D_k+\binom{M_{\mathrm{deep}}}2D_k$ absent here.
- With $H_{\mathrm{deep}}=\{v_\varpi\le-1\}$ and Hilbert $h$ Part 1 is true: route 26 Thm 6.1(1) on the S2669 web, leaders of depth 2 carry no defect, each $l_3$ gives $\le2$ flats. Part 2 is then correct arithmetic ($d_2^*=O(\log n)$, $M\le N$).

### S3120

- (1), (2) Correct: weight law, injectivity, $\iota$ onto $F_p$, $|c|\ge3$ on $F_p^{\{i_1,i_2\}}$, identity with S2822(2).
- (3) on $C_T^H$ Correct: the identity is a restriction, $x_i\notin A_{l'}$ for all $l'\notin T$. The proof treats only this branch.
- (3) on the sealed branch $C_T^{\mathrm{deep}}$ is false: in Ex A, $W_\psi=\mathrm{Odd}(\mathbb F_2^4)\ni e_i$. A deep cell excludes deep pieces only. S2844 has the right index set.
- The chain $F_*(T)\subseteq A_T^{(k)}$ is false even on $C_T^H$: Fourier-expand $\mathbf 1_{\Lambda_1}$ on $\mathbb F_2^3$ with $T=H$; $F_*(T)=\mathbb F_2^3$ but $A_T^{(k)}=\mathrm{Odd}$ (off-layer cell points of wrong parity). Only $F_p\subseteq F_*(T)$ and $F_p\subseteq A_T^{(k)}$ hold; nothing uses more.

### S3121

- (1), (2) and (3) first bullet Correct on $C_T^H$ (syndrome computation, $\Delta U=U$ test, coset codimension, distinctness for $p\ge4$).
- On $C_T^{\mathrm{deep}}$, $u_i\ne0$ fails for shallow $l'$ (Ex A: $u_i=0$, $\rho=0$).
- $(p/3)^3<\binom p3$ fails at $p=3$ (both are 1), and $p=3$ is in range.
- The route's proof of $|A_{l'}\cap Y_3|\le\max abc$ ("merge classes by a projection", "verified in the script") is unjustified: a projection kills triples. The bound is true. Proof: shifting (T is affine along $a_u\leftrightarrow a_v$ when $u+v$ is unused) reduces to support $\mathrm{PG}(m-1,2)$; $m\le2$ is immediate. For a maximiser with $m\ge3$, so $p\ge7$, let $\alpha=\max a_v$. $(t-1)(t+\frac13)^2\le0$ on Fourier coefficients gives $6T/p^3\le\frac19+\frac{\alpha}{3p}$, which settles $\alpha\le p/3-1$. Otherwise one-unit moves give $\partial_v\le\partial_u+a_{u+v}$, so $3T\le(p+2)\min\partial\le(p+2)((p-\alpha-4)^2+8)/4$ (at least 3 pairs through the heaviest class), which is below $\max abc$.

### S3122

- (1) Correct on $C_T^H$: Reed-Muller on $F_p$, S2303 for $\psi_*$ (the bound $2^{d-12\sqrt{\cdot}}$ needs no side condition), union bound via S2621(1), S3121.
- (2) Correct: maximality of $\deg$ keeps the coefficient of $c^{S_*}$ after pinning; Kraft by counting.
- (3) as sealed is false: the card dropped the route's $d_{\mathrm{sf}}(\mu_0+1):=T_*$, and the proof uses $|L|2^{T_*}\le|L|2^{d_{\mathrm{sf}}}$. Take Ex B at $k=2$ with subcubes of dimension $\le T_*=n/2$ (coset partition, $\log_2M\le n/2+O(\log n)$): $H=\{l\}$, the hypothesis is vacuous for $d_{\mathrm{sf}}(2)=0$, $p=n-1$, and $n-2\le n/2+O(\log n)$ fails. The route's own Thm 3.1 body has $+3$ and summary $\max(T_*,d_{\mathrm{sf}})$.
- (3) with $d_{\mathrm{sf}}(|T|+1)\ge T_*$ holds. The proof silently needs $p-1\ge r_T+2$; the other case follows from (1) with $p\le3M+1$, or trivially when $\psi_*=3(m-1)$. Read "meeting" as $A_{T'}$ meets the set, so that $A_{T\cup\{l'\}}$ qualify.

### S3123

- (1) Correct: maximal matching, coordinate pinning, S2420(1), $h_{E_T}(k)=|E_T|$ on $\Lambda_k$.
- (2) covering Correct: for $x$ outside a core, $|x+u|=k+2c\ge k+2$, and $x+u\in F\subseteq A_T$ is in $\Omega_T^\circ$ or an external flat. Cores are disjoint.
- (2) codimension clause: on $C_T^H$ Correct by S2842(2). On $C_T^{\mathrm{deep}}$ the index set $L\cup(H\setminus T)$ includes shallow pieces, and Ex A gives $A_\psi\cap F=F$, codimension 0. S2844 sealed $L\cup(H_{\mathrm{deep}}\setminus T)$; this card widened it.
- (3) Correct on both branches: only $L\cup(H_{\mathrm{deep}}\setminus T)$ is needed, and the shallow terms are harmless extras.

### S3124

- (1) Correct: the Erdos-Rado induction in the route is right, $\nu\le p_{\max}$, S3123(1), S2420.
- (2) coverage Correct on both branches: $Y_3\subseteq A_T\setminus\Lambda_k$ misses $\Omega_T^\circ$, then S3121(3) (with the proof above).
- (2) display: the last link $9(p-1)(p-2)/(2p^2)\ge3$ is false for $5\le p\le8$ (2.16, 2.5, 2.76, 2.95). Repair: $N_{\mathrm{ext}}$ is an integer $>2$, so $N_{\mathrm{ext}}\ge3$. The route's proof does this; the card's chain does not.
- (3) is conditional and trivial. Ex B shows it is not automatic: $p_{\max}$ can be $n-k+1$.

### S3125

- (2) is false. Ex B: no $T'\subseteq H$ of size $\mu_0+1\ge4$ has $A_{T'}\ne\emptyset$, so the hypothesis is vacuous. $T=\{l\}$ is active with $p_{\max}(T)\ge n-k+1$ and $|E_T|=\binom nk$, while $P^{\mathrm{sf}}_{\mathrm{cut}}(1)=O_{\mu_0,k}(\log n)$.
- Where the induction breaks: S3122(3) needs $\dim(A_{T'}\cap F_p)$, and $A_{T'}\cap F_p$ has no layer points, so a bound on $p_{\max}(T')$ says nothing about it. In Ex B, $T'=\{l,B\}$ is inactive with $\dim(B\cap F_p)$ large.
- (1), the sum: route 26 gives $h$ of $\Omega_{T,a}^\circ$ or $F_*(T,a)$, cost $D_k(T_*)$. Replacing these by $h_{E_T}$ drops off-layer defects, which the pairing must kill; "$E_T\ne\emptyset$" drops purely off-layer low cells. The filter $d_T^{(k)}\le T_*+1$ assumes high cells are empty; route 26 proves only that they are corrected. Sealed S2802(2)-(3) claims emptiness and containment, but in the $\delta_{0^n}$ setting with $a_2=e_{\max}$, and its route does not prove them.
- (1), the $\min$ bound: Correct by S2820(3), S2821(3), S3124 applied to $F_T^{(k)}$. "Two translates" must read a union over $l'$.

### Collateral, outside this batch

- S2825(2), last sentence ("by downward induction"), has the same gap and Ex B refutes it: $d^{(k)}(\mathbb F_2^n)=n-1$ against $O(\log nM)$. Its single-step statement is fine.
- S3101 pairs $H_{\mathrm{deep}}=H_{\ge3}$ with $T_*=a_N+17$, the same mismatch as S3106; S3100(3) inherits it. S2345 states $h_{E}(k)=|E\cap W_k|$ and proves it by "closure means containment", which S0052 does not give.
