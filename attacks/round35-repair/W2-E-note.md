# Round 35 wave 2, agent W2-E: note

Proofs for the W2-E cards that are not line by line in a route file. Cards cite these sections.

## 1. Crossover dimension (S3860)

Persistence. $D_k(d+1)=\sum_{j\le k}\bigl(\binom dj+\binom d{j-1}\bigr)=D_k(d)+D_{k-1}(d)\le2D_k(d)$. So if $2^{d-D}>D_k(d)$ then $2^{d+1-D}>2D_k(d)\ge D_k(d+1)$.

Table, by hand. By persistence an entry $d$ is right as soon as $2^{d-D}>D_k(d)$ and $2^{d-1-D}\le D_k(d-1)$.

$D_3$ at $d=3,\dots,24$: $8,15,26,42,64,93,130,176,232,299,378,470,576,697,834,988,1160,1351,1562,1794,2048,2325$.

- $D=0$: $16>15$, $8\le8$. $D=1$: $128>93$, $64\le64$. $D=2$: $256>176$, $128\le130$. $D=3$: $256>232$, $128\le176$. $D=4$: $512>378$, $256\le299$. $D=5$: $512>470$, $256\le378$. $D=6$: $1024>697$, $512\le576$. $D=8$: $1024>988$, $512\le834$. $D=9$: $2048>1351$, $1024\le1160$. $D=12$: $4096>2325$, $2048\le2048$.

$D_5$ at $d=5,6,11,12,13,14,15,16,17,18,19,20,21,23,24,25,26,29,30$: $32,63,1024,1586,2380,3473,4944,6885,9402,12616,16664,21700,27896,44552,55455,68406,83682,146596,174437$.

- $D=0$: $64>63$, $32\le32$. $D=1$: $2048>1586$, $1024\le1024$. $D=2$: $4096>3473$, $2048\le2380$. $D=3$: $8192>6885$, $4096\le4944$. $D=4$: $16384>12616$, $8192\le9402$. $D=5$: $32768>21700$, $16384\le16664$. $D=6$: $32768>27896$, $16384\le21700$. $D=8$: $65536>55455$, $32768\le44552$. $D=9$: $131072>83682$, $65536\le68406$. $D=12$: $262144>174437$, $131072\le146596$.

$D_7$ at $d=7,8,15,16,17,18,20,21,22,23,24,25,26,29,30,31,35,36$: $128,255,16384,26333,41226,63004,137980,198440,280600,390656,536155,726206,971712,2182396,2804012,3572224,8731848,10739176$.

- $D=0$: $256>255$, $128\le128$. $D=1$: $32768>26333$, $16384\le16384$. $D=2$: $65536>63004$, $32768\le41226$. $D=3$: $262144>198440$, $131072\le137980$. $D=4$: $524288>390656$, $262144\le280600$. $D=5$: $1048576>726206$, $524288\le536155$. $D=6$: $1048576>971712$, $524288\le726206$. $D=8$: $4194304>2804012$, $2097152\le2182396$. $D=9$: $4194304>3572224$, $2097152\le2804012$. $D=12$: $16777216>10739176$, $8388608\le8731848$.

## 2. Terminal hull bound and fixed-k thresholds (S3863, S3864)

S3863. Let $F\subseteq A_T$ with $F\cap U_{\le T_*}=\emptyset=F\cap\mathrm{Ov}_{m+1}(H)$. For $x\in F$, $x\in A_{l'}$ with $l'\in H\setminus T$ would put $x$ in $m+1$ high flats, so $F\cap U_T^H=\emptyset$ and $F\subseteq C_T^H\setminus U_{\le T_*}$. S2621(1): $P_T^{\ne0}=\mathbf 1_{\Lambda_k}$ on $F$. Hence $2^{d-D}\le|\mathrm{supp}(P_T^{\ne0}|_F)|=|F\cap\Lambda_k|\le D_k(d)$ by S2420(1), and S3860 excludes $d\ge d_0^*(D,k)$.

S3864. Exponents. Part 1, $D=0$: $g_T^H$ has no zero on $F$ by S2621(3) ($m=1$), S3765, S3768, S3770, so the support is $F$. Part 2, $D=2$: S3767 gives $\deg\le2$ on $F_*(T)=F_*(T,b_{12})$ and $P_T^{\ne0}\not\equiv0$ there, so S2620(3) gives $|\mathrm{supp}|\ge2^{d-2}$; S3772 gives the same on deep 3-cells. Part 3: S3764 and S2620(3). If $B=\emptyset$, S3863 gives $d<d_0^*(D,k)$. Numbers from S3860: $d_0^*(0,k)=4,6,8$, $d_0^*(2,k)=10,14,18$.

## 3. Kraft and downward step (S3865, S3867)

S3865 differs from route Theorem 4.1(1) only in keeping $|F\cap U_{\le T_*}|$ as a term; the proof is the route's first sentence. Let $x\in\mathrm{supp}(P_T^{\ne0}|_F)$ with $x\notin U_{\le T_*}\cup U_T^H$. Then $x\in C_T^H\setminus U_{\le T_*}$ and $\mathbf 1_{\Lambda_k}(x)=P_T^{\ne0}(x)=1$, so $x\in\Omega_T^\circ$. So $2^{d-D}\le|F\cap\Omega_T^\circ|+|F\cap U_{\le T_*}|+|F\cap U_T^H|$. Under the extra hypothesis $\mathcal K_H(F)\ge2^{-D-1}$. Since $|\mathcal I|\le|H\setminus T|$, some $l'$ has $2^{-c}\ge2^{-D-1}/|H\setminus T|\ge2^{-D-1-\lceil\log_2|H\setminus T|\rceil}$.

S3867. The route's proof has one wrong sentence: it places every point of $\mathrm{supp}\setminus(F\cap\Omega_T^\circ)$ in $F\cap U_{\le T_*}$ or in flats $l'$ that meet $(F\setminus\Lambda_k)\setminus U_{\le T_*}$. An in-layer point $x\in F\setminus(\Omega_T^\circ\cup U_{\le T_*})$ can lie only in flats that miss the off-layer part. Repair: use $\mathrm{supp}\subseteq(F\cap\Lambda_k)\cup(F\cap U_{\le T_*})\cup\bigcup^*(F\cap A_{l'})$. An off-layer support point off $U_{\le T_*}$ cannot lie in $C_T^H$, by S2621(1), so it lies in a flat of the starred union. The bound $|F\cap\Lambda_k|\le D_k(d)$ is the $\frac14$ of the route's final count. With $d\ge d_0^*(D+2,k)+1$ and $d\ge d_{\mathrm{up}}+D+\lceil\log_2M\rceil+3$: $|\mathrm{supp}|<2^{d-D-2}+2^{d-D-3}$.

## 4. Peeling and slices (S3868, S3869)

S3868. Take $x_0$ as origin of $F$, $V=\mathrm{dir}(F)$, $F\cap A_{l'}=v+W$, $W\le V$. Then $v\notin W$ since $x_0\notin A_{l'}$ (S2621 is not needed here; $x_0\in\Omega_T^\circ$). $\dim V/W=c_{l'}\ge2$ (S2842(2)). Linear functionals on $V/W$ with value $1$ on $\bar v$: a coset of the annihilator of $\bar v$, which has dimension $c_{l'}-1\ge1$. Two distinct ones $\alpha_1,\alpha_2$ are independent, both take value $1$ on $v+W$, and $\alpha_1\oplus\alpha_2$ vanishes there, which is why S2984's third option fails. All clauses of the Statement are in the card's Description; they use only flat geometry, $x_0\notin A_{l'}$ and S2621(1) at $x_0$.

S3869. The case split at $x\in F_J$: $N(x)=\#\{l'\in\mathcal R:x\in A_{l'}\}$. Flats $l'_j$ miss $F_J$ and flats outside $\mathcal I$ miss $F$, so $N(x)=|T_H(x)|-m\le\mu$ on $F_J$ under $F_J\cap\mathrm{Ov}_{m+\mu+1}(H)=\emptyset$. Averaging: $\Sigma=2^{-d_J}\sum_xN(x)$, $\beta=2^{-d_J}\#\{x:N(x)\ge1\}$. On $F_J\cap\Omega_T^\circ$, $N=0$. Lower bound as in the card.

## 5. Atoms, locks, delta >= 3 (S3871, S3872, S3873)

Facts in $R$. For $\zeta\in\mu_4\setminus\{1\}$: $v_\varpi(1-\zeta)=1$ for $\zeta=\pm i$, $=2$ for $\zeta=-1$. So $\mu_4$ is trivial mod $\varpi$, has two classes mod $\varpi^2$ (the parity), four mod $\varpi^3$.

S3872. Set-up in the card. The route's error is at its line 141. The route reduces $\hat u_{12}(\zeta)+u_3w(x)\equiv0\pmod{\varpi^{e_3-e_{\mathrm{sh}}}}$ modulo $\varpi$ to fix $w\bmod\varpi$, which carries no information, and modulo $\varpi^2$ to fix $w$, which fixes only the parity. The two-point form in the card is the correct version: $(w(x)-w(x'))c_{l_3}\in\varpi^{-e_{\mathrm{sh}}}R$ gives $v_\varpi(w(x)-w(x'))\ge e_3-e_{\mathrm{sh}}$.

Sharpness, checked by hand. $e_{\mathrm{sh}}=0$. With $\varpi^{-1}=\frac{1-i}2$, $\varpi^{-2}=-\frac i2$: for $c=(\varpi^{-2},-\varpi^{-2},\varpi^{-1})$, $\tau_1\equiv i$, $\tau_2\equiv-1$, $\tau_3=i\cdot i^y$, the sum is $\frac12-\frac i2+\frac{1+i}2i^y=\mathbf 1_{\{y=0\}}$, with $e_3=1$ and the parity of $\bar\tau_1\tau_3$ varying with $y$. For $c=(\varpi^{-3},-\varpi^{-3},\varpi^{-2})$, $\tau_1\equiv-1$, $\tau_2\equiv-i$, $\tau_3=i(-1)^y$: the sum is $\frac12+\frac12(-1)^y=\mathbf 1_{\{y=0\}}$, with $e_3=2$, $\bar\tau_1\tau_3=-i(-1)^y$. Completing with point pieces as in R11 puts both $y$-values in one cell.

S3873 uses the atoms only. Note the hypothesis $e_1\ge e_{\mathrm{sh}}+3$ of part 2: at $e_1=e_{\mathrm{sh}}+2$ a 2-cell point may lie on $Q_{12}(-\zeta_{12})$, whose $e_{12}$ is $e_{\mathrm{sh}}$. The sealed S3001 is silent, but its third bullet has $e_1\ge e_{\mathrm{diff}}+3\ge e_{\mathrm{sh}}+6$, so nothing is lost. The sealed first bullet is unconditional, and part 1 proves it.

## 6. Phase-atom dichotomy (S3874)

Hypotheses give $2^{d_{12}}\ge128M_{\mathrm{deep}}2^{T_*}$ and $2^{d_{12}}\ge(16|L|+1)2^{T_*}$. So the ambient-low count is $\le\frac1{64}|A_{12}|$ and $|A_{12}\cap U_{\le T_*}|\le\frac1{16}|A_{12}|$. Route line 213 writes $\frac1{32}$ for the second, which the hypothesis does not give.

Size of an even atom. On a nonempty $H_{12}^{\mathrm{even}}$, $\bar\tau_{l_1}\tau_{l_2}=\zeta_0(-1)^{\hat q}$ with $\deg\hat q\le2$: the factor $i^{\lambda_{l_2}-\lambda_{l_1}}$ is constant if the parity is $0$, and $i(-1)^{\lambda_{l_1}}$ if it is $1$. So a nonempty atom is the support of a nonzero function of degree $\le2$, of size $\ge\frac14|H_{12}^{\mathrm{even}}|\ge\frac18|A_{12}|$.

The route cites S2804(1),(2) for the covering of the atoms. S2804's sealed setting differs, and S2804(2) is false (section 9). The card does not need it: the covering is the two lines on $|T_{\mathrm{deep}}(x)|$ in its proof, and uses S2240(1), S3871 only.

## 7. Pair hubs (S3875)

S2883(2) on $F=F_q$, $e_{\mathrm{sh}}=0$: if $g_{\mathrm{full},F}^{\mathrm{deep}}\in R$ on $F$ and $\dim F\ge a_N-1+\lceil\frac k2(a_{\mathrm{full}}(F)+3)\rceil$, then $h_{F\cap\Lambda_k}(k)\le|L(F)|D_k(T_*)+h_{\mathrm{Ov}_3(F_{\mathrm{prop}}^{\mathrm{deep}}(F))\setminus U_{\le T_*}(F)}(k)$. Here $s_{\mathrm{full}}^{\mathrm{deep}}=2$, so $a_{\mathrm{full}}(F)\le4$ and $\lceil7k/2\rceil$ suffices. The set in the last term is empty by the argument in the card, and $h_\emptyset(k)=0$.

R12's remark on the proof of S2883(2) (depth of the replacement versus full-support rays) concerns $\rho\ge4$. For two phases: if $\bar\tau_{l_1}\tau_{l_2}$ takes two values $\zeta\ne\zeta'$ on $F$, then $g$ integral gives $(\zeta-\zeta')c_{l_2}\in R$, so $c_{l_2}\in\varpi^{-2}R$, and likewise $c_{l_1}$: depth $\le2$ on full-support rays $\tau_{l_1}\mathbf 1_F$, $\tau_{l_2}\mathbf 1_F$. If it takes one value, $g=\hat c\,\tau_{l_1}$ with $\hat c\in R$.

## 8. Layer slicing (S3876, S3877)

S3876 is a direct use of S3000(3): the only input is that $\bigcup\mathcal P\cup\bigcup\mathcal J$ covers each slice of $\mathcal S$. If $\dim A_{12}(T)\le d_2^*$, the slice lies in $A_{12}(T)$, which lies in a maximal member of the family defining $\mathcal P$. Otherwise it lies in its hull, which lies in a maximal member of the family defining $\mathcal J$. So no hull needs to be high or low in any other sense, and neither S2803 nor S2805 enters.

S3877, part 1: S3000(3) with $E_3$, $E_4$ the two loci, so $\binom nk\le|L|D_k(T_*)+(1-\delta)\binom nk$. Rate: $a_N\le k\lceil\log_2n\rceil$, $T_*\le k\log_2n+O_k(1)$, $D_k(T_*)\le(T_*+1)^k=O_k((\log n)^k)$, and $k\ge3$ makes $B=O(n^2)$ negligible. Part 2 in the card.

On S0351. $\chi(D^n_3)=\Omega(n^3)$ is not implied by $\Omega(n^3/\log^3n)$. The gap is exactly $D_3(T_*)$, the capacity of one low piece, and it comes from $T_*=\Theta(\log n)$. Nothing in routes 26, 35, 36 reduces it. No card has `concludes: [S0351]`, so the frontier is not affected; only the sealed text of S3005 says "settling".

## 9. S2802: counterexample and what stands (S3878, S3879)

**Null relations.** Let $m\ge2$, $n\ge4$. On $\mathbb F_2^n$,
$$N:=2^{-m}(-1)^{x_2}+2^{-m}(-1)^{x_1+x_2}-2^{1-m}(-1)^{x_2}\mathbf 1_{\{x_1=0\}}\equiv0.$$
Pieces: $l_1,l_2$ on $\mathbb F_2^n$, $l_3$ on $\{x_1=0\}$. Depths $e_1=e_2=2m$, $e_3=2m-2\ge1$, as $v_\varpi(2)=2$; real phases, so all $\lambda_l=0$.

**Example A, route setting.** $\mathbf 1_{\Lambda_k}=\mathbf 1_{\mathbb F_2^n}-\sum_{x\notin\Lambda_k}\mathbf 1_{\{x\}}+N$. Low pieces: the points off $\Lambda_k$. So $U_{\le T_*}=\mathbb F_2^n\setminus\Lambda_k$, and $H_{\mathrm{deep}}=\{l_1,l_2,l_3\}=:T$ at $e_{\mathrm{sh}}=0$, with one shallow high piece.

**Example B, sealed wording.** $f:=\mathbf 1_{\{0^n\}}+N$. Then $f=\delta_{0^n}$ on all of $\mathbb F_2^n$, so $f|_{\Lambda_k}=\delta_{0^n}$ whatever $\Lambda_k$ means (layer, or the ball of radius $k$ that S2805 writes). One low piece.

**Both.** Fix $k\ge2$, take $m$ with $2m>\lceil5k/2\rceil+3$ and $n$ large, so that the sealed $a_2=e_{\max}=2m$ and $T_*=2m-1+\lceil5k/2\rceil$ satisfy $n-2>T_*$; this holds too with $a_N$ in place of $a_2$, and with S2800's tower depth $e_l=-v_2(c_l)+\frac12\dim A_l$, once $n$ is large. The sealed $e_{\mathrm{sh}}=\max(0,T_*-e_3)=\lceil5k/2\rceil+1$ still has $e_3\ge e_{\mathrm{sh}}+1$. So $T$ is a deep triple with $e_1=e_2>e_3$. $A_T=\{x_1=0\}$, $C_T^{\mathrm{deep}}=A_T$, and $\Omega_T^\circ\supseteq(\Lambda_k\cap\{x_1=0\})\setminus\{0^n\}\ne\emptyset$. The only parity is $a=0$. For $2\le k\le n-2$, the hull of $\Lambda_k\cap\{x_1=0\}$ is $\{x_1=0,\ |x|\equiv k\}$, of dimension $n-2$.

**Clause by clause.**
- S2802(2): $\Omega_{T,0}^\circ\ne\emptyset$ with $d_*(T,0)\ge n-2>T_*$, and $d_*(T)>T_*+1$. False.
- S2802(3): a point of $\Lambda_k\cap\{x_1=0\}$ other than $0^n$ lies in no low flat, its only cell has a high hull, and $\mathrm{Ov}_4(H_{\mathrm{deep}})=\emptyset$. False as a containment.
- S2802(1), first sentence: S2343's web is on original pieces. In B, off $x_1=0$ the pair is a 2-cell, $\{l_1,l_2\}$ is an edge of depth $2m\ge3$, the two coefficients are equal, so after the phase normalisation of S2342 both modified coefficients are $0$. The clause says the web equals $c_{l_1}\phi_{l_1}+c_{l_2}\phi_{l_2}\ne0$ on the cell. Its support and disjointness statements are true.
- The sealed proof ends "$V(x)=0$, impossible on $C_T^{\mathrm{deep}}$ by S2344". S2344 is a parity law on valuations. Here $V\equiv0$ on the cell, and the sum of the three pieces is $0$ there.

R11's gadget had depths $(2,2,1)$, below the sealed hypothesis. Scaling a null relation removes that obstacle, because a null relation has free depth.

**Verdict.** Wrong. The route is sound. Route Theorem 3.1(1)=S3878, (2)=S3879. Neither says a high slice is empty.

**Gadget for S2804.** On $\mathbb F_2^n$ with $c\in\mathbb Q(i)$ of depth $E$: $c-c\,i^{x_1}-c(1-i)\mathbf 1_{\{x_1=1\}}\equiv0$. Multiply by $(-1)^{x_2}$ to keep the pieces distinct from the base. Depths $E,E,E-1$. Here $\lambda_{l_1}\oplus\lambda_{l_2}=x_1$ is not constant, and $H_{12}^{\mathrm{odd}}=\{x_1=1\}$ is exactly $A_{l_3}$. Add it to the base of Example A. Then in S2804(2) the only $l_3$ has in-layer hull of dimension $n-2>T_*+1$, against the first alternative, and $\mathrm{Ov}_4=\emptyset$, against the second. So S2804(2) is false as sealed.

**Other cards with the strong form.** S2803(2), first sentence, and its Kraft display: Example A with $A_{12}=\mathbb F_2^n$. S2805(1): Example A. S2805(2): Example A has $M_{\mathrm{deep}}=3$, so its right side is polylogarithmic and the sealed sum has no $|L|$ term; S2805(3) loses its proof. S3125, S3145: W2-I holds them. S3388: `stated`.
