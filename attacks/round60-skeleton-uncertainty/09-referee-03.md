# Round 60, referee 09: line 03 (structured elimination)

Status: DONE (2026-11-23). All PROVED claims of line 03 hold: S39482, S39483, S39484 Correct; S39480, S39481, S39485, S39487 Correct with fixes (scope wording, quantifiers, indexing); no Gap, no Wrong. The step-cost barrier is narrower than claimed (scope in §2). The open card RC$_a$ restates the absolute uncertainty form in the part that S39487 uses (S39691). Three new PROVED cards S39690-S39692 in `cards-09/`.

## 1 Verdicts per card

Inputs read: `00-brief.md`, `03-structured-elimination.md` (all), `cards-03/S39480`-`S39487`, ledger S2300-S2303 with `attacks/round31-argon/01-sinha-lovitz-mod3-lit.md` §1-§4, S4270, S4394, S4451, S4452, S4455, S4465, S38609, `ledger/TEMPLATE.md`. Every PROVED claim below was re-derived from its statement; constants recomputed.

### S39480 (elimination calculus): Correct with fixes (cosmetic)

- Lemma A: induction $b_t\le MS_{\lfloor t/r\rfloor}$, $S_j=\sum_{i\le j}\rho^i$. The step uses $q\ge r\Rightarrow\lfloor(t-q)/r\rfloor\le\lfloor t/r\rfloor-1$, $b_0=0$, $D\le M$ and monotonicity of $S_j$ ($\rho\ge1$). Second inequality: $\rho\ge1$. PROVED.
- (i) $\log_2b_k\le\log_2M+\log_2(\lfloor k/r\rfloor+1)+\frac kr\log_2\rho$ and $\log_2(1+x)\le x/\ln2\le1.45x$. With the stated $r$ both main terms are $\kappa^{1/(2+\beta)}(AL)^{(1+\beta)/(2+\beta)}k^{1/(2+\beta)}$ up to constants; the ceiling adds $AL=O(L)$. Needs $r\le k$, i.e. $k\ge k_0(A,\kappa,\beta)$. PROVED.
- (ii) $k\ge L$ gives $r\le2(k/L)^{1/(1+a)}$, so $Cr^aL\le C2^ak^{a/(1+a)}L^{1/(1+a)}$ and $2\lfloor k/r\rfloor\le2k^{a/(1+a)}L^{1/(1+a)}$. PROVED.
- (iii) If $c(r-1)<\sqrt{ck}-c$ then $cr<\sqrt{ck}$, so $\lfloor k/r\rfloor\ge\sqrt{ck}-1$. PROVED. It bounds the DP's output from below, not any certificate; the reading "end of the method" is about this bookkeeping only.
- Fix: the Description says S39481 and S39483 "close the $\rho$ lever"; replace by the scope of §2 here.

### S39481 (fixed identities cost $\ge2$): Correct with fixes

- (a) re-derived. $\Pi_\alpha P=0$ gives $P\Pi_\alpha=0$, so $\mathrm{range}\,\Pi_\alpha\subseteq Y$. Trace: $d=\sum\lambda_\alpha\mathrm{Tr}(W_\alpha\Pi_\alpha)$, and $W_\alpha\Pi_\alpha$ is a partial isometry of rank $R_\alpha$, so $|\mathrm{Tr}|\le R_\alpha$. For Haar $u$ on the sphere of $Y$, $\|\Pi_\alpha u\|^2\sim\mathrm{Beta}(R_\alpha,d-R_\alpha)$ (complex), moments $R/d$ and $R(R+1)/(d(d+1))$. Hölder in the form $(\mathbb EX^2)^3\le(\mathbb EX)^2\mathbb EX^4$ gives $\mathbb EX\ge R\sqrt{d+1}/(d\sqrt{R+1})\ge R/\sqrt{d(R+1)}$. With $R\le2^{N-1}$: $d/(R+1)\ge2(1-2^{-h})/(1+2^{1-N})$. PROVED.
- (b) re-derived: $\|\Pi_\chi s\|^2=2^{-h}$ for all $\chi$, flat syndromes, $X_g=2^{h-1}/(2^h-1)$ for $g\ne I$, $\rho=2(1-2^{-h})$. PROVED.
- **Model check (priority).** The model is an *operator* identity $I-P=\sum\lambda_\alpha W_\alpha\Pi_\alpha$ that depends on $H$ only. It contains every identity S-L could write from stabilizer-preserving maps: $Q_g$, syndrome projectors $\Pi_\chi$, telescoping chains $Q_{g_j}P_{<j}$, the pieces $\tau_aQ_w$ of S4465, subsystem bras with re-preparation, Clifford corrections. (A stabilizer-preserving map has flat nonzero singular values: for stabilizer code projectors $P_1P_2P_1$ is $2^{-j}$ times a code projector, so compositions stay of the form $\lambda W\Pi$.) $W_\alpha$ is unrestricted, more than needed.
- It does **not** contain: (i) identities valid only on the span of the current list, chosen after the survivors are seen; the trace step needs the operator identity. (ii) Splits $v=Av+\sum\lambda_\alpha M_\alpha v$ with $A$ not the orthogonal projector $P$ (SKETCH: same bound, since $A$ has small rank). (iii) Pieces that are sums of postselections (joint accounting); their ranges are not codes and their singular values are not flat.
- The Scope sentence ("for other identities restricted to stabilizer residuals: SKETCH") is upgraded to PROVED with the **same** constant $d/(R+1)$: stabilizer states form a 2-design, which is all the fourth moment of $\|\Pi_\alpha s\|$ needs (card S39690, §3 F1).
- Note, not a flaw: the barrier is $2(1-2^{-h})$, so small cluster groups are cheap ($h=1$ gives $\rho=1$, S39482(d)), paid for by $D=2^{N-h}$. The card's constant shows this; the title's "at least 2" should read "at least $2(1-2^{-h})/(1+2^{1-N})$".
- Fixes: name the class as "operator identities determined by $H$"; add "adapted to the list" to the listed escape routes; Scope sentence → S39690.

### S39482 (adaptive cost of one step): Correct

- $X_g=\sum_{\chi(g)=-1}p_\chi$; over uniform $g$ a nontrivial $\chi$ is $-1$ with probability $\frac12$, and two distinct nontrivial characters give independent signs ($\chi\chi'\ne1$), so $\mathbb EX=\frac12$, $\mathbb EX^2=\frac14+\frac14\mathrm{coll}$, $\rho=4(\mathbb E\sqrt X)^2$.
- (a) Jensen; $\sqrt X\ge X$ on $[0,1]$ with equality iff $X_g\in\{0,1\}$ for all $g$, i.e. a joint eigenvector. (b) the polynomial identity: at $y=s^2$ the difference is $\frac12(s-1)^2s(s+2)\ge0$, checked by expansion; $\mathbb E(2X-1)^2=4\mathrm{Var}X=\mathrm{coll}$. (c) $(\sqrt{1-q}+\sqrt{2q})^2=1+q+2\sqrt{2q(1-q)}\le1+(1+2\sqrt2)\sqrt q$. (d) coset reduction and Cauchy-Schwarz give $4\cdot2^{-2h_1}(2^{h_1}-1)2^{h_1-1}=2(1-2^{-h_1})$. (e) abelian. All PROVED.

### S39483 (sparse targets pay 2): Statement Correct; Description Correct with fixes (scope)

Re-derivation.
- (a) Each $g$ moves supports by $u_g\in U$, so $\Pi_\chi$ splits over cosets $c=x+U$. For $g'\in H_Z$ commutation with all of $H$ gives $w_{g'}\perp U$, so $H_Z$ is scalar on $c$. A joint eigenvector on $c$ has $|\varphi(y+u)|=|\varphi(y)|$ for all $u\in U$, so $|\varphi|$ is constant; two such are proportional (a combination vanishing at one point vanishes on $c$), so the eigenspace on $c$ has dimension $\le1$, spanned by a unimodular $e$; then Cauchy-Schwarz on $\mathrm{supp}f\cap c$. PROVED.
- (b) $\|u\|^2\ge(1-\varepsilon)\|f\|^2$, $p_\chi\le\varepsilon/(1-\varepsilon)\le\frac43\varepsilon$ for $\varepsilon\le\frac14$, then S39482(b). PROVED.
- (c) $(Q_gf)(y)=\frac12(f(y)-\theta(y)f(y+u_g))$; iterating, $\mathrm{supp}f_\nu\subseteq\mathrm{supp}f_0+\mathrm{span}(u_{g_1},\dots,u_{g_\ell})$, a union of $\le2^\ell$ translates. PROVED.
- (d) Induction $c_\nu\ge\beta_\ell\|f_\nu\|$ from depth $L$: internal nodes use $c_\nu\ge2\beta_{\ell+1}\mathbb E_g\|Q_gf_\nu\|=\beta_{\ell+1}\sqrt{\rho(u_\nu)}\|u_\nu\|$ (as $Q_gP=0$); leaves above depth $L$ carry $f_\nu=0$. With $\varepsilon\le2^{\ell-L-2}$ the product is $2^L\prod_{j=3}^{L+2}(1-\frac43 2^{-j})(1-2^{-j})$; $-\ln$ of the infinite product is $\frac73\cdot\frac14+O(4^{-3})\approx0.61$, product $\approx0.54>\frac12$. PROVED.
- Choi picture (S2303(2), S2302), checked here: every diagonal vector is fixed by $K=\{Z^w\otimes Z^w\}$, so every hull of diagonal states has $K\le H$; elements commuting with $K$ have equal $X$-parts on both halves; $H/K$ acts faithfully on diagonals as a Weyl group without $-I$; and $\mathbb E_{g\in H}Q_g=\mathbb E_{\bar g\in H/K}Q_{\bar g}$ on diagonals. So (d) applies to the Clifford certificates of S2303(2) with $H_\nu$ replaced by $H_\nu/K$. PROVED. For S4394 (n-qubit states) it applies directly.

The regime condition. The hypothesis is $2^{L+2}\sigma_{U_\nu}(f_0)\le|U_\nu|=2^n/(D_\nu|H_{Z,\nu}|)$ at every node above depth $L$, a correct sufficient form of the title's $2^{L+2}\sigma D|H_Z|\le2^n$. The reading "exactly the regime where a depth-$L$ certificate could still give a contradiction" holds, up to $O(1)$ in $L$, for certificates that charge code terms uniformly as the DP does ($c_\nu^2\ge D_\nu\|f_\nu\|^2$ via $\sqrt{D+\rho b}$; with the deficit, $|H_{Z,\nu}|\le2^{\ell}$ is paid by the factor 4). For certificates that charge $\sqrt{D_\nu}\|P_\nu f_\nu\|$ adaptively it rests on §1.9 of the report, which is SKETCH. So: regime reading SKETCH, theorem PROVED.

The class (answer to the brief's question). (d) closes "cost $1+O(1/r)$" exactly for certificate trees in which
1. every internal node applies the **S-L identity** $f=Pf+2\,\mathbb E_{g\in H_\nu}Q_gf$ for some abelian signed Pauli group $H_\nu$ (any group, chosen adaptively per node; no hull or merging assumption is used);
2. node values are combined by the triangle inequality, $c_\nu\ge2\,\mathbb E_gc_{\nu g}$ (any per-child bound, adaptive or not, deficit factors allowed);
3. the target is sparse in the regime above at every node above the shallowest nonzero leaf, with $L$ = that depth.

It does not cover: other identities (pieces not of the form $Q_g$ for one group per node: syndrome projectors, telescoping, S4465, bras), list-adapted identities, joint accounting, nodes with huge codes or large $H_Z$ near the root (adaptive code part, SKETCH), and non-extent arguments (orthogonality and leverage, S4451, S4452, S4450), which bound the peak without $\Lambda$. Node-level extension, added here: for every identity valid at the target (list-adapted allowed) whose pieces land in stabilizer codes with $\ge2$ translations, at a target whose support meets each coset of those translations at most once (e.g. $\delta_0$), the factor 2 is forced as well (new card S39692, §3 F3).

Fixes to the Description: (i) "Every certificate built from the S-L identity ... satisfies the hypotheses of (d)" → "satisfies the structural hypotheses $c_\nu\ge2\mathbb E_gc_{\nu g}$ and $c_\nu\ge\|f_\nu\|$; the depth and regime hypotheses are extra"; (ii) mark the regime reading SKETCH as above; (iii) replace "'eliminate $r$ terms at cost $1+O(1/r)$' is impossible for these steps" by the class 1-3.

### S39484 (free symmetric elimination): Correct

- (a) For a code projector, $\|\Pi_Gt\|^2=\mathbb E_g\langle t|g|t\rangle$ is $0$ (some $-g\in G_t$) or $|G\cap G_t|/|G|=2^{-a}$, and $\Pi_Gt/\|\Pi_Gt\|$ is a stabilizer state; with $\Pi_G\Phi=\Phi$ the expansion follows. PROVED.
- (b) $\Pi_G$ maps stabilizer states to scaled stabilizer states or 0, and $\chi(\Pi_G\Phi)=\chi(\Phi)\ge\chi(\Psi)$ ($\langle e_1|_C$ maps $\Phi$ to $\Psi/\sqrt m$), so S38609(a) applies to $V=\mathrm{span}\,T$; killed terms are independent vectors of $V\cap\ker\Pi_G$. PROVED.
- (c) $E+u_b=E$ with $u_b\ne0$ forces $u_b=e_i+e_j$, then $e_k+u_b$ has weight 3 ($m\ge3$); with $u=0$, $\sum_bw_b(i_b)$ is constant on $E^J$ iff each $w_b$ is constant on units. The report's Choi remark also checks: $(x+u,x+u')$ is diagonal iff $u=u'$, then $u=0$ and $w+w'\in\mathrm{span}\{1_{B_b}\}$. PROVED.
- The reading is right: $\Delta$-injectivity bounds free elimination; it says nothing about $Q_g$, which do not fix $\Phi$.

### S39485 (calibration: rich clusters, paths): Correct with fixes (cosmetic)

- (a) Stabilizers of $t_\pi$: $X^x\otimes X^{\pi x}$ and $Z^{\pi^{\mathsf T}z}\otimes Z^z$, all $+1$ in the X-after-Z ordering. Common to the family iff $u(v-v')^{\mathsf T}x=0$ and $(v-v')u^{\mathsf T}z=0$ for all $v,v'\in V$, i.e. $x\in V^\perp$, $u\cdot z=0$; hull $2^{2m-(2m-1-\dim V)}=2^{1+\dim V}$. Overlap $2^{-m}|\ker u(v-v')^{\mathsf T}|=\frac12$. Example exists: $\pi_0=I$, $V\le u^\perp$ ($\det(I+uv^{\mathsf T})=1+v\cdot u$). PROVED. Fix: the statement needs $\dim V\ge1$ (for $V=0$ the hull is 1, not 2).
- (b) The twist of $(-1)^{xy}$ along $(a,b)$ is the nonconstant form $xb+ay$ unless $(a,b)=0$, so the common translations avoid the $q-1$ blocks of the relative phases; $D=4^{q-1}$; peak $1+(s-1)(\frac2{1-1/2}-1)=3s-2$ by S4451(3). PROVED. Fix (cosmetic): with $\phi_{v_i}=\prod_{j\le i}\pi_{f_j}$ the vertices are $v_0,\dots,v_{s-1}$; the card mixes $\prod_{j\le i}$ with $v_1,\dots,v_s$.

### S39487 (RC$_a\Rightarrow$ peak bound): Correct with fixes; as a reduction it is a restatement

- Re-derived along the run tree (not over all lists, which is what makes a hypothesis on one tree enough): terminal nodes give $2^{t_0}\cdot2\sum_jd_j\le2^{t_0}2s(2s)^{Cr^a}$ (near-orthogonality at threshold $(2s)^{-1}$ needs $h\le s$, true); stop clusters have $r\le q\le2r-2$, code $\le(2s)^{C(2r)^a}$; deficit step $D+4b$ as in S4394(A); Lemma A on $b_t:=\max$ over tree nodes with $\le t$ terms; S39480(ii) with $\rho=4$, $\log_2M\le(1+C2^a)r^aL$. Constant $((1+C2^a)2^a+2)$ checks. For $1_{E^J}$ the left side is $n-J\log_2m$. PROVED.
- Fixes: (i) the run tree is not unique (merge order); the hypothesis should read "some $a$-run tree of $\mathcal L_0$". (ii) "$J\le m^{o(1)}$" is not needed: $J(m-\log_2m)\ge n/3$ for all $m\ge3$, so the bound is $n^{(1+a)/a-o(1)}$ for all $J$. (iii) The proof uses the hull bound only for stop and terminal clusters, at the scale $(2s)^{O(r^a)}$.
- **Restatement.** Every hull is a code on $n$ qubits, so its dimension is at most $2^n$. Hence the hypothesis actually used (stop and terminal clusters $\le(2s)^{Cr^a}$) holds for every list as soon as $n\le C\,s^{a/(1+a)}L^{1/(1+a)}$, which is the conclusion up to constants. So the used hypothesis is equivalent to the conclusion (card S39691, §3 F2). The reduction does not move the exponent.

### S39486 (Conj RC$_a$, open): restatement check fails in its operative part; plausibility doubtful

- $a=1$: yes. S2300(2) gives hull $\le(2s)^{2(|I|-1)}$ for every merged cluster at threshold $(2s)^{-1}$, so RC$_1$ holds with $C=2$, and $r=\lceil(s/L)^{1/2}\rceil$ is S-L's choice up to the constant; S39487 then gives $\gamma=\frac12$. Correct.
- Restatement check (2) of the card ("not its conclusion in disguise ... the converse fails on general families") is wrong for the card's own target. By S39691: the part of RC$_a$ that S39487 uses is equivalent to $\mathrm{fs}(W_m^{\otimes J})^{a/(1+a)}\log_2(2\,\mathrm{fs})^{1/(1+a)}\ge cn$, i.e. the absolute uncertainty form at $\gamma=\frac a{1+a}$ with its log factor. Paths (S39485(b)) are not a counterexample to this: they span no sparse target.
- What RC$_a$ adds beyond that: the growth law $\le(2s)^{C|I|^a}$ for clusters of size $|I|<(n/(CL))^{1/a}$. S39487 never uses it. So RC$_a$ is the absolute form plus an unused strengthening; it is not a weaker target, and proving it means proving the absolute form.
- Plausibility of the strengthening: unsupported. Any run that forms a sunflower or chain of $q$ phases with pairwise twists on disjoint blocks has hull $4^{q-1}$ (S39485(b), S4465), which violates RC$_a$ once $q^{1-a}>CL/2$. Whether minimal W-tower lists contain such clusters is unknown ($J=1$ untested, as the card says). The $t_\pi$ calibration (S39485(a)) is about states on $2m$ qubits, not phases spanning $1_{E^J}$; it is evidence only that stall properties do not force large hulls.
- Verdict: keep as stated (open) but annotate with S39691; its "restatement-checked" claim should be withdrawn. The precise open statement for this route is line 01's absolute form itself.

## 2 Strategic verdict and barrier scope

**Short answer.** Line 03 does not close the step-cost lever for every elimination scheme. It closes it (PROVED) in three precise classes, two of them from line 03 and one added here; the rest is open or SKETCH. Its code lever (RC$_a$) is, in the part that is used, a restatement of the absolute uncertainty form. Line 03 therefore moves no exponent; its lasting output is the barrier package below and the calculus S39480.

**Closed (PROVED), all NORM-BASED (extent certificates).**
1. *Identities fixed by the cluster group, adversarial residual.* Any operator identity $I-P=\sum\lambda_\alpha W_\alpha\Pi_\alpha$ with $\Pi_\alpha$ code projectors killing the cluster code and $W_\alpha$ isometries has cost $\ge d/(R+1)\ge2(1-2^{-h})/(1+2^{1-N})$ on some residual $(I-P)s$ of a *single stabilizer state* $s$ (S39481(a) for Haar residuals; S39690 for stabilizer residuals). S-L's identity meets this value (S39481(b)).
2. *S-L Pauli-average trees on sparse targets.* Class 1-3 of §1 under S39483: one abelian Pauli group per node, any adaptive choice, triangle-inequality combination, in the regime $2^{L+2}\sigma_0D_\nu|H_{Z,\nu}|\le2^n$ above the shallowest nonzero leaf $L$. Total cost $\ge2^{L-1}$, so cost per level $2(1-O(2^{\ell-L}))$.
3. *Any identity, one node, separated target* (S39692, new). If $(I-P)f=\sum\lambda_\alpha M_\alpha f$ holds at $f$ (list-adapted allowed, any linear $M_\alpha$) and each $M_\alpha$ lands in a stabilizer code with translation group $U'_\alpha$, the cost at $f$ is $\ge(1-\|Pf\|^2/\|f\|^2)\min_\alpha|U'_\alpha|/\sigma_{U'_\alpha}(f)$. For $\delta_0$ and pieces landing in proper graph-type codes (which is where full-support phases go), this is $\ge2(1-\|P\delta_0\|^2)$: the factor 2 at the root of the AND problem is forced for every identity, not only S-L's.

**Not closed.**
- (a) Multi-level trees whose nodes use identities other than the S-L identity, on sparse targets. Class 3 is one node: for general pieces the support of the children is not controlled (a code projector with translation group $U'$ spreads supports by $U'$, not by a factor 2), so the separation hypothesis need not persist. OPEN.
- (b) Pieces landing in codes with $Z$-type stabilizers ($|U'_\alpha|<|G'_\alpha|$, outputs on proper flats): class 3 loses $|G'_{\alpha,Z}|$. In the full-support or Clifford accounting (S4394(A), S2302) such outputs pay $2^{\rm codim}$ in the deficit, which plausibly restores the factor (SKETCH, not proved here).
- (c) Nodes with huge codes or large $H_Z$ near the root charged adaptively (report §1.9): SKETCH.
- (d) Joint accounting: pieces that are sums of postselections, bounded as a whole. Not of class 1 or 3 (ranges are not codes). OPEN, no candidate.
- (e) Non-extent arguments. The uncertainty bound is a peak bound; orthogonality and leverage (S4451 glue, S4452 separators, S4450 coset Gram) bound it without $\Lambda$, and none of 1-3 applies to them. These are the known cheap mechanisms on chains; they do not iterate (S4452, S4465 descriptions). OPEN.
- (f) The code lever: shallow trees (few levels, large clusters with small hulls). Its card RC$_a$ is equivalent in operative content to the target (S39691).

**What remains for the route.** After 1-3, an extent proof of $\gamma<\frac12$ for $1_{E^J}$ or $\delta_0$ by Pauli-average elimination must have depth $O(s^\gamma)$, i.e. remove $s^{1-\gamma}$ terms per level at code cost $2^{O(s^\gamma)}$. The report says the same. The precise open statement is not RC$_a$ but line 01's absolute uncertainty form; RC$_a$ is one proof strategy for it (prove a sublinear hull-growth law for all clusters of a run), and S39485(b) shows the strategy fails on families with chains. A different lever has to come from (a), (d) or (e).

**Scope card.** No separate scope card is needed: S39483's Statement is precise as written (its hypotheses are the class), and the overreach is in Descriptions and the report's §2. The two new theorems S39690 and S39692 fix the scope of the "fixed identity" claim. The coordinator should replace the phrase "the step-cost lever is closed" (report Status and §2, S39480/S39483 Descriptions) by "closed for H-determined identities against adversarial lists (S39481, S39690), for S-L Pauli-average trees on sparse targets in the DP regime (S39483), and at single nodes for all code-valued identities at separated targets (S39692)".

## 3 Fixes

Text fixes to line 03's cards are listed in §1 (Descriptions of S39480, S39481, S39483; statements of S39485(a), S39487 quantifier). They are for the coordinator; line 03's files are not edited. Three new cards, all PROVED here, in `cards-09/`.

### F1. Stabilizer residuals suffice for S39481 (card S39690, PROVED, NORM-BASED)

Claim: in the setting of S39481(a), some normalized stabilizer state $s$ with $(I-P)s\ne0$ has $\rho_s:=\big(\sum_\alpha|\lambda_\alpha|\|W_\alpha\Pi_\alpha(I-P)s\|\big)^2/\|(I-P)s\|^2\ge d/(R+1)$.

*Proof.* $M=2^N$. Stabilizer states form a 2-design: $\mathbb E_s|s\rangle\langle s|^{\otimes2}=(I+\mathrm{SWAP})/(M(M+1))$. Since $\Pi_\alpha(I-P)=\Pi_\alpha$ and $W_\alpha$ is isometric on $\mathrm{range}\,\Pi_\alpha$, $X_\alpha(s):=\|W_\alpha\Pi_\alpha(I-P)s\|=\|\Pi_\alpha s\|$, with $\mathbb EX_\alpha^2=R_\alpha/M$ and $\mathbb EX_\alpha^4=\mathbb E\langle s|\Pi_\alpha|s\rangle^2=R_\alpha(R_\alpha+1)/(M(M+1))$. Hölder as in S39481: $\mathbb EX_\alpha\ge R_\alpha/\sqrt{M(R+1)}$. With $S=\sum|\lambda_\alpha|X_\alpha$ and the trace inequality $\sum|\lambda_\alpha|R_\alpha\ge d$: $\mathbb ES\ge d/\sqrt{M(R+1)}$. Put $Y=\|(I-P)s\|^2$, $\mathbb EY=d/M$; $S=0$ where $Y=0$. Cauchy-Schwarz: $(\mathbb ES)^2\le\mathbb E[\rho_s1_{Y>0}]\,\mathbb EY$, so $\mathbb E[\rho_s1_{Y>0}]\ge d/(R+1)$, and the maximum is at least the mean. $\square$

Effect: the barrier of S39481 holds against single stabilizer residuals, with the same constant. It does not cover identities chosen after the list is seen (the bad $s$ depends on the identity).

### F2. RC$_a$ at the scale used is the absolute uncertainty form (card S39691, PROVED)

Setting: $m\ge3$, $J\ge1$, $n=mJ$, $f_*=1_{E^J}$, $s=\mathrm{fs}(f_*)$, $L=\log_2(2s)$, $0<a\le1$, $r=\lceil(s/L)^{1/(1+a)}\rceil$, $a$-run trees as in S39486 (any merge order). RC$'_a(C)$: some list $\mathcal L_0$ of $s$ full-support phases spanning $f_*$ has an $a$-run tree whose stop and terminal clusters all have hull dimension $\le(2s)^{Cr^a}$.
- (i) RC$_a(C)$ (S39486) implies RC$'_a(2^aC)$: stop clusters have $|I|\le2r-2<2r$, terminal ones $|I|<r$.
- (ii) RC$'_a(C)$ implies $J(m-\log_2m)\le((1+C)2^a+2)\,s^{a/(1+a)}L^{1/(1+a)}+\log_2(s+1)$: the proof of S39487 with stop codes $\le(2s)^{Cr^a}$, so $\log_2M\le(1+C)r^aL$, then S39480(ii) with $\rho=4$.
- (iii) If $n\le C\,s^{a/(1+a)}L^{1/(1+a)}$ then RC$'_a(C)$ holds for every list and every run tree: a hull is a code on $n$ qubits, dimension $\le2^n$, and $(2s)^{Cr^a}=2^{CLr^a}\ge2^{Cs^{a/(1+a)}L^{1/(1+a)}}\ge2^n$ since $r\ge(s/L)^{1/(1+a)}$.
- Hence, for fixed $a$: [$\exists C$: RC$'_a(C)$ for all $m\ge3$, $J$] $\iff$ [$\exists c>0$: $s^{a/(1+a)}L^{1/(1+a)}\ge cn$ for all $m\ge3$, $J$]. ($\Leftarrow$: (iii) with $C=1/c$. $\Rightarrow$: (ii), $n\le3J(m-\log_2m)$ for $m\ge3$, and $\log_2(s+1)\le L\le s^{a/(1+a)}L^{1/(1+a)}$ as $s\ge L$; take $c=1/(3((1+C)2^a+3))$.) $\square$

Effect: S39486's only content beyond the W-tower absolute uncertainty bound at $\gamma=\frac a{1+a}$ (with a $\log^{1-\gamma}$ factor) is the growth law for clusters smaller than $(n/(CL))^{1/a}$, which S39487 does not use. The reduction S39487 is therefore a restatement.

### F3. One step of any code-valued identity at a separated target costs 2 (card S39692, PROVED, NORM-BASED)

Claim: let $P$ be an orthogonal projector on $\mathbb C^{\mathbb F_2^n}$, $f\ne0$, $u=(I-P)f\ne0$, and $u=\sum_\alpha\lambda_\alpha M_\alpha f$ with $M_\alpha$ linear and $\mathrm{range}\,M_\alpha\subseteq\mathcal C'_\alpha$, a stabilizer code with group $G'_\alpha$ and translation group $U'_\alpha$ (as in S39483). Then
$$\Big(\sum_\alpha|\lambda_\alpha|\|M_\alpha f\|\Big)^2\Big/\|u\|^2\ \ge\ \Big(1-\frac{\|Pf\|^2}{\|f\|^2}\Big)\min_\alpha\frac{|U'_\alpha|}{\sigma_{U'_\alpha}(f)}.$$

*Proof.* $\|u\|^2=\langle f,(I-P)f\rangle=\sum\lambda_\alpha\langle\Pi'_\alpha f,M_\alpha f\rangle$, $\Pi'_\alpha$ the projector of $\mathcal C'_\alpha$; $|\langle\Pi'_\alpha f,M_\alpha f\rangle|\le\|\Pi'_\alpha f\|\|M_\alpha f\|$ and $\|\Pi'_\alpha f\|^2\le(\sigma_{U'_\alpha}(f)/|U'_\alpha|)\|f\|^2$ by S39483(a) (trivial character of $G'_\alpha$). Divide. $\square$

Corollaries. (1) If $\mathcal C'_\alpha$ contains a full-support phase then $G'_{\alpha,Z}=\{I\}$ and $|U'_\alpha|=2^n/\dim\mathcal C'_\alpha$. (2) $\sigma_U(\delta_x)=1$ for all $U$; so for $\delta_0$ and pieces in proper graph-type codes the cost is $\ge2(1-\|P\delta_0\|^2)$. (3) Tight: S-L's identity with graph-type $H$ at $\delta_0$ has $\|P\delta_0\|^2=2^{-h}$ and cost exactly $2(1-2^{-h})$ (S39481(b) computation). (4) The identity need only hold at $f$, so list-adapted identities, telescoping (S4465: ranges $Q_w$, $U'=\{0,w\}$) and bras followed by graph-type re-preparation are covered at one node. Not covered: pieces with $Z$-type range stabilizers (bound loses $|G'_{\alpha,Z}|$) and iteration (supports spread by $U'_\alpha$).

## Hand-back

Referee 09 on line 03 (structured elimination). Ids S39690-S39692 used (S39693-S39719 free). Line 03's files not edited.

Verdicts (`cards-03/`):
- S39480 `S39480-elimination-calculus-cost-rho-and-code-dimension-D-give-the-exponent.md`: **Correct with fixes** (Description overstates scope).
- S39481 `S39481-fixed-elimination-identities-cost-at-least-two-the-Sinha-Lovitz-factor-is-optimal.md`: **Correct with fixes.** Model = operator identity fixed by $H$; list-adapted identities, $A\ne P$ splits, joint pieces not covered; Scope SKETCH now PROVED (S39690).
- S39482 `S39482-adaptive-cost-of-a-Pauli-average-step-syndrome-collision-and-symmetry.md`: **Correct.**
- S39483 `S39483-sparse-targets-pay-the-full-factor-two-in-every-Pauli-average-step.md`: **Correct** (statement, (a)-(d), Choi reduction checked); Description fixes: barrier holds for S-L-identity trees (one Pauli group per node, adaptive, triangle inequality) in the stated regime; regime reading SKETCH for adaptive code charging.
- S39484 `S39484-free-symmetric-elimination-is-stall-capped-and-the-W-tower-has-only-block-parities.md`: **Correct.**
- S39485 `S39485-hull-growth-rich-clusters-in-the-t-pi-family-exponential-hulls-on-paths.md`: **Correct with fixes** (needs $\dim V\ge1$; path indexing).
- S39486 `S39486-Conj-RC-a-rich-clusters-in-run-trees-of-minimal-W-tower-phase-lists.md` (open): $a=1$ is S2300(2), yes. **Restatement check fails** in the part S39487 uses (hulls $\le2^n$; S39691). Extra small-cluster law unused, plausibility doubtful.
- S39487 `S39487-RC-a-implies-peak-bound-and-full-support-rank-of-W-tower-n-to-the-1-plus-a-over-a.md`: **Correct with fixes** ("some run tree"; $J\le m^{o(1)}$ unnecessary); as a reduction it is a **restatement** (S39691).

New cards (`cards-09/`, all PROVED):
- `S39690-fixed-elimination-identities-cost-at-least-two-already-on-single-stabilizer-residuals.md`: S39481's bound $d/(R+1)$ on one stabilizer residual (2-design). NORM-BASED.
- `S39691-RC-a-at-the-stop-scale-is-equivalent-to-the-absolute-uncertainty-bound-for-the-W-tower.md`: the hull bound used by S39487 is equivalent to $\mathrm{fs}^{a/(1+a)}L^{1/(1+a)}\ge cn$.
- `S39692-one-step-of-any-code-valued-elimination-identity-at-a-separated-sparse-target-costs-two.md`: any identity (list-adapted too) with code-valued pieces costs $\ge(1-\|Pf\|^2/\|f\|^2)\min|U'|/\sigma_{U'}(f)$; $2(1-\|P\delta_0\|^2)$ at $\delta_0$, tight. NORM-BASED.

Strategic: the step-cost lever is closed for $H$-fixed identities against stabilizer residuals, for S-L Pauli-average trees on sparse targets, and at one node for all code-valued identities. It stays open for multi-level non-S-L trees, $Z$-type pieces (SKETCH), adaptive code charging (SKETCH), joint pieces, and non-extent (leverage, orthogonality) arguments. Line 03 moves no exponent. Its open target RC$_a$ restates the absolute form, so line 01's absolute form is the real open statement.
