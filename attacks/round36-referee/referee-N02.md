# Referee N02, round 36: S2420-S2424

Proof file: `attacks/round31-argon/07-repair-s2144-outside-layer-carry.md`.

Verdicts were written before any referee file or the History of a batch card was opened.
Neither `47-referee-round31-wave1-wave2-key-chains.md` nor any other referee file was read.

## 1. Verdicts

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S2420 | Wrong | no | First display of clause 2 fails for $d\le T_*$: a piece of $L$ containing $A_T$ costs $2^d$, not $2^{d-1}$. Explicit decomposition in Notes. Clause 1 and the "in particular" are proved. |
| S2421 | Wrong | no | Clause 3 treats $a_{\max}(V_T)$ as an $L_B$ exponent, but S0100 defines it over $L_S(V_T)$. Example: $c_1=c_2=1/2$ on $1,(-1)^{x_1}$ has $a_{\max}=0$, depth 2. Clauses 1, 2 proved. |
| S2422 | Gap | unknown | The "in particular" of clause 1 rests on S2421(3) and undefined $\bar s$. Smith repair needs $\bar s\ge s$ ($s(4)=5$); under S2148's $\bar s$ the clause is false. All else proved. |
| S2423 | Minor | yes | S2142(2) does not apply to $B_T^{\mathrm{hi}}$ (its $t_{\mathrm{sh}}$ hypothesis fails); a two-line atom construction repairs it. $\mu=0$ window undefined but vacuous. Every other clause checked. |
| S2424 | Gap | unknown | Sealed clause 1 (flats, $\bar e$) is not route Theorem 5.1(1) (acells, $s_{\mathbb R}$). Smith repair works except at $\mu_0=4$: $\bar e(4)=4$ is an $L_S$ bound, cell ceiling is $s(4)=5$. |

Wrong on S2420 and S2421 concerns one clause each, and neither clause is used by another card in this batch as sealed, apart from S2422 on S2421(3). See section 2 before tainting downstream cards.

## 2. Clauses that stand

**S2420.**
- Clause 1, in full: the pivot bound, the injection, and both inequalities.
- The "in particular" of clause 2, for every $C\ge1$, including $\frac78$ at $C=3$ under $2^d\ge 16D_k(d)$.
- The first display of clause 2 whenever $d>T_*$, and for all $d$ with $\min(d-1,T_*)$ replaced by $\min(d,T_*)$.

**S2421.**
- Clause 1 and clause 2, in full.
- Clause 3 in either corrected form:
  - $\varpi^{e_{\mathrm{sh}}+a_{\max}(V_T)}g_T^{\mathrm{deep}}\in L_S(V_T)$, a replacement by stabilizer states of $V_T$ that may live on subflats of $A_T$.
  - Coefficients on $I(T)$ of depth at most $e_{\mathrm{sh}}+s(\rho_T)$, with $s$ the Smith ceiling of S2100(ii). With independent phases this gives $\max_{l\in T}(-v_\varpi(c_l))\le e_{\mathrm{sh}}+s(|T|)$.

**S2422.**
- The closed form for $d_{\mathrm{cut}}$; it agrees with the recursion.
- First sentence of clause 1.
- Clause 2, in full, reading $B_T,P_T^{\ne0}$ as the atom sums defined in the route.
- The "in particular" of clause 1, under two conditions: $\bar s(\mu)\ge s(\mu)$, and no piece of $H$ has valuation in $[-(e_{\mathrm{sh}}+\bar s(\mu_0)),\,-e_{\mathrm{sh}}-1]$. The second is the literal reading of "if $H_{\mathrm{deep}}=\dots$" in the setting of S2421.

**S2424.**
- For $\mu_0\in\{1,2,3\}$ and $\mu_0\ge5$: clauses 1, 2, 3, by the repair in Notes.
- For every $\mu_0$: clause 2 follows from clause 1 by S0052, and clause 3 from clause 2. So at $\mu_0=4$ all three hold with $\bar e(4)$ replaced by $5$, which also changes $T_*$ and so is a different statement.

## 3. `uses` corrections

- **S2420.** Listed, never invoked: S0001, S0065, S2140. The proof is self-contained. Notation comes from S0041, not listed.
- **S2421.** Listed, never invoked in a sealed clause: S2420 (only a route parenthesis on $\Omega_T^{\mathrm{out}}$). Missing: S0100, which defines $a_{\max}$; and S2100, needed for the corrected clause 3 and for $s$. S2142 is cited for atom degrees, which its Description states and its Statement does not.
- **S2422.** Missing: S2100, for the repair of the "in particular". S2240 is used only through S2421. S2142 does not define $P_T^{\ne0}$.
- **S2423.** Listed, never invoked: S0065, S2140. S2420 is cited but the fact needed is $h_A(k)\le D_k(\dim A)$, which is S0047's last inequality, so S2420 can go. S2142(2) is cited but does not apply as sealed.
- **S2424.** Listed, not needed for the sealed text: S2243 (motivation), S2260 (acell variant only), S2420, and S0425 (only for $\bar e(4)$). Missing: S2100 (Smith ceiling on point sets, definition of $s$), S0047 (Hilbert bound), S0622 (named in the conclusion).

## 4. Notes

**S2420, counterexample to the first display of clause 2.** Take $n=6$, $k=1$, $T_*=4$. Pieces with coefficient $1$ and trivial phase: $l=0$ on $F=\{x_5=x_6=0\}$ (dim 4), $l=1$ on $\{x_6=0\}$, $l=2$ on $\{x_5=0\}$ (dim 5). The remainder $\mathbf 1_{\Lambda_1}-\mathbf 1_F-\mathbf 1_{x_6=0}-\mathbf 1_{x_5=0}$ is a $\mathbb Q$-combination of the 64 characters $(-1)^{a\cdot x}$, full-support states; drop zero terms.
- Then $L=\{0\}$. Take $H'=T=\{1,2\}$: $A_T=F$, $d=4$, $T$ is flat-closed, $H'\setminus T=\emptyset$ so $d_{\mathrm{cut}}$ is free.
- Since $U_{\le T_*}=F=A_T$, we get $\Omega_T^{\mathrm{out}}=\emptyset$.
- The sealed right side is $16-D_1(4)-1\cdot2^{\min(3,4)}-0=16-5-8=3$, so the display says $0\ge3$.
- Same shape at $k=0$: $n=4$, $T_*=2$, $F=\{x_3=x_4=0\}$ gives $0\ge1$.
- Route line 64 justifies $\dim\le d-1$ only "if $d>T_*$". For $d\le T_*$ nothing makes $A_T\cap A_l$ proper. The "in particular" assumes $d>T_*$, so it is safe.

**S2421, counterexample to clause 3.** Take $n=8$, $k=1$, $T_*=1$, $e_{\mathrm{sh}}=0$, and
$$\mathbf 1_{\Lambda_1}=\tfrac12\cdot1+\tfrac12(-1)^{x_1}-\mathbf 1_{\{x_1=0\}}+\sum_{i=1}^8\mathbf 1_{\{e_i\}}.$$
- The first three terms cancel. $L$ is the 8 points, $H_{\mathrm{sh}}=\{3\}$, $H_{\mathrm{deep}}=\{1,2\}$, $T=\{1,2\}$, $A_T=\mathbb F_2^8$, $\rho_T=2$, $r_\lambda=0$.
- Hypothesis of (2): $8<2^{8-4}$. And $g_T^{\mathrm{deep}}=\mathbf 1_{\{x_1=0\}}$ is integral.
- $V_T$ contains the stabilizer states $\mathbf 1_{\{x_1=0\}},\mathbf 1_{\{x_1=1\}}$, so $L_{V_T}=L_S(V_T)$ and $a_{\max}(V_T)=0$ by S0100.
- $I(T)=T$ and coefficients are unique, so $\tilde c=(\frac12,\frac12)$ with depth $2>0$. Both sentences of clause 3 fail.
- The slip is at route line 103: "the definition of $a_{\max}$ guarantees" membership in the lattice of $\{\tau_l\}_{l\in I(T)}$. It gives $L_S(V_T)$ only. S2100's Description records the same distinction ($a_{\max}=0$, $e(B^{\mathrm{cell}})=5$).

**S2422.** Sentence 1 of clause 1 and clause 2 follow by the route's count; I rechecked the strict inequalities and the Reed-Muller thresholds.
- Repair of the "in particular": with independent phases, take a nonsingular row-submatrix $N'$ of the atom matrix. Then $c=N'^{-1}y$ with $y\in\varpi^{-e_{\mathrm{sh}}}R^{|T|}$, so depth is at most $e_{\mathrm{sh}}+s(|T|)$. This replaces S2421(3).
- $\bar s$ is undefined in the sealed text and in `uses`. The only definition I found is deprecated S2148: $\bar s(\mu)=\sum_{j<\mu}v_2(j!)$, so $\bar s(2)=0$.
- Under that $\bar s$ the clause is false: the S2421 example with $n=13$, $\mu_0=2$ has $M=16$, $d_{\mathrm{cut}}(2)=1+6+4+1=12$, $\dim A_T=13$.
- If $\bar s(4)=4$ were intended (the $a_{\max}$ ceiling), step fails at $\mu_0\ge4$ on the 48 patterns of S0425, where the $L_B$ exponent is 5.
- Band warning: treating band pieces as shallow is false. Use $\frac14\cdot1+\frac14(-1)^{x_1}-\frac12\mathbf 1_{\{x_1=0\}}+\sum\mathbf 1_{\{e_i\}}$ with $e_{\mathrm{sh}}=0$, $\bar s(2)=2$.
- At $|T'|>\mu_0$, flats inside $U$ can exceed dimension $T_*$, so sentence 1 does not apply verbatim in the base case. The route's count of $U_T^{H_{\mathrm{deep}}}\setminus U$ handles it. For non-closed $T$ with $|\bar T|>\mu_0$, use $2^{\dim A_T}\le|L|2^{T_*}$.
- In the "absorbing" parenthesis, $M$ must count the absorbed flats (as zero-coefficient pieces), else the count fails.

**S2423.** Repair: on $A_T$ set $B_T^{\mathrm{hi}}$ to the sum of atom indicators whose constant value $\Theta$ is integral with $\Theta\not\equiv0\pmod\varpi$. Degree is at most $2\rho_T+r_\lambda(T)$, and it matches $t_{\mathrm{hi}}\bmod\varpi$ on $C_T^{W}\setminus U_{\le T_0}$, since $t_{\mathrm{hi}}=g_T\in R$ there.
- Checked: the mod-2 Möbius step ($2^{|T^*\setminus T|}$ is even for $T\ne T^*$); $\mathbf 1_O\perp\mathrm{RM}(k+a_N,n)$; $O\setminus U=\Lambda_k\setminus U$; S0047 with $D=k+a_N$; both inequalities; the real-phase variant; clause 2 by codimension subadditivity.
- $\tau_l$ must be Clifford phases, as in S0041; "$\tau_l(x)\in\mu_4$" alone is not enough.

**S2424.** Repair for $\mu_0\ne4$: on $\Omega_T^\circ$ the rows of $N$ give $\varpi^{e_{\mathrm{sh}}}g_T\in R^{\Omega}$ in the column space. The largest invariant factor is at most $s(\mathrm{rank})\le s(\mu_0)\le\bar e(\mu_0)$ for $\mu_0=2,3$ and $\mu_0\ge5$ ($\mu_0=1$ has no $T$), which gives $\tilde f_T$ on $A_T$. Then the Möbius identity of the route gives clause 1.
- $\mu_0=4$: S0425 is single-flat with all atoms present, and in $L_S$. Its exceptional patterns have $L_B$ exponent 5, and the $L_S$ states live on atoms, so pieces leave the family $\{A_T\}$. Punctured rows also lose realisability. Route line 227 asserts $\bar e(4)=4$ on $A_T$ with no argument.
- Clause 2: S0052 needs an exact decomposition, which the route does not spell out. Add point states on the support of $\mathbf 1_{\Lambda_k}-\widetilde G_{\mathrm{hi}}\subseteq U_{\le T_*}\cup E_{\mathrm{ov}}\cup\bigcup\mathcal F$; these are low pieces with no valuation constraint. The term $D_{k-1}(n)$ is then unnecessary.
- Clause 3: arithmetic checked, including $\epsilon<\frac k{2\mu_0}-1<\frac k{\mu_0}-2$. The hypothesis must hold for all large $n$ to reach S0622; the sealed text omits this. Constants also depend on $e_{\mathrm{sh}}$. $H_{\mathrm{sh}}$, $T_{\mathrm{deep}}$, $\mu_R$ are undefined in the card.

## 5. Flags outside the batch

- S2102: $\bar e(4)=4$ is unsupported under truncation. A $|T|=4$ cell meeting $H_4$ is non-flat with ceiling $s(4)=5$, and Corollary 1.7's $|T|\le\mu-1$ needs $H_\mu=\emptyset$. Route 22 line 144 also claims $\max\epsilon_T\le\bar e(\mu)$, contradicting S2100. S2260 carries a proviso for this; S2102 does not.
- S2148 (deprecated) holds the only definition of $\bar s$ I found, and it is not a ceiling: $\bar s(2)=0$ while the sieve pair has $a_{\max}=2$.
- Every user of S2421(3) or the S2422(1) "in particular" needs rechecking for $a_{\max}$ read as an $L_B$ exponent. S2783 ("sharpened S2422") is one by title; I could not search the rest.
- Every user of the first display of S2420(2) at $d\le T_*$ needs rechecking. I could not search; route 07 itself uses clause 1 and the "in particular" only.
- S2240: hypothesis $T_*\ge k$ is not needed for clauses 1, 2, and S2421 cites it at $T_*\ge0$.
- Route 07 §0 and Lemma 1.1 say $2^d>8D_k(d)$ suffices for $\frac78$ at $C=3$. It gives only $\frac{13}{16}$; the sealed hypothesis is $2^d\ge16D_k(d)$. Users quoting the route need checking.
- S2420 and S2424 each bundle several claims (README rule 6); successors could split them.
