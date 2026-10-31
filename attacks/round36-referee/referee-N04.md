# Referee N04 (round 36): S2560-S2569

Proof file: `attacks/round31-argon/14-extremal-flats-krawtchouk-fanout.md`.

## 1. Verdicts

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S2560 | Minor | yes | Every clause checked. Only slip: $s_{\max}(\mathbb F_2^n)$ is a max over the empty set at $d=n$; the route's convention $0$ repairs it. |
| S2561 | Minor | yes | Injection and all bounds hold. S0740 is not a distance-3 bound; the general-$r$ clause follows from the last clause of S1640(b), with $2^{d_{\mathrm{code}}}$ when $d_{\mathrm{code}}<r$. |
| S2562 | Minor | yes | Coefficient $\frac{m-1}2+\frac1m$ comes from the middle term of S1640(b); the route covers $d_{\mathrm{rest}}<m$. Part 3 needs the last clause of S1640(b), not S0740. |
| S2563 | Minor | yes | Identity and envelope hold. $\mathrm{sgn}$ is undefined in the sealed text; the route's $\mathrm{sgn}(0)=1$ makes display and parenthetical agree. With $\mathrm{sgn}(0)=0$ the display fails at $n=2w$. |
| S2564 | Wrong | no | Parts 1, 2 hold. Part 3's chain needs $\frac\eta22^{n-d}-1>0$, false at $2^{n-d}=2/\eta$: odd-weight plane, $n=3,k=1,\eta=1,\Delta=1$. Boundary value only; $N_{>\Delta}\ge1$ survives. |
| S2565 | Wrong | no | Part 2 "in particular" fails: $k=4$, $s_0=T_2-1$, $e\ge T_2$ swap pairs. Part 1: "absorbing" undefined, not the route's theorem, double count flawed. |
| S2566 | Wrong | no | Part 2 drops the route's deep hypothesis. At $n=9,k=4$ a mixed 2-cell with coefficients $\frac12$ fails all three alternatives, Kraft sum $\frac1{16}$. Part 1 holds. |
| S2567 | Minor | yes | Part 1 holds. Part 2's proof gives $(1+f)S_{\max}$, not the sealed $1+fS_{\max}$; a sharper per-slice bound repairs it and the sealed inequality holds. |
| S2568 | Wrong | no | Counts hold. $\deg_{\mathcal A}(y)\ge|T|+1$ fails: two-term decompositions of $D^2_1$ and $D^4_2$ have outside points of degree $2=|T|$. S2141(3) is a polynomial-degree formula. |
| S2569 | Overclaimed | no | Script exists, not run here. It asserts no $s_{\max}$ meet law and checks the route's $B_k$ and $(j,p,r)$ forms, not S2563, S2561 as sealed. "(4096,12)" is a hard-coded print. |

Here $f=f(k)=\frac{k-1}2+\frac1k$ throughout.

## 2. Clauses that stand

- **S2564.** Part 1 (both displays). Part 2 (both displays). Part 3 for every $(n-d,\eta)$ with $2^{n-d}\ne2/\eta$, including the lower bound on $\max_vs_v(A)$. At $2^{n-d}=2/\eta$ the inequality $N_{>\Delta}\ge\frac\eta22^{n-d}-1$ and $N_{>\Delta}\ge1$ both hold; only "$\frac\eta22^{n-d}-1>0$" fails.
- **S2565.** Part 2 display, $s_0(A_T)=|\bigcap_{l\in T}C_0(A_l)|$, and the bound on $s_{\max}(A_T)$. In Part 1 the last assertion $d_{l_1}\le d_{123}+2T_1$ for heavy triples. The Part 1 inequality has no proof as sealed; see Notes.
- **S2566.** All of Part 1, with the support clause supplied in Notes. The final "Moreover" sentence (multiplicity $M-2$). Part 2 with the added hypothesis $W_{12}\cap\Lambda_k=\emptyset$, in the sharper form of Notes.
- **S2568.** Parts 1 and 2 up to but excluding the degree claims: containment of both subcubes in $A_T$, the weight counts $\binom{s_0}w$, $\binom{s_v}{r_0\pm2m}$, the totals $2^{s_0}-\binom{s_0}k$ and $2^{s_v-1}-\binom{s_v}{r_0}$, and membership of $y$ in every $A_l$, $l\in T$. Degree bounds that hold: $\deg_{\mathcal A}(y)\ge|T|$ always, and $\ge|T|+1$ when $\sum_{l\in T}\tilde\phi_l(y)\ne0$, in particular when $|T|=1$.
- **S2569.** As far as the script's assertions go, subject to a run: the 3310 identity checks, $d=s_0+d_{\mathrm{pair}}+d_{\mathrm{code}}$, Parseval, the route's split, distance-3 and $(j,p,r)$ forms, $C_0(A_1\cap A_2)=C_0(A_1)\cap C_0(A_2)$, and the origin law.

## 3. `uses` corrections

- **S2560.** Listed, never invoked: S0047, S0623, S2140. Keep S1640 (definitions only). Nothing here depends on an open or conditional card, so dropping S0623 is worthwhile with over 200 cards downstream.
- **S2561.** S0740 listed and cited as "the distance-3 layer bound", but S0740 is the low-count theorem: replace by the last clause of S1640(b), already listed. S0047 is used only for $E_{2p}\le D_{2p}$: S0065 Lemma 2.1 is the exact reference.
- **S2562.** Listed, never validly invoked: S0047, S0740, S1642, S2561. Keep S1640, S2560.
- **S2563.** S0004 never invoked. The proof needs no card.
- **S2564.** S0004 and S1640 never invoked. S1643 is cited for the Krawtchouk Fourier expansion, which it does not contain: drop it; the expansion is one line (route 14, Theorem 4.2 proof). Keep S2560, S2563. S1644 is named in the Statement but only as a label.
- **S2565.** S2140, S2141 never invoked. S2242, S2243 are invoked for bounds they do not state. S2244 is invoked in the Statement ("setting", "absorbing"), not listed, and deprecated. S0065 Lemma 2.1 is the reference for Case A rather than S0047.
- **S2566.** S0065 is cited for stabilizer groups and S0425 for the shape of a phase locus; neither says this. S2260, S2263 contain no Kraft inequality. S2140 never invoked. Not listed: the literature pointer `2610.06819v1` Lemma 3.2, and S2241(2) for the mixed-cell case.
- **S2567.** Listed, never invoked: S0047, S2140, S2561. S2241 is cited for double counting it does not contain; drop it. Add S1640 for the repair. Keep S2560, S2562.
- **S2568.** Listed, never invoked: S1640, S2140. S2141(3) is cited as an "outside-cancellation degree bound"; it is an $\mathbb F_2$-degree formula on subcubes, so drop it. Keep S2560.
- **S2569.** S1640 not exercised by the script. The others are the objects it tests.

## 4. Notes

**S2560.** Checked $Mx=\bar M\pi(x)$, $\mathrm{rank}\,\bar M=n-d$, $\ker\pi=V_{\mathrm{pair}}(A)$, the distance bound, the coset-weight clause. Meet law: $\mathrm{dir}(A_T)=\bigcap_l\mathrm{dir}(A_l)$ since $A_T\ne\emptyset$, and the column of $i$ in the stacked parity checks is $(m^{(l)}_i)_l$. Part 2 extends verbatim to $\dim A_T=0$, which the header $1\le d$ excludes though users need it.

**S2561.** Checked the map $z\mapsto(u,(a_v),y)$ with $a_v=\min S_v$; $|y\cap C_v|=w_v-u_v$ is even, so $y\in V_{\mathrm{pair}}\cap\Lambda_{2p}$, and $\mathrm{supp}\,z$ is recovered. $N_2^{\mathrm{odd}}$: $s_vs_w\le s_{\max}(s_v+s_w)/2$ over the disjoint class pairs, which avoid classes $0,b$. Second general-$r$ bound: $\bar A$ has no free coordinates and no swap pairs, so $\sigma(\bar A)=1$ and S1640(b) applies when $d_{\mathrm{code}}\ge r$. For $d_{\mathrm{code}}<r$, $N_r(\bar A)\le2^{d_{\mathrm{code}}}=D_{r-1}(d_{\mathrm{code}})$.

**S2562.** S1640(b)'s final display has $\frac m2$, but its middle term equals $D_{m-1}(d)+\frac{m-1}2\sigma\binom{d-1}{m-1}+\frac\sigma m\binom d{m-1}$, which gives the coefficient used. The card omits $d_{\mathrm{rest}}<m$; the route covers it by $2^{d_{\mathrm{rest}}}=D_{m-1}(d_{\mathrm{rest}})$. $f$ is nondecreasing on $k\ge1$, and Vandermonde gives $\sum_{j\le k-1}\binom{s_0}jD_{k-1-j}(d-s_0)=D_{k-1}(d)$. The $j=k-1$ term vanishes when $0\in A$ because $C_0(A_{\mathrm{rest}})=\emptyset$. Part 3 is sound once S0740 is replaced as in Section 3.

**S2563.** $[t^k](1-t^2)^m(1\pm t)^b$ checked in both cases. Example of the convention issue: $n=2,w=1,k=2$ has $K=-1$; the display gives $-1$ with $\mathrm{sgn}(0)=1$ and $0$ with $\mathrm{sgn}(0)=0$. The card's "$0^0=1$" suggests the second, the route says the first. The parenthetical states the right value, so the Statement is consistent under the route's definition. "Monotone" in the clause title is not claimed in the clause. The $B_0$, $B_1$ values and the $\sqrt{\theta n}$ bound are immediate.

**S2564.** Counterexample to the chain in Part 3: $n=3$, $k=1$, $\eta=1$, $\Delta=1$, $A=\{x_1+x_2+x_3=1\}$, $d=2$. Hypotheses: $k\le n/2$; the only admissible $b\le\Delta$ is $1$ and $B_1(1;3)=1\le\frac12\binom31$; $|A\cap\Lambda_1|=3=\eta\binom31$. Small codimension: $1<\log_22=1$ is false. Biased alternative: $N_{>1}=1$ but $\frac\eta22^{n-d}-1=0$, so "$\ldots>0$" reads $0>0$. Every $\eta=2^{1-c}$ behaves the same way. The card's proof treats only $2^{n-d}>2/\eta$.
Severity is low and I record Wrong because the definitions leave no other box. Repair: "$\le$" in Small codimension, or $N_{>\Delta}\ge\max(1,\frac\eta22^{n-d}-1)$. The second is true: Part 2 gives $\frac\eta2\le\frac{N+1}{2^{n-d}}(1-\frac\eta2)$, so $N+1>\frac\eta22^{n-d}$. Also, $\max_bB_k(b;n)\le\binom nk$ is unproved in the card; it follows from $(1+t^2)\preceq(1+t)^2$ coefficientwise.

**S2565.** Counterexample to "in particular": let $A=\mathbb F_2^{s_0}\times\{(y,y):y\in\mathbb F_2^e\}$, so $0\in A$, $s_{\max}=2$, $d=s_0+e$, realised as $A_{l_1}=A_{l_2}$ by adding $\pm\tau\mathbf 1_A$ to any decomposition. For $k=4$: $|A\cap\Lambda_4|=\binom{s_0}4+\binom{s_0}2e+\binom e2$. With $T_2=10$, $s_0=9$, $e=10$: $d=19$, $(T_2^4/2)^{1/3}\approx17.1$, count $531>256=D_4(9)$. For $e\ge T_2\ge4$ the bound always fails, and $(T_2^4/2)^{1/3}\gg T_2$, so no constant in the $\Theta$ saves it. The proof would need $(1+fs_{\max})D_{k-1}(d_T)\le D_{k-1}(T_2-1)$, not $T_2^k$.
Part 1: S2242-S2244 contain no absorption of pairs by affine span (they absorb low-dimensional flats), and S2244 has no $d_{123}$. Route Theorem 5.1 is a different statement. Double count: with $f$ far $l_2$ among $m=\deg-1$, a point contributes only $\frac fm+\binom{m-f}2/\binom m2\ge\frac{3m-4}{4(m-1)}$, so the proof loses up to a factor 2 and the sealed constant 1 is unproved. If absorbing means deleting the points of absorbed pairs, then surviving $x$ have $d_{l_1}\le D+2T_1$, hence $|U^{\mathrm{sliced}}|\le|I_{\ge D}|D_k(D+2T_1)$ and the inequality is trivial for $M\ge3$. If points are kept, it fails for high-dimensional flats. $M\ge3$ is also unstated.

**S2566.** Counterexample to Part 2. $n=9$, $k=4$, $M=3$. $G=\{x:x_{2i-1}+x_{2i}=1,\ i\le4\}$, $\dim G=5$; $F=G\cap\{x_9=0\}\subseteq\Lambda_4$, $|F|=16$; $G\setminus F$ has weight 5. Fix $x_0\in F$. Terms: $\tilde\phi_1=\frac12\mathbf 1_G$, $\tilde\phi_2=\frac12(-1)^{x_9}\mathbf 1_G$, $\pm\delta_{x_0}$, and $\delta_y$ for the 110 points $y\in\Lambda_4\setminus F$. The sum is $\mathbf 1_{\Lambda_4}$. $A_{12}=G$; $x_0$ has degree $4\ge3$. Alternative 1 fails: $\bar\tau_1\tau_2=(-1)^{x_9}$. Alternative 2 fails: $W_{12}=G\setminus\{x_0\}\ne\emptyset$ and the pair sums to $1$ on $F\setminus\{x_0\}$. Alternative 3 fails: only the two $\{x_0\}$ meet $G$, Kraft sum $2\cdot2^{-5}=\frac1{16}<\frac18$. Replacing $\pm\delta_{x_0}$ by $\frac12(\pm\delta_{x_0}+\delta_z)$, $z\in\Lambda_4\setminus F$, drops $\delta_z$ and makes the terms independent, with the same failure.
Cause: the card's proof asserts $W_{12}\subseteq A_{12}\setminus\Lambda_k$, a non sequitur; the hypothesis gives one layer point of high degree only. The route has deep hypotheses that exclude this case (S2241(2): $v_\varpi(\frac12)=-2$). Successor: if $W_{12}\cap\Lambda_k=\emptyset$ then $\bar\tau_{l_1}\tau_{l_2}$ is constant on $A_{12}$ or the Kraft sum is $\ge\frac14$: $W_{12}$ lies in one level set of density $\le\frac34$.
Part 1: S2260, S2263 unused. Own proof: $|\langle s_{l_1},s_{l_2}\rangle|^2=2^{-t}$, $t=c(l_1,l_2)+c(l_2,l_1)$, forces the signed common stabilizer $S_\cap$ to have rank $n-t$, so its code has dimension $2^t$ and contains both. It contains the $Z$-type elements $h\perp\mathrm{dir}(A_{l_1})+\mathrm{dir}(A_{l_2})$ with sign $(-1)^{h\cdot x_0}$, $x_0\in A_{12}$, which gives the support clause that neither proof addresses. I could not read Sinha-Lovitz; this replaces it.

**S2567.** Part 2: for $T\in\mathcal T_{\mathrm{small}}$ the proof bounds $D_{k-1}(d_T)$ by $S_{\max}D_{k-1}(D_t)$, giving bracket coefficient $(1+f)S_{\max}$. Repair, for $s_{\max}\ge1$: $|A_{\mathrm{rest}}\cap\Lambda_m|\le g(m)s_{\max}D_{m-1}(d_{\mathrm{rest}})$ with $g(1)=g(2)=1$, $g(m)=\frac43$ for $m\ge3$. Case $m=1$ is $s_b$; $m=2$ is $\sum\binom{s_v}2$ or $\sum s_vs_w$ over $u\le d_{\mathrm{code}}+1$ class pairs; $m\ge3$ is the information-set count $D_{m-1}+\frac{s_{\max}}m\binom{d_{\mathrm{rest}}}{m-1}$, since completions of an $(m-1)$-set lie in one class. Vandermonde gives $|A\cap\Lambda_k|\le\binom{s_0}k\mathbf 1_{0\in A}+f(k)s_{\max}D_{k-1}(d)$, which finishes Part 2. If $s_{\max}=0$ then $A_T=\mathbb F_2^n$ and $\binom{s_0}k\le\binom{S_0}k$. The dichotomy follows, and classes refine by S2560(2). Terms with $A_T=\emptyset$ read as $0$.

**S2568.** Part 1: $n=2$, $k=1$, $\tilde\phi_1=\frac12\mathbf 1_{\mathbb F_2^2}$, $\tilde\phi_2=-\frac12(-1)^{x_1+x_2}\mathbf 1_{\mathbb F_2^2}$; sum $\mathbf 1_{\Lambda_1}$. $T=\{1,2\}$, $0\in A_T$, $s_0=2=k+1$. The points $00,11$ have degree $2<3$. For $k\ge2$ add $\pm\mathbf 1_Q$ on a coordinate subcube $Q\ni0$ of dimension $k+1$ to the singleton decomposition. Part 2: $n=4$, $k=2$, $A=\{|x|\text{ even}\}$, $\tilde\phi_1=\frac12\mathbf 1_A$, $\tilde\phi_2=-\frac12i^{|x|}\mathbf 1_A$; sum $\mathbf 1_{\Lambda_2}$. With $T=\{1,2\}$, $s_v=4$, $x_0=1100$, $r_0=2$, the outside points $0000,1111$ have degree $2<3$. The card's own proof says only $\ge|T|$ in general, contradicting its Statement. The degree claim is not in the route.

**S2569.** `scripts/r31_14_check.py` exists and I read it; I did not run it. Confirmed: $\sum_{n\le20}(n+1)^2=3310$, ranges $6\le n\le11$, $2\le k\le5$. Mismatches: (a) lines 264-265 assert only the $C_0$ and origin laws, so the sealed $s_{\max}(A_1\cap A_2)$ clause is unchecked; (b) line 122 uses $\lfloor n/2\rfloor$, the route's $B_k$, not S2563's; (c) the $(j,p,r)$ check uses the route's $\min(\binom Pp,D_{2p})$ and upper bounds on $N_r^{\mathrm{odd}}$, not S2561's $N_r^{\mathrm{odd}}$; (d) only the second line of S2562(1) is checked; (e) line 112 prints "(4096, 12)" as a literal, while the largest array is $(2048,11)$; (f) S2564's layer bounds and dichotomy, and the class meet law of S2560(2), are not tested, so "verifies the identities and bounds" overclaims. Mode 3's comment says distinct columns but its code is random.

## 5. Flags outside the batch

- S1640(b) has removable slack: the information-set count gives $D_{k-1}(d)+\frac\sigma k\binom d{k-1}$, no $\frac{k-1}2$ term; every card using $(\frac k2+\frac1k)\sigma$ can improve.
- Users of S2566 Part 2 and of the S2568 degree clauses need checking; the valid replacement for S2566 is in the Notes.
- Any card repeating "outside-cancellation degree bound S2141(3)" carries the same misattribution.
- Route 14 Theorem 5.2 keeps the deep hypotheses; a successor to S2566 could also seal that deep version.
- S2565's Statement still leans on deprecated S2244; S4064 is its named successor.
- "Resolving S1644" in S2564 is a label: S1644 is a proved obstruction, not an open gap.
- Process: my first batch print ran past `## Statement` and showed the round-35 `uses` notes in the History of S2565 and S2566; they say nothing on correctness. No referee file was opened.
