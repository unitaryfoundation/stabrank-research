# Referee R22 (round 37)

Cards: S0018, S0050, S0058, S0059, S0070, S0158.

## 1. Verdicts

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S0018 | Minor | yes | Both bounds rederived: singlet contraction at a stabilizer with an identity site; cat types (1)-(3) with projection-separation. The pointer is a log whose routes 20, 23, 25 are pruned; cite `writeup/tclass/note.tex`. |
| S0050 | Overclaimed | unknown | Intrinsic cells, singleton cells, padding equivalence (up to a shift of $n$) and $K\ge3$ stand. "So no bounded-multiplicity class theorem lifts to all families" has no proof and no defined meaning. |
| S0058 | Minor | yes | Lemma 2.1, Thm 2.2, Cor 2.3, Thm 2.4, Cor 2.5 rederived, with 02 Lemmas 5.1-5.2 over $\mathbb Z[i]_{(1+i)}$. Text needs Setting 2.0 and the $T'$ hypothesis; "locally deep" means depth among $J(y)$, not per piece. |
| S0059 | Minor | yes at $\xi(T)^m$; no at the literal decimal | Props 1.2, 1.3 rederived. Exact exponent is $\log_2(4-2\sqrt2)=0.22845$, so the literal $0.2285$ fails for $m\gtrsim2\cdot10^4$. Also needs $\epsilon\le1$. One-line repair; see note. |
| S0070 | Correct | yes | Cone divisibility, sections $\ge\lvert Q\rvert/4$, cover bound, flag cap, random $L$-rich sets and the GV+RM competitor all rederived with constants. Routes 49, 55 are pruned; the recursion rederives in one line. |
| S0158 | Wrong | no | Inequality and parenthetical stand. "So the deep web meets $C_y$" fails: $n=6$, $T=0$, three integral line pieces, every layer point deep, deep web empty. The "However" part is unproved. |

## 2. Clauses that stand

**S0050.**
1. The coarsest cellwise rank-one cover of $W$ depends only on $W$ (43 Lemma 3.1), parts being read after dropping points where $\mathrm{ev}_x\vert_W=0$. For fixed $U\supseteq$ low supports, $W=\mathbf 1_{U^c}V$ depends only on the span $V$.
2. For $T<n-1$ and $n\ge3$, adding $n$ hyperplanes with independent normals makes every cell a single point (43 Prop 2.1, Prop 3.2(1)).
3. "Vacuous" stands for the bounds named in 43 Prop 3.2(3) and 46 §P.1, and for any bound that depends on the cell partition alone.
4. On a class closed under adding $\mathcal H_0$: the cell goal at $M_0$ implies no class member of size $\le M_0-n$; no member of size $\le M_0$ implies the goal at $M_0$. So "equivalent" holds up to a shift of $n$.
5. Padding forces $K\ge3$ when $n\ge3$ and $\lvert U\rvert<2^n-D_2(n)$: $\varphi$ is a bijection, so some point off $U$ has $\lvert\varphi(x)\rvert\ge3$.

**S0158.**
1. $\min_{l\in W_y}(v(b_l)+\dim(A_l\cap C_y))\le0$ stands for every decomposition over $\mathbb Q(i)$ and every layer point $y$; neither deepness nor exchange-stability is used.
2. The parenthetical stands at integer $T$: if no low piece meets $C_y$, the minimiser has $v(b_l)\le4-T$.
3. Replacement for the false clause: if $T\ge10$ is an integer and $y\notin\mathrm{cl}_5(U)$, then some high $l\in W_y$ has $v(b_l)\le2-\lceil2(T-4)/5\rceil<0$. Proof in the notes.
4. As remarks: sub-sums of $W_y$ need not be supported in $C_y$; 06 Remark 4.3 on induced decompositions.

## 3. `uses` corrections

- **S0018:** none in `uses`. Add `writeup/tclass/note.tex` to `proofs` (Lemma projbound, Cor twostep, Lemmas catproj, typefree, Thm catstep).
- **S0050:** none.
- **S0058:** invoked, not listed: S0040 (capture), S4170 (Gauss sums, rationality). Listed, not invoked: S0049 (only a comparison in a Remark). Add `attacks/round24-k5/02-schur.md` to `proofs`: Lemmas 5.1-5.2 live there, and no card states Lemma 5.1.
- **S0059:** invoked, not listed: S0040 ($F$, $\chi_\delta$ in Prop 1.3). Multiplicativity of $\xi(T^{\otimes m})$ is literature (Bravyi et al. 2019) and has no card here.
- **S0070:** none in `uses`. Put S0071 in `related`; it defines $h_Q$, $c$, $\alpha$.
- **S0158:** invoked, not listed: S4170 (Clifford sums), S0207 (behind 06 Remark 4.3). Listed, not invoked: S0151 ($B$ is a hypothesis), S4221 (only in 06 Remark 4.4, which Prop 4.2 does not use).

## 4. Notes

**S0018.** The README gives only log lines, so here is the proof, checked by hand.
- $T$. Let $T^{\otimes n}=\sum_{j\le r}c_js_j$, $r=\chi$, $n\ge3$. The stabilizer group of $s_1$ has dimension $n$ and restriction to site 1 has image of dimension $\le2$, so some signed $\sigma Q\ne I$ stabilizes $s_1$ with $Q_1=I$; take $k$ with $Q_k\ne I$. $\Pi_{-\sigma Q}$ kills $s_1$. The bra $\langle01\rvert-\langle10\rvert$ on sites $1,k$ is $\det(a,b)$ on $a\otimes b$: it kills the $T^{\otimes n}$ term and leaves $\pm\frac12\det(T,Q_kT)$ times a Pauli image of $T^{\otimes(n-2)}$, nonzero since $T$ is no Pauli eigenvector. So $\chi(T^{\otimes(n-2)})\le r-1$.
- cat. With $\pi$ the $X$-part on the stabilizer group, $\dim\pi+\dim\ker\pi=m$ gives a stabilizer of type (1) anticommuting with $Z^{\otimes m}$, (2) $Z^b$ with $b\ne0,1^m$, or (3) $X$-part of weight 2. For both signs a stabilizer map sends $\Pi\,\mathrm{cat}_m$ to a Clifford image of $\mathrm{cat}_{m-2}$: (1) $\Pi_{+Z^{\otimes m}}$ returns $\frac12\mathrm{cat}_m$, then $\langle00\rvert$; (2) $\langle00\rvert-i\langle11\rvert$ on one site in $\mathrm{supp}\,b$ and one outside gives exactly $\mathrm{cat}_{m-2}$; (3) $XX,YY$: $\langle00\rvert$ on the two sites gives $\frac12(1\pm iZ^{b_R})\mathrm{cat}_{m-2}$; $XY,YX$: $\langle01\rvert$ gives $\frac12(1\pm iZ^{b_R})\mathrm{cat}^o_{m-2}$, with $\mathrm{cat}^o=S_1X_1\mathrm{cat}$. Then project off $s_1$.

**S0050.** The route's "holds iff $\chi_\delta>n^{2+\epsilon}-n$" in Cor 3.3 is off by $n$: its proof gives the two one-way statements of §2 item 4. The last clause: padding only moves a family out of the class. If $S$ is in the class, the class theorem still bounds $\lvert S\rvert$ for $S\subseteq S^+$, so padding blocks a proof, not a statement. Read as "the class bound fails for all families" the clause would contradict open S0045-type bounds, and weak bounds such as $M\ge1$ do lift. 46 §P.4 says only that $K=2$ is not padding-stable, so 43 Cor 3.3 does not apply. Nothing in 43 or 46 states the "so".

**S0058.** Checked: dropped terms lie in a low intersection, hence in a minimal one, hence in $U$ (a non-minimal $F_Q$ sits in a nonempty low $F_{Q'}$, $Q'\subsetneq Q$). 02 Lemma 5.2 rederived; over $\mathbb Z[i]_{(1+i)}$ multiply $H$ by an odd integer. 02 Lemma 5.1 rederived. $3(1+r)\le6r$ is the last constant. Text repairs:
- Import Setting 2.0 and $T'+1\ge2k+2\lceil\log_2S\rceil+2r$, $S=N^2$.
- Cor 2.3: $T'$ is defined through $K_\Lambda$, which depends on $T'$. Fix $K_0=c\log n/\log\log n$, set $T'$ from $r_0=2K_0-1$, read the hypothesis at that $T'$; Thm 2.2 holds with $r_0\ge2K_\Lambda-1$. A $\delta$-approximant with constant $\delta<1$ is assumed.
- Cor 2.5: the route has $n^{4+2\epsilon+\eta-o(1)}$. The sealed form without $-o(1)$ holds, since $D_{4+r_0}(T')=n^{o(1)}$ for $r_0=O(\log n/\log\log n)$, $T'=O(\log n)$.
- "Locally deep high pieces" means $\lvert J(y)\rvert>(r_0+1)/2$ and $e_{J(y)}\ge2r_0$, a maximum over $J(y)$. The proof does not give many pieces each with a deep coefficient.

**S0059.** Prop 1.2: $\lVert\psi-\phi_\epsilon\rVert\le\epsilon$, the witness and Fact 1.1 all rederived. Prop 1.3 uses $r\ge q\Lambda^+(V)/F$, which needs no private source: for $\phi\in V$ with $\lVert\psi-\phi\rVert\le\delta$, $\frac{1-\delta}{1+\delta}\lVert\phi\rVert\le\lvert\langle\psi,\phi\rangle\rvert\le\sqrt{Fr/\Lambda^+}\lVert\phi\rVert$. $\mathcal T_n(\delta)$ matches $\chi_\delta$ of S0040.
- Constant. $\xi(T)=4-2\sqrt2$, so $\log_2\xi(T)=0.228447$ (S3424), which rounds to $0.2284$. $\sqrt\xi$ is a norm, so $\xi(\phi_\epsilon)\le(\sqrt N+\epsilon\,\xi(T)^{m/2})^2/(1+\epsilon^2)$. At $\epsilon=\frac12$, $m=2\cdot10^4$ this is below $\epsilon^22^{0.2285m}/2$. The inequality is true with $\xi(T)^m$ in place of $2^{0.2285m}$. BG-hardness is unaffected. Coordinator: I read this as rounding, hence Minor, but the sealed decimal is literally false.
- $\epsilon\le\delta<1$ must be imported: the factor $\frac12$ fails for $\epsilon>1$.

**S0070.** "$2^L$-divisible" is $\hat{\mathbf 1}_Q(\xi)\in2^L\mathbb Z$ for all $\xi$, as in S0071. Flag recursion: from $E_k(Q)=E_{k-1}(Q)+\sum_ia_iE_{k-1}(Q)$ and $\dim a_iE_{k-1}(Q)=h_{Q_i}(k-1)$. Here $Q_i=Q\cap\{a_i=1\}$, a nonempty proper section, and $\lvert Q_i\rvert/2^{L-1}\ge c/2$. Validity at integer $m$: $m$ flats on disjoint coordinate blocks with tag coordinates have $h=mD_{k-1}(L')$. Cor 2.2 follows. Prop 3.1: union bound and $(7/8)^{\lvert Q\rvert}$ checked; it needs $L$ large for the $0.18$. Prop 3.2: $\mathbf 1_R\in\mathrm{RM}(n-L+k,n)$ gives distance $\ge2^{L-k}$. The inner code should be the linear subcode of $\mathrm{RM}(1,e+1)$: the all-ones word has weight $2^{e+1}$. GV rate $\ge\frac12$ holds for $k\ge3$.

**S0158.** Counterexample to "the deep web meets $C_y$".
- $n=6$, $k=5$, $N=6$, $a_N=3$. Pair the coordinates: $A_1=\{1^6+e_1,1^6+e_2\}$, $A_2=\{1^6+e_3,1^6+e_4\}$, $A_3=\{1^6+e_5,1^6+e_6\}$, $\tau_l\equiv1$, $b_l=1$. Then $\mathbf 1_{\Lambda_5}=\sum_l\mathbf 1_{A_l}$.
- Rank-attaining: $X^{\otimes6}$ maps $\mathbf 1_{\Lambda_5}$ to $\mathbf 1_{\Lambda_1}$, and $\chi(W_6)=3$ (S0030). Exchange-stable: every depth is $0$ and none can be $<0$.
- Take $T=0$. All pieces are high, $U=\emptyset$, $\mathrm{thr}_0=\frac25(1-3)-3=-3.8$. $\nu_0(y)=0$ on all six points, so $\mathrm{Deep}_0=\Lambda_5$ (S4234).
- $y=1^6+e_1$: $C_y=\{y,1^6\}$, $W_y=\{1\}$, the minimum is $0$. The deep web $\{l:v(b_l)<0\}$ is empty, so it meets nothing.
- Scope: the failure lives where $\mathrm{thr}_T<0$; there every point off $U$ is deep. At $\mathrm{thr}_T\ge0$ the step is a Gap: the inequality allows a low integral piece meeting $C_y$ in one point $z\ne y$.
- Replacement: take $p_1$ of degree $\le5$ vanishing on $U$ with $p_1(y)=1$. Then $1=\sum_xp_1\mathbf 1_{C_y}\mathbf 1_{\Lambda_5}=\sum_{h\text{ high}}b_h\sum_{A_h\cap C_y}\tau_hp_1$, and each inner sum has valuation $\ge\lceil2(T-4)/5\rceil-2\ge1$ by S4170(1) with $p_1=\frac12(1-(-1)^{p_1})$.
- "However": no construction is given, and 03 itself reports none. Under open S0156, $e(b)=e^{\min}(\mathbf 1_{\Lambda_5})\le CM^\theta$ for exchange-stable $B$, with no hypothesis at all. So "no hypothesis bounds the depth" would refute S0156, and a remark cannot prove that.

## 5. Flags outside the batch

- S0049 Description cites 43 Cor 3.3 for "padding forces multiplicity $\ge3$"; Cor 3.3 has no multiplicity claim. The source is 46 §P.4.
- S0016 and S0017 also have only `attacks/round16-ideas/README.md` as `proofs`, and routes 09, 20, 23 and verifiers there are pruned.
- `attacks/round23-capture/57-target42.md` cites routes 49 and 55, and 43, 46 cite 36 and 40; all four are pruned. Not needed for my verdicts.
- `attacks/round24-k5/02-schur.md` Lemma 5.1 says $\pi_U(A)$ "embeds" in $\prod_uA_u$; it is a quotient of a subgroup. The order bound is unaffected.
- `attacks/round25-exchange/03-compression.md` Prop 4.2 and Hand-back item 6 label the failed clause and the "However" part as Proved.
