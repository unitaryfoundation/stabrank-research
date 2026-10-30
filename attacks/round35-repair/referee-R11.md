# Referee R11, round 35

Batch: S2980, S2982, S2983, S2984, S2985, S2986 (route 35) and S3000, S3001, S3002, S3003 (route 36). Read routes 35 and 36 in full, the script, route 26 section 3, route 04 Theorem 4.2, `07-referee-04.md` section 2.1, and the cards named below. Nothing was run; the table numbers were recomputed by hand.

Reading convention. Route 35 section 1 has $\Omega_T^\circ=(C_T^H\setminus U_{\le T_*})\cap\Lambda_k$, in-layer. Route 36 and route 26 have $\Omega_T^\circ=C_T^{\mathrm{deep}}\setminus U_{\le T_*}$, all of $\mathbb F_2^n$. S2801's card has an in-layer version under the same symbol. These are different sets and the difference decides several verdicts below.

## Verdict table

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S2980 | Overclaimed | no | Sealed $\Omega_T^\circ$ drops $\cap\Lambda_k$, `disp` is undefined, no decomposition is stated; clause 1 is false as written. Route Thm 1.1 is sound; clauses 2, 3 and all table numbers check. |
| S2982 | Minor | yes | Thm 3.1 proves 1, 2a, 2c, 2d. Clauses 2b and 3 are not in the route but follow in two lines. "Equivalently" needs $T\subseteq H$. |
| S2983 | Wrong | no | Clauses 1, 2 hold. Clause 3 is false: $\lvert T\rvert=\mu_0$ gives neither $U_T^H=\emptyset$ nor $\Omega_T^\circ=F_*(T)=A_T$. Its $\Delta_r$ bound has no proof anywhere. |
| S2984 | Wrong | no | $\gamma=\alpha_{l',1}\oplus\alpha_{l',2}$ vanishes on the envelope, so $F_J\supseteq F\cap A_{l'}\ne\emptyset$, against the claimed $F_J\cap A_{l'}=\emptyset$. Everything else holds once that option is deleted. |
| S2985 | Wrong | no | Clauses 2, 3(a), 3(b) drop $U_{\le T_*}$ from the escape set; one high piece plus point pieces refutes them. Clause 1's $D_T^*\le3m-4$ is unproved for $m\ge4$. |
| S2986 | Wrong | no | Sealed $d_0^*(1,k)=7,11,14$ are false (true: $8,12,16$); the script has no $D=1$. Items 2-4 state ranges, counts and checks the script does not contain. |
| S3000 | Minor | yes | Thm 2.1 proves every clause with route's $\Omega_T^\circ=C_T^{\mathrm{deep}}\setminus U_{\le T_*}$, which the card omits. Passes the S0052 pairing; no S3261 defect. `uses: S2802` is not a real dependency. |
| S3001 | Wrong | no | $\mu_4$ is trivial mod $\varpi$, so the parity lock needs $e_3\ge e_{\mathrm{sh}}+2$ and the phase lock $e_3\ge e_{\mathrm{sh}}+3$. Explicit counterexamples at the sealed boundaries. Clause 2 holds. |
| S3002 | Correct | yes | All three clauses are in Thm 4.1 and check; only S3000, S2401 and dimension counts are used. |
| S3003 | Wrong | no | Clause 3's $\frac5{64}$ needs $\lvert U\cap A_{12}\rvert\le\frac1{32}\lvert A_{12}\rvert$; the hypotheses give $\frac1{16}$, hence $\frac3{64}$. A padded gadget stays below $\frac5{64}$. Clauses 1, 2 hold. |

## Notes per card

**S2980.**
- Setting: $\mathcal L$, `disp`, "$k$-dispersion-bounded" occur only in S2980 and S2985. "$h_S(k)\le k$ for every $S$" is unsatisfiable ($S=\mathbb F_2^n$ gives $D_k(n)$), so literally the card is vacuous. There are no coefficients, so $P_T^{\ne0}$ is undefined. I read $H,L$ as the high and low pieces of route 35 section 1.
- Clause 1 fails with the displayed $\Omega_T^\circ$: take the Fourier expansion of $\mathbf 1_{\Lambda_k}$ on $\mathbb F_2^n$, $T=H$, $L=\emptyset$. Then $\Omega_T^\circ=\mathbb F_2^n$, $\lvert\Omega_T^\circ\rvert=2^n>D_k(n)$, and $P_T^{\ne0}=0$ off $\Lambda_k$. With the route's $\Omega_T^\circ$, Thm 1.1(1)-(2) proves the clause.
- Clause 2: the hull argument, true under either definition. Clause 3: Thm 1.1(3)(a) checked; the case $d=d_0$ is outside S2780 ($d_0<d$) but $W=F$ works. It needs $\Omega_T^\circ\subseteq\Lambda_k$. $T\subseteq L\cup H$ instead of $T\subseteq H$ is harmless.
- Clause 4: all 27 numbers recomputed, correct, including the route's table. Regime labels: row $D=0$ admits $(e_1,e_3)=(2,1)$, which Thm 2.1(4) excludes ($\Theta(1,0)=0$ when $c_{l_2}\zeta_{12}^*=\eta_0/2$); the $D=8$ row label should read $2(m-1)=6$.
- Recommendation: deprecate and re-card route Thm 1.1 in the route's setting.

**S2982.**
- Clause 1: Thm 3.1(1). Clauses 2a, 2c, 2d: Thm 3.1(2)(a)-(c), induction and the equality case checked; the card's own summary of the induction is garbled, the route's is right. $q=0$ is fine with $c_{\max}=0$.
- Clause 2b is absent from the route. Repair: $\dim(V_i\cap V_j)\ge d-c_i-c_j$, and disjoint flats have offset outside $V_i+V_j$.
- Clause 3 differs from route Thm 3.1(3). It is the contrapositive of 2a and of $\beta\le\min(1-2^{-c_{\max}},1-2^{-(q-1)})=1-2^{-\min(q-1,c_{\max})}$, and $\operatorname{codim}_F(F\cap A_{T'})\ge2$ comes from $F\cap A_{T'}\subseteq F\cap A_{l'_i}$.
- "Equivalently, $F\cap\mathrm{Ov}_{\lvert T\rvert+2}(H)=\emptyset$" holds for $T\subseteq H$ only; S2980's wider $T\subseteq L\cup H$ would break it. Every clause uses only $E\cap A_{l'}=\emptyset$, so the $\Omega_T^\circ$ defect of S2980 does not reach this card.

**S2983.**
- Clause 1: not route Thm 4.1(1), which has other hypotheses. The card's own argument works: $\lvert U_T^{H,*}(F)\rvert\ge2^{d-D}-\lvert F\cap\Omega_T^\circ\rvert$. Positivity for all $d\ge d_0^*$ needs monotonicity, which holds since $D_k(d+1)\le2D_k(d)$. The hypothesis "deeper cells pruned (so $F\cap U_{\le T_*}=\emptyset$)" must be read as $F\cap U_{\le T_*}=\emptyset$ only, else $\mathcal K_H(F)>0$ contradicts it. Clause 2: Thm 4.1(2), correct.
- Clause 3 is not Thm 4.1(3). Counterexample, valid for either $\Omega_T^\circ$. Let $\lvert u\rvert=k-1$, $i,j\notin\mathrm{supp}\,u$, $p=u+e_i$, $p'=u+e_j$, $A_1=\{u,p\}$, $A_2=\{u,p'\}$, $A_3=\{u\}$. Then $\mathbf 1_p+\mathbf 1_{p'}=\mathbf 1_{A_1}+\mathbf 1_{A_2}-2\cdot\mathbf 1_{A_3}$; add point pieces on the rest of $\Lambda_k$. With $T_*=0$: $H=\{l_1,l_2\}$, $u\in U_{\le T_*}$, so $\mu_0=1$. For $T=\{l_1\}$: $U_T^H=\{u\}\ne\emptyset$ and $F_*(T)=\{p\}\ne A_1$, although $F_*(T)\cap U_{\le T_*}=\emptyset$.
- The true content is $d_*(T)\le d_0^*-1$ when $F_*(T)$ misses $U_{\le T_*}\cup U_T^H$ (S2980(3)).
- $\Delta_r\ge D^*_{\mathrm{eff}}+1-\lceil\log_2\lvert H\setminus T_r\rvert\rceil$ appears in no proof; it resembles the route's upper bound 4.1(1) with the sign reversed. $D^*_{\mathrm{eff}}$ is only an admissible exponent and may be increased, and nothing supports the inequality at the larger values.
- Last sentence ($0+2+2$) holds. Thm 2.1(4)(b) gives $D^*_{\mathrm{eff}}\le2$ on deep 3-cells, and any 3-cell needs no valuations: at most two atoms vanish and $\{\hat q_{12}=0\}$, $\{\hat q_{13}=0\}$ or $\{\hat q_{12}=\hat q_{13}\}$ is a support.

**S2984.**
- Existence of $\alpha_{l',1},\alpha_{l',2}$: functionals on $V/W$ taking value $1$ on $\bar v$ form a coset of dimension $c_{l'}-1\ge1$. Fine.
- Clause 1 fails for $\gamma=\alpha_{l',1}\oplus\alpha_{l',2}$, for every puncture. On $B_{l'}(F)$ both forms are $1$, so $\gamma=0$ there; then $F_J\supseteq F\cap A_{l'}\ne\emptyset$. The route has one hyperplane per line and never uses this option.
- With $\gamma\in\{\alpha_{l',1},\alpha_{l',2}\}$: the codimension sandwich $\max(1,c-r)\le\cdot\le c$, the sub-hull restoration, and all of clause 2 are correct (route Thm 5.1(1) plus the support bound). Caps $3$ and $7$ are $<\mu2^c$.
- Clause 2 inherits the same failure for the third option. Route Thm 5.1(2) is not carded here. S2985 needs only $\alpha_{l',1},\alpha_{l',2}$, so a successor deleting the option suffices.

**S2985.**
- Clause 1, first two bullets: follow from Thm 2.1(2), (3), (4)(a), (4)(b) and "if the escape set is empty then $2^{d-D}\le\lvert F\cap\Lambda_k\rvert\le D_k(d)$". The case $e_1>e_2\ge e_3$ is not in Thm 2.1 but vacuous: an active cell with $e_1\ge1$ has a top tie. Third bullet: $2(m-1)$ holds; $3m-4$ is S2981's overclaim, the route proves $3(m-1)$.
- Clauses 2, 3(a), 3(b) are not in route Thm 6.1, whose bound carries $T_*+\lceil\log_2(4\lvert L\rvert)\rceil$. Counterexample: $\mathbf 1_{\Lambda_k}=\mathbf 1_{\mathbb F_2^n}-\sum_{x\notin\Lambda_k}\mathbf 1_{\{x\}}$. The point pieces are low, $H=\{l\}$, $\Omega_{\{l\}}^\circ=\Lambda_k$ under either definition, $d_*=n-1$, $D^*_{\mathrm{eff}}=0$, $\mathrm{Ov}_2(H)=\emptyset$. Clause 2 forces points of $\mathrm{Ov}_2(H)$ on $F_*(\{l\})$.
- 2-cell version: pieces $\frac12\cdot1$ and $\frac12(-1)^y$ on $\mathbb F_2^n$ with $\Lambda_k\subseteq\{y=0\}$, then cancel $\{y=0\}\setminus\Lambda_k$ by point pieces: $d_*(T,a)=n-1$ against the sealed cap $3$ at $k=3$. The escape goes into $U_{\le T_*}$.
- The sealed card has no $M=\chi(D^n_k)$. With that hypothesis, as in the route, these clauses are unproved rather than refuted. `disp` caveat as for S2980.
- Clause 3(c) holds, by S2484(2) directly (no $F\cap U_{\le T_*}=\emptyset$ needed). Repair: add $F\cap U_{\le T_*}=\emptyset$ to 2 and 3, or put $U_{\le T_*}$ in the escape set.

**S2986.**
- Item 1: $D_3(7)=64=2^{7-1}$ and $D_5(11)=1024=2^{11-1}$, not strict, so $d_0^*(1,3)=8$, $d_0^*(1,5)=12$. $D_7(14)=9908>2^{13}$ and $D_7(15)=16384=2^{14}$, so $d_0^*(1,7)=16$. The script's loop is `D in (0,2,3,4,5,6,8,9,12)`; the other rows are right.
- Item 2: the card claims exact arithmetic in $\mathbb Z[\zeta_{2^E}]$ with counts $200$, $33{,}152$, $5{,}376$ and a case $e_1>e_2\ge e_3$. The script uses floating complex numbers in $\mathbb Q(i)$, only $e_1=e_2$, and computes no degrees. Route section 7 reports $1920$, $5760$, $2880$.
- Item 3: card $q\le8$, $c\le12$; script $q\le7$, $c\le8$. "$\min(q/4,1-2^{-(q-1)})$" gives $0$ at $q=1$, true value $\frac14$.
- Item 4: the script has no $\mathbb F_2^d$ line configurations and no Grassmannian trials; Test 2 samples $(n,k)\in\{(8,3),(9,3),(10,5)\}$.
- The Statement describes a different script. Route section 7's four tests match the file on reading; I did not run them.

**S3000.**
- Clause 1: correct with $\Omega_T^\circ=C_T^{\mathrm{deep}}\setminus U_{\le T_*}$ (route line 56). The card defines $L,H,U,H_{\mathrm{sh}},H_{\mathrm{deep}}$ but not $\Omega_T^\circ$; with S2801's in-layer set the identity is false. Clause 1 itself pins the definition down.
- Clause 2: Thm 2.1(3). The route's case list omits $\lvert T_{\mathrm{deep}}(x)\rvert=1$, vacuous by S2240(2). The leader parity on all of $\Omega_T^\circ$ comes from S2401, not from S2801's card. Smith step checked directly: nonsingular $3\times3$ $\pm1$ matrices have invariant factors $(1,2,2)$; rank $2$ forces two columns equal up to sign with a $2\times2$ minor $\pm2$; so $f_{l,T,a}\in\varpi^{-(e_{\mathrm{sh}}+2)}R$ as $v_\varpi(\frac12)=-2$.
- Clause 3: Thm 2.1(4), via the proof of route 04 Thm 4.2 with threshold $\lceil\log_2N\rceil-1+\frac k2(e+3)$, not via sealed S0052, whose threshold is larger, and not via an exact decomposition. $a_N$ is undefined on the card; the route's is $\lceil\log_2\binom nk\rceil$. These are the Minor repairs. Pairing: last section.
- S2802 is cited for notation only; drop it from `uses`.

**S3001.**
- The sealed hypothesis is mod $\varpi^2$; the values at $\pm\zeta_{12}$ need mod $\varpi^3$ (route parentheses). With $c_{l_1}=c_{l_2}=\varpi^{-e}$, $\zeta_{12}=1$ satisfies it and $e_{12}(-\zeta_{12})=-\infty$. Repair: take S2401's $\zeta_{12}$.
- Route slip (line 141): "reducing modulo $\varpi$ fixes $\bar\tau_{l_1}\tau_{l_3}$": all of $\mu_4$ is $1$ mod $\varpi$; mod $\varpi^2$ sees parity only, mod $\varpi^3$ the element.
- Bullet 2, counterexample, $e_{\mathrm{sh}}=0$, $e_3=1$: on a flat $A$, $\dim A>T_*$, with affine form $y$, put $c=(\varpi^{-2},-\varpi^{-2},\varpi^{-1})$, $\tau_1\equiv i$, $\tau_2\equiv-1$, $\tau_3=i\cdot i^{y}$. Then $g=\mathbf 1_{\{y=0\}}$ on $A$. Take $x\in\Lambda_k$ with $y(x)=0$, $x'\notin\Lambda_k$ with $y(x')=1$, and point pieces on the rest of $A\cup\Lambda_k$. So $\Omega_T^\circ=\{x,x'\}\subseteq Q_{12}(i)$, $\zeta_{12}=1$, with $\bar\tau_1\tau_3=1,i$: parity not locked. For both points in layer, take $x'\in\Lambda_k$ and add a shallow high piece through $x'$ missing $x$.
- With $c_1=\varpi^{-3}$, $c_2=-\varpi^{-3}$, $\tau_2\equiv-i$ the same $g$ arises on $Q_{12}(-1)$, $\delta=2$, so "(for $\delta\ge2$, a single ambient subflat)" fails too.
- Bullet 3, counterexample, $e_3=2$: $c=(\varpi^{-3},-\varpi^{-3},\varpi^{-2})$, $\tau_1\equiv-1$, $\tau_2\equiv-i$, $\tau_3=i(-1)^y$. Again $g=\mathbf 1_{\{y=0\}}$, and $\bar\tau_1\tau_3=-i,+i$ at $x,x'$: same parity, phase not locked.
- True forms: bullet 1 always; parity for $e_3\ge e_{\mathrm{sh}}+2$; phase for $e_3\ge e_{\mathrm{sh}}+3$. The congruence $\hat c_{12}(\zeta)+\zeta_{13}c_{l_3}\in\varpi^{-e_{\mathrm{sh}}}R$ holds for $e_3\ge e_{\mathrm{sh}}+2$ with $\zeta_{13}$ the value at any one point.
- Clause 2 checked: $e_3=e_{\mathrm{diff}}$ gives the first bullet; S2880(3) the second (connectivity unneeded); the third holds on all four atoms, and the composite piece uses a phase lock at $e_3=e_{\mathrm{diff}}\ge e_{\mathrm{sh}}+3$, so it survives. Route's assumption $e_1\ge e_{\mathrm{sh}}+4$ is automatic.

**S3002.**
- Clause 1: multiplicity count on $A_{12}$. Clause 2: $\dim A_{T,a}\ge\dim A_{123}-2$. Clause 3: if $\dim A_{T,a}\le T_*$ then $\dim A_{123}\le T_*+2$; then $l_3\in L_{T_*+2}(A_{12})$ and $x\in A_{l_3}\cap A_{12}$.
- The card's clause 3 drops the route's assumption $F_{\mathrm{full}}^{\mathrm{deep}}(A_{12})=\{l_1,l_2\}$; the route's part (1) covers the other cases (no contributing $l_3$). A triple through $x\in A_{12}$ contains $\{l_1,l_2\}$ as leaders by S2401. S2802, S2803 in `uses` are not needed.

**S3003.**
- Clause 1: $d_{12}\ge T_*+\lceil\log_2M_{\mathrm{deep}}\rceil+7$ gives the bound. Clause 2: $1-\frac18-\frac1{32}=\frac{27}{32}$ checks, through S2403 and the atom valuations (S2804's sealed setting differs). "$\not\equiv0$" must mean non-constant, as the route's "is an affine hyperplane" requires.
- Clause 3: route line 213 uses $\frac1{32}$ for $U_{\le T_*}\cap A_{12}$, but $16\lvert L\rvert+1$ gives $\frac1{16}$, the value clause 2 uses. Proved constant: $\frac18-\frac1{16}-\frac1{64}=\frac3{64}$. "One parity per $l_3$" is the false S3001 bullet, but $\frac1{64}$ is already the two-parity bound. $C_{12}^{\mathrm{deep}}\setminus U_{\le T_*}=\emptyset$ for $e_{\mathrm{diff}}\ge e_{\mathrm{sh}}+1$ checks on all four atoms.
- Counterexample: $e_{\mathrm{sh}}=0$, $T_*=k$, $N=\binom nk$, $s\ge11$, $2^{s-6}>N+2$, $d=T_*+s\le n$. On a $d$-flat $A$ with coordinates $(y,x_1,x_2,z)$ put $c_{l_1}=\varpi^{-3}$, $c_{l_2}=-\varpi^{-3}$, $\tau_1\equiv1$, $\tau_2=i^{y}(-1)^{x_1x_2}$, so $\zeta_{12}=1$ and $Q_{12}(-1)=\{y=0,x_1=x_2=1\}$ has size $2^{d-3}$, where the pair sums to $-i\varpi^{-1}$.
- Cancel on $Q_{12}(-1)$ with coefficient $i\varpi^{-1}$: $m$ low $T_*$-flats ($m$ even, largest $\le2^{s-4}-N-1$), and the rest $W$, a dyadic union of at most $s$ flats of dimension $>T_*$, by deep pieces. Cancel on $\{y=1\}$ with $i\varpi^{-2}\mathbf 1_{\{y=1\}}-\varpi^{-1}\mathbf 1_{\{y=1,x_1=x_2=1\}}$. Add point pieces on $\Lambda_k$. This is exact, $16\lvert L\rvert+1\le2^s$, $M_{\mathrm{deep}}\le s+1$.
- $Q_{12}(-1)\cap\mathrm{Ov}_4(H_{\mathrm{deep}})=\emptyset$ and only $W$ lies in ambient-high flats, with $\lvert W\rvert\le2^{d-4}+(N+2)2^{T_*}<\frac5{64}2^d$.

## The S3000(2) pairing question

**Conclusion: S3000(2) does not have the S3261 problem.** Its web passes the S0052 pairing, with one condition on the covers stated below. The sealed S2802 is a different matter.

What the pairing needs. Put $U'=U_{\le T_*}\cup E_{\mathrm{ov},3}^{\mathrm{amb\text{-}lo}}\cup E_{\mathrm{ov},4}$, take $y\in\Lambda_k\setminus\mathrm{cl}_k(U')$, $p=p_1p_2$ as in route 04 Thm 4.2 with $p_1\vert_{U'}=0$, and $R:=\mathbf 1_{\Lambda_k}-\widetilde G$. Then $\sum_xp\,\mathbf 1_{\Lambda_k}=1$ (07 section 2.1 item 3) and $\sum_xp\,\widetilde G=1-\sum_xp\,R$. The high terms have valuation $\ge e+1$ (item 5). So the argument closes as soon as $\sum_xp\,R=0$, and since $p_1$ is known to vanish only on $U'$, the usable condition is $\mathrm{supp}\,R\subseteq U'$: a global identity on $\mathbb F_2^n$, off-layer points included. Item 4 (low pieces drop out whatever their coefficients) then applies verbatim to $R$.

Why S3000 meets it. Its identity is stated and proved at every $x\in\mathbb F_2^n\setminus U'$, not only on $\Lambda_k$.
- Off $U'\cup\mathrm{Ov}_3(H_{\mathrm{deep}})$ all corrections vanish and S2343(1) holds at all such $x$.
- At $x\in\mathrm{Ov}_3\setminus\mathrm{Ov}_4$ off $U'$: S2240(1) gives $t_{\mathrm{deep}}(x)\in\varpi^{-e_{\mathrm{sh}}}R$ on and off the layer, and the Smith system is solved on all of $\Omega_{T,a}^\circ=(C_T^{\mathrm{deep}}\setminus U_{\le T_*})\cap A_{T,a}$. So a correction flat takes the right value at off-layer points: there $\widetilde G(x)=t^H_{\mathrm{sh}}(x)+t_{\mathrm{deep}}(x)=0$.
- A correction flat breaks the identity only on $A_{T,a}\cap(U_{\le T_*}\cup\mathrm{Ov}_4(H_{\mathrm{deep}}))$, which lies in $U'$ because $E_{\mathrm{ov},4}\supseteq\mathrm{Ov}_4(H_{\mathrm{deep}})\setminus U_{\le T_*}$ as a subset of $\mathbb F_2^n$. There $p=0$.
- The threshold is right: $a=\lceil\log_2\lvert\Lambda_k\setminus U'\rvert\rceil\le a_N=\lceil\log_2\binom nk\rceil$ and depth $e=e_{\mathrm{sh}}+2$ give $T_*=a_N-1+\lceil\frac k2(e_{\mathrm{sh}}+5)\rceil$.

Contrast with S3261. There the hypothesis is $\widetilde G=0$ on $(S_t\setminus\{x_*\})\setminus U_{\mathrm{lo}}$ only, so $\widetilde G$ is free off $S_t$ and $\sum_xp\,R$ is uncontrolled, and $a_N$ is the wrong quantity. S3000 has neither defect.

Conditions on anyone citing S3000.
1. The covers must contain the full sets in $\mathbb F_2^n$. If $E_{\mathrm{ov},4}$ or $E_{\mathrm{ov},3}^{\mathrm{amb\text{-}lo}}$ covers only the part in $\Lambda_k$, then $R\ne0$ at off-layer points where $p$ may be non-zero, and the pairing fails as in S3261. Bounding $h_{\mathrm{Ov}_4\setminus U_{\le T_*}}(k)$ by in-layer counts is not allowed. Route 35 Thm 6.1(2) partitions only $(\mathrm{Ov}_4\setminus U_{\le T_*})\cap\Lambda_k$; that master inequality is not justified as written (it is not carded in S2985). Dependents of S3000 should be checked for this.
2. $\Omega_T^\circ$ must be the full cell. The in-layer set of S2801's card gives a system that does not cover off-layer points.

S2802. Route 26 Thm 3.1 is the same mechanism on hulls and passes for the same reason: its $\Omega_T^\circ$ is the full cell (lines 159, 168). The sealed card is a different statement: setting $f\vert_{\Lambda_k}=\delta_{0^n}$, in-layer $\Omega_T^\circ$ via S2801, and clause 2 applies S0052 to a local function $V_{F_*(T,a)}$ on one hull to conclude $\Omega_{T,a}^\circ=\emptyset$. That invokes no global identity, so it is the S3261 gap, and the conclusion is not in route 26, which only moves those cells out of the residual. The gadget of the S3001 note on $\mathbb F_2^n$ with $\Lambda_k\subseteq\{y=0\}$ is a deep 3-cell with in-layer hull of dimension $n-1$; its depth misses S2802's hypothesis $a_2>\lceil5k/2\rceil+3$, so this is a warning and not a refutation. S2802 is outside my batch; I recommend a re-referee against route 26 Thm 3.1. S2804 uses S2802(2) in the strong form. S3000, S3002, S3003 do not.
