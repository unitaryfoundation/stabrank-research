# Referee Q09 (group P05)

Round 38, date 2026-10-31. Cards S4360-S4364; roots S3066, S3385, S3560. Checked by hand against the cards and `attacks/round38-prove/P05-note.md`. Every cited card in `uses` is `refereed` or a definition, except the new S4361, S4362, which are in this batch and were checked here.

## Verdicts

| id | verdict | holds as sealed? | decisive reason, at most 40 words |
|---|---|---|---|
| S4360 | Correct | yes | Set identity, Smith step on $N_J$, recursion collapse to $f_{l,T_0,a_0}$ and S4170(3) all rederived; $s_{\mathbb R}$ list $2,4,4,6,8,10$ matches S2100(ii), S2260(b), S4243(1). |
| S4361 | Minor | yes | Clauses 1-3 and the degree bound in 4 rederived. Last sentence: "types" must mean the cases where those cards conclude $P_T^{\in\mu_4}\equiv0$ on $A_{T'}$; S3700 has a condition. Repair in notes. |
| S4362 | Correct | yes | All sub-cases of (a)-(f) rederived: each support avoids $\mathcal Z$, degrees $\le b/2$, $\mathcal N_\psi\subseteq\mathcal N_{\mathrm{vis}}$, identity for $P$ on $W$. Valuations hold in (b), (c), (f). |
| S4363 | Correct | yes | Count on $E$, Pascal persistence and clause 3 rederived. All $D_k$ values and all 24 table entries recomputed independently; every entry right. |
| S4364 | Correct | yes | Maximal isotropic $Y$ has codimension $r_{12}$; polar form gives affine $\beta_{12}$ on leaves; containment is S3681; $m_1=0$ atom is S3680 with S3681. |

## Roots

| root | what the prover claims | confirmed? | reason, at most 40 words |
|---|---|---|---|
| S3066 | Ill-posed, not refuted: Law 3 undefined, all sources dead, Laws 1, 4 fail without optimality; sound content on live cards, target S3902 | yes, with a caveat | $\Delta_e$, $\mathcal G_2(k)$, $\mathcal G_3^{\mathrm{symp}}$ have no definition in the card, `uses` or S2622; statuses, X1, X3 rechecked. Caveat: Law 2 has no live card; S3902 holds Law 3's forest only. |
| S3385 | $\hat q_{\mathrm{lock}}$ undefined; line $P^{\in R^\times}\equiv1$, $b^*=0$ false top-down; rest in S4361, S4362 | yes | Symbol occurs only on S3385 and route 07, as a property. Counterexample checked entry by entry; clauses 2, 3 fail under first-case reading. Under largest-case reading $b^*=2$: the readings differ. |
| S3560 | Clauses 1, 2 true; clause 3 lacks closure parameter and ceiling, readings differ; corrections only for $3\le m\le8$ | yes | Fourier example meets the hypotheses at $e_{\mathrm{sh}}=0$; annihilation would give $\binom nk\le0$. No web carded at $m=2$ or $m\ge9$. S3560(2) sits in S2940(2), not S4360(1). |

## Notes

**S4360.** Clause 2: $v$ lies in the $\mathbb Q(i)$-column space of $N$, hence of $N_J$; Smith form of $N_J$ gives $\varpi^{e_{\mathrm{sh}}+v(d_\rho)}z\in R^J$. $N_J$ has full column rank $\rho$, which is the shape of S4243(1). Rank $\rho\ge1$ since the fibre is non-empty. Clause 4: the corrections live at $x$ are exactly $(S,a_0|_S)\in\mathcal H^{\mathrm{amb}}$ with $S\subseteq T_0$, the same index set as the recursion, and $(T_0,a_0)\in\mathcal H^{\mathrm{amb}}$ because $x$ is off $\mathrm{Ov}^{\mathrm{amb\text{-}lo}}$. Clause 5: $T_*\ge k$ is automatic at the threshold. Description only: "Clauses 1, 2 of S3560 are clause 1 here" is loose, since S3560(2) has no $U_{\le T_*}$ removed; it is S2940(2), which is in `uses`.

**S4361.** Repair of the last sentence of clause 4: replace "for $T'$ of the types of S3981, S3700, S3701" by "for $T'$ on which S3981, S3700 or S3701 gives $P_T^{\in\mu_4}\equiv0$ on $A_{T'}$". At $\omega(x)=-1$ with $c_{l'_1}-c_{l'_2}\in\mu_4$, S3700 gives $g_T^H(x)\in\mu_4$, so its setting alone does not suffice. Then $f_{\mathbf 1_{\mathcal N}}\equiv0$ on $(E\cap A_{l'})\setminus U_{\le T_*}$ is immediate. Clause 2 at $2t\ge\dim F$ is trivially true. At $m=1$: $\mathcal Z=\emptyset$, $\psi\equiv1$. `uses`: clause 4 needs $g_T^H(x_0)=1$ for $\rho_{\mathrm{eff}}\ge1$, which is S2621(1); add S2621, or note it is reached through S3987.

**S4362.** $\mathbf 1_{\{0,w\}}$ has even support, so degree $\le m-2$. (b): non-zero points of $Y$ have $q_2=1$, or are $(0,1,0)$ or $(0,1,1)$, off $\mathcal Z$ by the split. (c): third sub-case uses $\Sigma^\flat(0,1,1)=\eta_0=\frac12(\eta_0+\eta_0)\in\mathcal U(\eta_0)$. (e): four points in $\mathcal Z$ force $\eta_0=0$. (f): $m=3$, $(1,1)$ has valuation $-e_1$ since $e_1>e_3$. Identity on $W$: a point on no external high piece is an unpunctured zero; a point on $l'\notin\mathcal N_{\mathrm{vis}}$ has $P=0$ by definition. Cases (b), (c), (d), (e) match Hierarchies I, II ($e_3\ge2$), II ($e_3=1$), III of S4280. The Description's automatic-lock example follows from S3381(1): $v(g_T^H)=2-e_1\ne-e_{l'}$.

**S4363.** Clause 1: $2^{d-b}\le2^{d-2t}\le(|L|+1)2^{T_*}$, using $\binom nk\le2^{a_N}\le2^{T_*}$. Clause 2: $D_k(d+1)=D_k(d)+D_{k-1}(d)\le2D_k(d)$. Table: I recomputed $D_3$, $D_5$, $D_7$ from binomials, including the near misses $128<130$, $16384<16664$, $131072<137980$, $524288<536155$, $32768<35443$. $D=0$ gives $k+1$ since $D_k(k+1)=2^{k+1}-1$. Clause 3: $2^{d'-2t}-D_k(d')\ge2^{d'-b}-D_k(d')>2^{d'-b-1}$. Works at $k=1$; no closure is used. The rows of the sealed S3388 table that I read agree with $(d_0^*(b,k),d_0^*(b+1,k))$.

**S4364.** A maximal totally isotropic subspace contains the radical and is Lagrangian in the quotient: dimension $N-r$. $\mu_4$ decomposes uniquely as $i^a(-1)^b$, $a,b\in\{0,1\}$, so $Q_{12}$ is the joint level set. $r_{12}=0$ and empty $F\cap A_T$ are fine. The Description's example was rechecked: $\varpi^{-3}(1+i)+i\varpi^{-2}-\varpi^{-1}=0$, and at $e=(3,3,2,1)$, $e_{\mathrm{sh}}=0$ it satisfies S3680, S3681 with $\Lambda_T\equiv1$. The note's "$\ell_{1j}=\lambda_{l_1}\oplus\lambda_{l_j}$" is off by a constant when $\overline{\kappa_{l_1}}\kappa_{l_j}=\pm i$; only affinity is used.

**S3385 counterexample.** $c_1+ic_2=1$, $c_1-ic_2=-3i$, so the three pieces sum to $\mathbf 1_{A\setminus Y}$. $A\setminus Y=\{x_j+v\}$ of weight $k+|v|$, and $Y$ has weight $\ge k+2$. So $\Omega_T^\circ=\{x_1,x_2,x_3\}$ with $a=0$, $x_1,y\notin U_{\le T_*}$, $e_1=e_2=1$, $\rho_{\mathrm{eff}}(T,E)=2$, no phantom subcluster of $T$. $g_H^H\equiv0$ on $Y$. $l'$ is invisible only if no Branch A condition applies: S3381(3) needs $m\ge3$, $e_1\ge2$, S3382 needs $m=3$, so none does. Also $\mathcal Z=\emptyset$, $\mathcal N=\{0\}$, as the note says.

**S3560 example.** $T=H_{\mathrm{deep}}$ at $e_{\mathrm{sh}}=0$ contains the characters of $|S|=0,n$, of valuation $2(v_2\binom nk-n)<0$, so $m\ge2$. Every deep flat is $\mathbb F_2^n$, $\Omega_{T,0}^\circ=\mathbb F_2^n$, $\dim>T_*=k$.

**S3066.** Statuses: S3060-S3062 deprecated, S3063-S3065 refuted. X1: 20 words of $A_{123}\cap\Lambda_3$, $\frac18+\frac18+\frac34=1$. X3: $\Delta q_{12}=y_1y_2$ on $A_{12}$. Both are padded, so they do not refute the sealed "optimal" text, as the prover says.

## Flags

1. S3066: the plan deprecates it with `superseded_by: S3902`, but Law 2 has no live counterpart, and the question of Laws 1, 2, 4 for optimal decompositions then leaves the frontier. A `stated` question card with the prover's missing lemma would keep it.
2. S4361, S4362 are cited as new cards by S4362, S4363; both were checked in this batch.
3. S3066's `uses` lists S3901, which only records that $\Delta_e$ is absent; no card in `uses` defines it.
