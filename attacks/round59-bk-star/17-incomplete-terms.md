# Round 59, line 17: incomplete terms

Status: DONE. No gain law counting incomplete terms beyond the unit rate and the $2^{-r}$ scale; no stall structure contradicting the stall; TG$'$, PBIL$_\eta$, CG$_\theta$ not proved, window unchanged. PROVED:
- (i) the $C$-support of a term is $P_t=(\mathbb F_2^{S_t}\oplus B_t)\cap O$ with $B_t$ a code on the missing units without weight-1 words; missing $\ge3$ units forces nothing else on $P_t$; hull-type incomplete terms are complete terms on $S_t$ tensored with $|0\rangle$, and their kills are those of their cores (S39220);
- (ii) pointwise determinacy: a slice at $x$ is fixed by the weight-$\le3$ slices whenever $x$ meets at most 2 missing units of the term, and on each component of the weight-2-codeword graph; sharp at 3 and 4 missing units (CZ, controlled-$X$, and a new cross-component CZ example) (S39221);
- (iii) the incomplete-term budget: at a uniform weight-$w$ point at most $\binom w3(K-g)$ terms on average carry free data, so at a stall the free data absorb a determined weight-5 residual of mean stabilizer rank $<10\delta g$; the shadow separates $W$-stalls from $f_4$-stalls; on bounded blocks "mostly complete" is automatic (S39222).
- OPEN: SG$_5$, shadow growth at weight 5 (S39223), with CG$_4\Rightarrow$SG$_5\Rightarrow$CG$_5\Rightarrow$TG$'$ (S39224). Nothing 2-adic, nothing NORM-BASED.

## 0 Inputs read

- Round 59: `00-brief-wave3.md` (line 17), `00-brief.md`, `README.md`; `11-weight-five.md` and `14-referee-11.md` in full; `02-entangled-regime.md` and `08-referee-02.md` in full (S38642, S38850, R1, R2, R4); `09-imitation-rank.md` lines 1-70 (S38940-S38943); `cards-10/S38980` (PBIL$_\eta$).
- Round 58: `01-near-full-rigidity.md` in full (S38250-S38257); `08-referee-03.md` lines 1-80 (S38330 normal form, RB).
- `ledger/TEMPLATE.md`. The card files of `cards-11/` and `cards-08/` were not opened; S39020, S39021, S38850 are used as stated in lines 11, 14, 08.
- No Bash, no code, no numerics beyond hand arithmetic, nothing 2-adic, nothing NORM-BASED. Private folders untouched.

## 1 Claims

### 1.0 Setting and notation

Notation of line 01 (round 58) and line 11: $C$ a block of $m$ qubits, $R$ the rest, $W=W_m=\sum_i|e_i\rangle$, $O\subseteq\mathbb F_2^C$ the odd coset, $E_A$ (resp. $O_A$) the even (resp. odd) strings supported in $A\subseteq C$, $1_A=\sum_{a\in A}e_a$. $\Psi\ne0$ on $R$, $g=\chi(\Psi)$. $T$ a finite set of stabilizer states on $C\cup R$ with coefficients $c$, $\Theta=\sum_tc_tt$, $K=|T|$, $\Delta=K-g$. Per term: $P_t$ ($C$-support), $S_t=\{i:e_i\in P_t\}$, **missing set** $M_t=C\setminus S_t$, $\mu_t=|M_t|$, slices $t_x=\langle x|_Ct$, normal form (S38330) $t_x=\kappa_ti^{a_t(x)}U_t|\tau_t(x)\rangle$ with $\tau_t$ affine, $a_t$ a $\mathbb Z_4$-quadratic, $r_t=\mathrm{rank}\,\tau_t$.

- A **stall** is $K<(1+\delta)g$ for a decomposition of $W_m\otimes\Psi$; a **partial-block stall** (PBIL$_\eta$, S38980) is the same with $m$ replaced by $c\le m$ and $\delta$ by $\eta$. Everything below is stated for a block of size $m$ and applies verbatim to $c$.
- Parity: for a decomposition of $W_m\otimes\Psi$ we may take $P_t\subseteq O$ (S38850(a)). Lemmas stated "with $P_t\subseteq O$" assume this.
- Near-fullness (S38251(a), valid for every set whose span contains a vector with the unit identities $\langle e_i|_C\Theta=\Psi$): $\sigma_1:=\sum_t\mu_t/m\le\Delta$. Higher moments: $\sigma_k:=\sum_t(\mu_t)_k/(m)_k$, with $(n)_k$ the falling factorial; $\sigma_k\le\sigma_1$.
- A $w$-set is a $w$-subset $J\subseteq C$; "uniform $J$" is uniform among $w$-sets.
- $\rho_r(m;\Psi)$, CG$_{r_0}$ (S38646), $\iota_r$, $f_4$ as in lines 02, 09, 11.

### 1.1 The support code of a term (S39220) — PROVED

**Lemma 1.** Let $t$ be a stabilizer state on $C\cup R$ with $P_t\subseteq O$, $S=S_t$, $M=M_t$, and put $B_t=\pi_M(\mathrm{span}\,P_t)\subseteq\mathbb F_2^M$ ($\pi_M$ the coordinate projection).
- (a) $B_t$ is a linear code containing no vector of weight 1, and $P_t=(\mathbb F_2^S\oplus B_t)\cap O$. If $S\ne\emptyset$ then $B_t=\pi_M(P_t)$, so $B_t$ is determined by $P_t$; $\mathrm{codim}_O P_t=\mu_t-\dim B_t\ge1$ when $\mu_t\ge1$.
- (b) Conversely, for every $S\subseteq C$ and every linear $B\subseteq\mathbb F_2^{C\setminus S}$ without weight-1 vectors, $(\mathbb F_2^S\oplus B)\cap O$ (if nonempty) is the $C$-support of a stabilizer state, e.g. the uniform product $\sum_{x}|x\rangle|0\rangle_R$.
- (c) Every $x\in P_t$ with $x_M\ne0$ (an **off-hull point**) has $|x_M|\ge2$ and $|x|\ge3$. The off-hull points of weight 3 are $e_a+b$ ($a\in S$, $b\in B_t$, $|b|=2$) and $b$ ($b\in B_t$, $|b|=3$); codewords of weight $\ge4$ give off-hull points of weight $\ge5$ only.
- (d) For $I\subseteq C$, the restriction $R_It=\langle0|_{C\setminus I}t$ has $C$-support $(\mathbb F_2^{S\cap I}\oplus B_t^I)\cap O_I$, with $B_t^I=\{b\in B_t:\mathrm{supp}\,b\subseteq I\}$ (the shortened code).
- (e) (hull factorization) If $B_t=0$ ("hull type"), then $t=t^{(S)}\otimes|0\rangle_M$ with $t^{(S)}$ complete on $S$ ($C$-support $O_S$). So for every linear map $F=\langle\varphi|_C\otimes G$: $Ft=(\langle\varphi_0|_S\otimes G)\,t^{(S)}$ with $\varphi_0=(I_S\otimes\langle0|_M)\varphi$.

*Proof.* (a) $V=\mathrm{span}\,P_t$. Since $P_t$ is an affine flat not containing $0$, $V=P_t\sqcup L$ with $L$ its direction space, $L\subseteq E$; so $V\cap O=P_t$. $V\ni e_i$ for $i\in S$, so $V\supseteq\mathbb F_2^S$, and for $v\in V$, $v-v_S\in V$; hence $V=\mathbb F_2^S\oplus(V\cap\mathbb F_2^M)$ and $V\cap\mathbb F_2^M=\pi_M(V)=B_t$. A weight-1 vector $e_k\in B_t\subseteq V$ is odd, so $e_k\in P_t$ and $k\in S$, a contradiction. If $S\ne\emptyset$, each $b\in B_t$ is $\pi_M(x)$ for $x=(x_S,b)$ with $x_S$ of parity $1+|b|$, and $x\in P_t$. Dimension: $\dim P_t=|S|+\dim B_t-1$, $\dim O=m-1$, and $\dim B_t\le\mu_t-1$ (no weight-1 word in a code of length $\mu_t\ge1$ means $B_t\ne\mathbb F_2^M$). (b) Uniform amplitude on an affine flat is a stabilizer state. (c) $x=(x_S,b)$, $b\ne0$ in $B_t$, so $|b|\ge2$, and $|x_S|\equiv1+|b|$. $|b|=2$: $|x_S|\ge1$; $|b|=3$: $|x_S|\ge0$; $|b|\ge4$: $|x|\ge5$ in both parities. (d) $\{x\in P_t:x_{C\setminus I}=0\}$. (e) Every $x\in P_t$ has $x_M=0$. $\square$

**Reading.** (1) "Missing $\ge3$ units" forces nothing on $P_t$ beyond (a): every distance-$\ge2$ code on $M_t$ occurs, from $B_t=0$ (hull type, codimension $\mu_t$ in $O$) to $B_t=E_{M_t}$ (codimension 1: $P_t=\{x\in O:|x_{M_t}|\ \text{even}\}$). Referee 14's three cases are $\mu_t\le3$ with $B_t\in\{0,\langle11\rangle,\langle111\rangle\}$ and $\mu_t=4$ with $B_t=\langle1111\rangle$. (2) By (e), a hull-type incomplete term is a complete term on a smaller block tensored with $|0\rangle$; every kill or merge it suffers under a bra on $C$ is a kill or merge of its core $t^{(S)}$ under the restricted bra $\varphi_0$. The only kills specific to incompleteness come from $\varphi_0$ being small (for $\varphi=\langle e_i|$, $i\in M_t$: $\varphi_0=0$), which is the unit rate $\mu_t/m$ of S38251(a). (3) Off-hull data live on the cosets $b+\cdot$, $b\in B_t\setminus0$; by (d) a restriction sees them only when $I$ contains a codeword.

### 1.2 Pointwise weight-3 determinacy (S39221) — PROVED

For a term $t$ with $S_t\ne\emptyset$ let $G_t$ be the graph on $M_t$ with an edge $\{k,k'\}$ iff $e_k+e_{k'}\in B_t$, i.e. iff $e_a+e_k+e_{k'}\in P_t$ for some (equivalently every) $a\in S_t$. Its edges span $\bigoplus_KE_K$ over the connected components $K$ of $G_t$ (the cycle-space fact: the edges of a connected graph on $K$ span $E_K$). So every pair inside a component is a weight-2 codeword.

**Proposition 2.** Let $t,t'$ be stabilizer states on $C\cup R$ with $P_t,P_{t'}\subseteq O$ and $t_y=t'_y$ for every $y\in O$ with $|y|\le3$. Then $S_t=S_{t'}=:S$, $G_t=G_{t'}$, and:
- (a) $t_x=t'_x$ for every $x\in O$ with $|\mathrm{supp}\,x\setminus S|\le2$;
- (b) if $S\ne\emptyset$, $t=t'$ on $Q_K=(\mathbb F_2^S\oplus E_K)\cap O$ for every component $K$ of $G_t$ (and on $O_S$).
- (c) (sharpness) For $|S|\ge2$ each of the following pairs agrees at every point of weight $\le4$ and differs at a point of weight 5 meeting 3 or 4 missing units:
  - (E1) $B=\langle1_{\{k_1,k_2,k_3\}}\rangle$, $t=\sum_{x\in P}|x\rangle|0\rangle_R$, $t'=\mathrm{CZ}_{a,k_1}t$ ($a\in S$): they differ at $1_{\{k_1,k_2,k_3\}}+e_a+e_{a'}$;
  - (E2) $B=\langle1_D\rangle$, $D=\{k_1,..,k_4\}$, same $t$, $t'=\Lambda_{k_1}(X_\rho)t$ ($\rho\in R$): $r_t=0$, $r_{t'}=1$, and the weight-5 two-point map $\langle e_a|-\langle1_D+e_a|$ (legal for $W_m$, S38250) kills $t$ and not $t'$ (referee 14's examples);
  - (E3) $B=\langle e_{k_1}+e_{k_2},\,e_{k_3}+e_{k_4}\rangle$ (two components, only weight-2 codewords), same $t$, $t'=\mathrm{CZ}_{k_1,k_3}t$: they differ at $e_a+1_{\{k_1,..,k_4\}}$.

*Proof.* Units are weight-1 points, so $S_t=S_{t'}$; the edges of $G$ are read at weight 3, so $G_t=G_{t'}$. (b) $E_K\subseteq B_t\cap B_{t'}$, so $Q_K\subseteq P_t\cap P_{t'}$ by Lemma 1(a). Fix $a\in S$, $k_0\in K$, base $e_a$ and directions $u_l=e_a+e_l$ ($l\in S\setminus a$), $v_k=e_{k_0}+e_k$ ($k\in K\setminus k_0$), a basis of the direction space $E_S\oplus E_K$ of $Q_K$. The base, single-step and two-step points are $e_a$, $e_l$, $e_a+e_{k_0}+e_k$, $e_a+e_l+e_{l'}$, $e_l+e_{k_0}+e_k$, $e_a+e_k+e_{k'}$: all of weight $\le3$. On $Q_K$ both terms have the representation $t_{\rm base+\sum_{d\in D}d}=(-1)^{B(D)}\prod_{d\in D}O_d\,t_{\rm base}$ with commuting $O_d$ (the proof of S38642 Lemma 3 uses only that $\tau$ is affine and $a$ a $\mathbb Z_4$-quadratic on an affine coordinate system). The induction of S39020 Theorem 2 (cube lemma on triples, strong induction on $|D|$) applies verbatim. $K=\emptyset$ is S39020 on $O_S$. (a) Let $D=\mathrm{supp}\,x\setminus S$. $|D|=0$: $x\in O_S$, (b). $|D|=1$: $x_M$ is a unit, not in $B_t$ or $B_{t'}$, so $t_x=t'_x=0$. $|D|=2$, $D=\{k,k'\}$: if $kk'$ is an edge of $G_t=G_{t'}$, $x\in Q_K$ for its component, (b); otherwise $x\notin P_t\cup P_{t'}$. If $S=\emptyset$, $|\mathrm{supp}\,x|\le2$ with $x$ odd makes $x$ a unit, not in $P_t\cup P_{t'}$. (c) In each case $t'$ is $t$ times a diagonal or controlled Clifford, so a stabilizer state with the same $C$-support. (E1): $P=O_S\cup(1_{k_1k_2k_3}+E_S)$; $\mathrm{CZ}_{a,k_1}$ flips the sign where $x_a=x_{k_1}=1$, i.e. on $1_{k_1k_2k_3}+y$, $y\in E_S$, $y_a=1$, so $|x|\ge5$, and $x=1_{k_1k_2k_3}+e_a+e_{a'}$ is flipped. (E2): $x_{k_1}=1$ only on $1_D+O_S$, weights $\ge5$; there $t'_x=X_\rho|0\rangle$, so $\tau_{t'}$ takes two values; the map gives $|0\rangle-|0\rangle=0$ on $t$ and $|0\rangle-|1\rangle$ on $t'$. (E3): $x_{k_1}=x_{k_3}=1$ forces $x_M=1_{k_1..k_4}$ and $x_S$ odd, weight $\ge5$. $\square$

**Reading.** (1) Referee 14's dichotomy (terms missing $\le2$ units are fixed by weight $\le3$, terms missing $\ge3$ are not) is the termwise shadow of a **pointwise** statement: a slice at $x$ is free only if $x$ meets $\ge3$ missing units of the term. (2) (E3) shows that missing units joined by weight-2 codewords still carry free weight-5 data across components; within one component they do not. (3) The free data of a term at weight $\ge5$ are, in the coordinates of Lemma 1: cross signs between a hull direction and an odd codeword direction (E1), twists and phases of codewords of weight $\ge4$ outside $\bigoplus_KE_K$ (E2), and cross signs between components (E3); and also the code itself above weight 4: $t^{(S)}\otimes|0\rangle_M$ and $t^{(S)}\otimes(|0^D\rangle+|1^D\rangle)\otimes|0\rangle_{M\setminus D}$ with $|D|=4$ agree at every point of weight $\le4$ (their off-hull points $1_D+O_S$ have weight $\ge5$). Proposition 2(a) covers this: the points where they differ meet 4 missing units.

### 1.3 Who contributes at a weight-5 point, and the incomplete-term budget (S39222) — PROVED

**Contributors at $x=1_J$, $|J|=5$** (with $P_t\subseteq O$), sorted by $h_t(J)=|J\setminus S_t|=|J\cap M_t|$:

| $h$ | contributes iff | slice $t_x$ |
|---|---|---|
| 0 | always ($J\subseteq S_t$) | cube extension $(-1)^{B_t(L)}i^{\sum_L\lambda_l}Q^t_L\,t_{e_j}$, base $j\in J$, $L=J\setminus j$ (S38642); determined by weight $\le3$ (S39020) |
| 1 | never | $0$ (no weight-1 codeword) |
| 2 | $J\cap M_t$ is an edge of $G_t$ | determined by weight $\le3$ (Prop 2(a)); in the frame of $Q_K$ with base $e_a$: $(-1)^{B}i^{\lambda}O_{u'}O_{u''}O_v\,t_{e_a}$, $J\cap S_t=\{a,a',a''\}$ |
| 3 | $1_{J\cap M_t}\in B_t$ (weight-3 codeword) | determined up to a free sign $(-1)^{\gamma_t(a)+\gamma_t(a')}$, $J\cap S_t=\{a,a'\}$, $\gamma_t$ a cross-sign functional (E1) |
| 4 | $1_{J\cap M_t}\in B_t$ | free twist and phase on $t_{e_a}$, $J\cap S_t=\{a\}$ (E2), or free cross sign (E3) |
| 5 | $1_J\in B_t$ | free |

So the weight-5 identity at $J$ reads $D(J)=-\sum_{h_t(J)\ge3}c_tt_{1_J}$ with $D(J)=\sum_{h_t(J)\le2}c_tt_{1_J}$, the **determined residual**: a function of the coefficients and the weight-$\le3$ slices (the shadow). Complete terms and terms meeting $J$ in $\le2$ missing units are coupled to the rest only through $D(J)$.

**Theorem 3.** Let $\Psi\ne0$, $g=\chi(\Psi)$, and let $T$, $c$ satisfy the unit identities $\langle e_i|_C\Theta=\Psi$ ($i\in C$), $K=|T|$. For a $w$-set $J$ put $N_3(J)=|\{t:h_t(J)\ge3,\ t_{1_J}\ne0\}|$ and $D(J)=\sum_{t:\,h_t(J)\le2}c_t\,t_{1_J}$.
- (a) $\sum_t\mu_t\le m(K-g)$, and for uniform $J$: $\ \mathbb E\,N_3(J)\le\binom w3\sigma_3\le\binom w3(K-g)$.
- (b) If $\langle1_J|_C\Theta=0$ (e.g. $\Theta=W_m\otimes\Psi$, $w\ge2$), then $\chi(D(J))\le N_3(J)$. Hence for a decomposition of $W_m\otimes\Psi$: $\mathbb E_{|J|=w}\,\chi(D(J))\le\binom w3(K-g)$; at a stall, $<\binom w3\delta g$, and $<10\delta g$ at $w=5$.
- (c) With $P_t\subseteq O$ and $w$ odd, $D(J)$ is the same for any two termwise-matched families with equal coefficients and equal slices at all points of weight $\le3$.
- (d) (bounded blocks) For $l\le m$, any spanning set $U$ of $W_l\otimes\Psi$ has at most $l(|U|-g)$ members incomplete on the $l$-block. So capped growth under $W_l$ for decompositions with at most $\epsilon'g$ incomplete members implies capped TG$_l$ with $\delta_l=\min\{\delta,\epsilon'/l\}$: mostly-complete decompositions are no easier.

*Proof.* (a) First claim: S38251(a) (Lemma C with $\langle e_i|$; valid for any such spanning set, referee 08 §1.2). $\Pr[h_t(J)\ge3]\le\mathbb E\binom{|J\cap M_t|}3=\binom{\mu_t}3\frac{(w)_3}{(m)_3}=\binom w3\frac{(\mu_t)_3}{(m)_3}$ (each 3-subset of $M_t$ lies in $J$ with probability $\frac{(w)_3}{(m)_3}$); sum over $t$; $(\mu)_3/(m)_3\le\mu/m$. (b) Rearrange the identity at $1_J$; each $t_{1_J}$ is a stabilizer state or $0$. (c) Prop 2(a): $S_t=S_{t'}$, so the index sets agree, and the slices agree. (d) Each incomplete member misses $\ge1$ unit, and $\sum_u\mu_u\le l(|U|-g)$ by (a). If $|U|<\min\{(1+\delta_l)g,\text{cap}\}$, at most $l\delta_lg\le\epsilon'g$ members are incomplete, so the restricted hypothesis applies and gives $|U|\ge\min\{(1+\delta)g,\text{cap}\}$, a contradiction. $\square$

**Corollary 4 (the shadow separates $W$ from $f_4$).** If $T$ decomposes $f_4\otimes\Psi$ with $K<(1+\delta)g$, then $\mathbb E_{|J|=5}\,\chi(D(J))>(1-10\delta)g$; if it decomposes $W_m\otimes\Psi$, the same mean is $<10\delta g$. *Proof.* $f_4$ has the unit identities, so (a) holds; at $1_J$ the identity is $D(J)+\sum_{h\ge3}c_tt_{1_J}=\Psi$, so $g\le\chi(D(J))+N_3(J)$. $\square$

**Reading.** (1) Referee 14's channel (C) is real (Prop 2(c)), but at any fixed weight $w$ it is carried at a random point by at most $\binom w3(K-g)$ terms on average: it is paid for by the unit-rate gain. At a stall the free weight-5 data absorb a residual of mean rank $<10\delta g$; with no incomplete terms the residual is $0$. (2) Typical near-full terms ($\mu_t\le\eta m$) meet a random 5-set in $\ge3$ missing units with probability $\le10\eta^3$: "terms missing $\Theta(\eta m)$ units are typical" does not make their free data typical at weight 5. (3) Channel (C) becomes comparable to $g$ only at weights $w$ with $\binom w3\sigma_3\gtrsim g$, i.e. $w\gtrsim(g/\sigma_3)^{1/3}\ge\delta^{-1/3}$: this is the regime of polynomial cutoffs (CG$_\theta$, S39024). (4) Corollary 4: a stall's shadow already "knows" it is a $W$-stall and not an $f_4$-stall at weight 5, up to $10\delta g$. (5) (d) records that heredity cannot be sharpened by asking for completeness on bounded blocks: smallness forces it.

### 1.4 Attempts at a gain law, and where they stop (SKETCH unless marked)

**(α) Kill counts (PROVED from Lemma 1(e), S38250, S39021).** A hull-type incomplete term is killed by a bra $\varphi$ on $C$ iff its core is killed by $\varphi_0$. For the unit, two-point and weight-5 maps the only incompleteness-specific kills are those whose base unit $i$ lies in $M_t$ (rate $\mu_t/m$). Incompleteness *protects* against the weight-5 maps: for $i\in S_t$ and $J\cap M_t\ne\emptyset$, $\langle e_i|-\langle1_J|$ sends a hull-type $t$ to $t_{e_i}\ne0$ (this is the factor $\nu_t^5$ in S39021's proof). Off-hull terms are killed by a two-point map across a codeword iff the extended twist matches, which is the $2^{-r}$ scale of the extended $\tau_t$. So kill counts see incomplete terms at the unit rate plus the $2^{-r}$ scale, and no new rate.

**(β) The coupling as a gain law.** Theorem 3(b) bounds the free channel by the gain ($\mathbb EN_3\le\binom w3\Delta$). It is an upper bound on what incomplete terms can absorb, not a lower bound on $K$. Turning it into growth needs: a family whose shadow satisfies the identities at weights $\le4$ exactly and whose weight-5 determined residual has mean rank $\le\epsilon_0g$ has at least $(1+\delta)g$ members. That is the open statement SG$_5$ of §2. I found no proof: the complete part of such a family is a twisted-product family (S38642) with the weight-5 vanishing up to $\epsilon_0g$, and every tool for those (S39020, S39021, S39022) stops at the $2^{-r}$ scale or at frame misalignment.

**(γ) No large common complete set is forced.** The only proved constraint on $\{M_t\}$ is $\sum_t\mu_t\le m\Delta$ (with heredity, which adds nothing: Theorem 3(d)). Set systems meeting it need no common complete set of size $\gg1/\delta$. Take $M_t$ independent uniform $\lfloor\delta m/2\rfloor$-sets, so $\sum\mu_t\approx\frac\delta2mK\le m\Delta$ when $\Delta\ge\frac\delta2K$. For a fixed $I$ with $|I|=l\ge2/\delta$, each $t$ is incomplete on $I$ independently with probability $\ge1-e^{-1}$. By Chernoff, fewer than $K/4$ are incomplete with probability $\le e^{-cK}$. A union bound over $\le m^l$ sets $I$ is $o(1)$ for $K\gg l\log m$. So, as far as the proved constraints go, the structure "almost all terms complete on a common large $I$" is not forced; this only concerns set systems, not stalls.

**(δ) What missing $\ge3$ units forces.** On $P_t$: only the code (Lemma 1). On the data: nothing termwise, since every code and every value of the free data of Prop 2(c)(3) occurs for stabilizer states. Through the vanishing: only Theorem 3(b), i.e. the free sum at $J$ must equal $-D(J)$. At a stall this is a residual of mean rank $<10\delta g$ at weight 5, and nothing forces the free data to vanish, to be coherent across terms, or to be killable.

**Outcome.** No gain law counting incomplete terms beyond the unit rate and the $2^{-r}$ scale; no stall structure contradicting the stall. What is proved instead is quantitative: at fixed weight the incomplete terms' free data form an $O(\Delta)$ perturbation of the shadow problem (Theorem 3), and they become essential only at weights $\gtrsim\delta^{-1/3}$.

### 1.5 Calibrations (PROVED, by hand)

- **Small case, tight.** $m=3$, $\Psi=|0\rangle$, $W_3=(|e_1\rangle+|e_2\rangle+|e_3\rangle+|111\rangle)-|111\rangle$. The second term has $S=\emptyset$, $B=\langle111\rangle$, $\mu=3$. So $\sigma_1=1=K-g$, and at $J=\{1,2,3\}$: $N_3=1$, $D(J)=|0\rangle$ (the first term's slice), $\chi(D)=1=N_3$, and $\binom33\sigma_3=1$. Every inequality of Theorem 3 is an equality.
- **Products.** The pair decomposition $\{(|e_{2l-1}\rangle+|e_{2l}\rangle)|0\rangle\}\otimes\{s\}$ ($m$ even, $\{s\}$ optimal for $\Psi$) is hull type with $\mu_t=m-2$, and $\sum_t\mu_t/m=\frac m2g\cdot\frac{m-2}m=(\frac m2-1)g=K-g$: equality in near-fullness. At every 5-set no term has $h\le2$ or a nonzero slice, so $D(J)=0=N_3(J)$.
- **$f_4$.** Lemma 1, Prop 2 are termwise and hold for any stabilizer states. Theorem 3(a) uses the unit identities only, so it holds for decompositions of $f_4\otimes\Psi$; (b) holds there at $w=3$ ($f_4$ vanishes at weight 3) and fails at $w=5$, where Corollary 4 replaces it. An argument that uses Theorem 3 only at $w\le4$ therefore also proves $f_4$-growth, as the calibration requires (allowed, open).
- **$T\otimes T$.** Nothing here is stated for magic blocks; the lemmas are termwise, and Theorem 3 needs the $W$ unit identities. In twist coordinates $T^{\otimes k}$ has target $\prod_l(1+\omega z_l)$ with no vanishing (S38642), so the residual $D(J)$ has no analogue. Nothing claimed implies growth under $T$.
- **Barrier families.** The $t_\pi$ of S38253 are complete ($N_3\equiv0$), so $D(J)$ is the full identity, which they violate at weight 3 w.h.p. at window sizes (referee 14 §1.5).

## 2 Obstruction

**What §1 settles about incomplete terms.** At any fixed weight they need no open statement of their own: their free data at a random weight-$w$ point are carried by at most $\binom w3\Delta$ terms on average (Theorem 3), so they can absorb only a residual of mean rank $<\binom w3\delta g$ of the shadow identity. What remains is a statement about shadows. Its weight-5 form is the smallest finishing statement I can isolate that does not ask an argument to read the free data of incomplete terms.

**Conjecture SG$_5$ (shadow growth at weight 5, S39223).** There are $\delta>0$, $\epsilon_0>0$, $\epsilon\in(0,1]$ and $m_0$ such that for all $m\ge m_0$ and $j\ge1$, with $\Psi=W_m^{\otimes j}$ and $g=\chi(\Psi)$: every finite set $T$ of stabilizer states on $C\cup R$ ($|C|=m$) with coefficients $c$ such that
- (i) $\sum_tc_t\langle x|_Ct=W_m(x)\Psi$ for every $x\in\mathbb F_2^C$ with $|x|\le4$, and
- (ii) $\mathbb E_{|J|=5}\,\chi\big(D(J)\big)\le\epsilon_0g$, where $D(J)=\sum_{t:\,|J\setminus S_t|\le2}c_t\langle1_J|_Ct$ and $J$ is uniform among 5-subsets of $C$,

satisfies $|T|\ge\min\{(1+\delta)g,\ m^{2+\epsilon}\}$.

**Reduction (PROVED, S39224).** SG$_5$ with constants $(\delta,\epsilon_0,\epsilon,m_0)$ implies CG (S38646) with $r_0=5$ and constants $(\delta',\epsilon,\max\{m_0,5\})$, $\delta'=\min\{\delta,\epsilon_0/10\}$, for every $j\ge1$; hence TG$'$ (S38190) by S38647, and S0023 by S38191. Conversely, CG with some $r_0\le4$, holding for all $j\ge1$, implies SG$_5$ with the same $(\delta,\epsilon,m_0)$ and any $\epsilon_0$.
*Proof.* Let $T$ span $\Theta$ with $\langle x|_C\Theta=W_m(x)\Psi$ for $|x|\le5$ (a $\rho_5$-family) and $|T|<\min\{(1+\delta')g,m^{2+\epsilon}\}$. Then (i) holds. The unit identities hold, and $\langle1_J|_C\Theta=0$ for $|J|=5$, so Theorem 3(a),(b) give $\mathbb E\chi(D(J))\le10(|T|-g)<10\delta'g\le\epsilon_0g$: (ii) holds. SG$_5$ gives $|T|\ge\min\{(1+\delta)g,m^{2+\epsilon}\}$, a contradiction. So $\rho_5(m;W_m^{\otimes j})\ge\min\{(1+\delta')g,m^{2+\epsilon}\}$ for all $m\ge\max\{m_0,5\}$ and all $j$, in particular on the window range of $\delta'$. Converse: a family with (i) is a $\rho_4$-family, and $\rho_4\ge\rho_{r_0}$ for $r_0\le4$. $\square$

So, with R1 (referee 08) and monotonicity: capped TG$_3$ (all $j$) $\Rightarrow$ CG$_3\Rightarrow$ CG$_4\Rightarrow$ **SG$_5$** $\Rightarrow$ CG$_5\Rightarrow$ TG$'\Rightarrow$ S0023. No converse of any arrow is known.

**Restatement checks.**
1. *Not a witness form.* SG$_5$ asks for no map, kernel, decomposition or move; it is a rank bound for a relaxed class (S38721 does not apply). Like CG$_\theta$ (referee 14), it splits as TG$'$ $\wedge$ growth of the relaxed class at high steps, so it is never easier than TG$'$.
2. *Position.* Weaker than CG$_4$ (and than capped TG$_3$); stronger than CG$_5$. It replaces CG$_5$'s exact weight-5 identity by its determined part up to $\epsilon_0g$, which is exactly what incomplete terms can absorb at a stall (Theorem 3). For complete families ($\mu_t\equiv0$) and $\epsilon_0\to0$ it is CG$_5$ itself.
3. *$f_4$ calibration.* By Corollary 4, families with fewer than $(1+\delta)g$ members decomposing $f_4\otimes\Psi$ have mean residual $>(1-10\delta)g$, so for $\epsilon_0<1-10\delta$ they violate (ii): SG$_5$ reads weight 5 and does not ask for $f_4$-growth. A weight-$\le4$ argument proves CG$_4$, which implies SG$_5$ (allowed).
4. *Imitators.* (imitator)$\otimes$(optimal decomposition of $\Psi$) has $\ge2g$ members (ι$_r\ge2$ for $r\ge3$), so no imitator refutes SG$_5$; $\iota_5\to\infty$ (S38945) is not needed.
5. *$T$ calibration.* There is no magic-block analogue of (ii) (no vanishing, S38642); the $T$-analogue of TG$'$ is circular (S38190 check). Nothing false for $T\otimes T$ is implied.
6. *Uniformity.* An uncapped all-$\Psi$ version would give CG$_5$, hence TG, for all $\Psi$, hence $2^{\Omega(N)}$ for $T$ (S38190 check (5)). SG$_5$ keeps the tower and the cap.
7. *Barrier families.* S38253's $t_\pi$ (window sizes) violate (i) at weight 3 w.h.p. (referee 14); S38414's block-permutation instance violates (i) at weight 3 under S38644's conditions.
8. *Known part.* At $j=1$, SG$_5$ follows from $\lambda(3)>\frac12$ (via CG$_4$), which is open; nothing in the window is known.

**Polynomial cutoffs: where incomplete terms do need a statement (remark, not carded).** For the cutoff $r=\lceil m^\theta\rceil$ of CG$_\theta$ (S39024), the shadow form SG$^{(\theta)}$ (identities exact at weights $\le4$, mean residual $\le\epsilon_0g$ at every odd $w\in[5,m^\theta]$) implies CG$_\theta$ only together with an incomplete-term budget at those weights:
- **IC$_\theta$:** every $\rho_{\lceil m^\theta\rceil}$-family with fewer than $(1+\delta)g$ members has $\mathbb E_{|J|=w}N_3(J)\le\epsilon_0g$ for every odd $w\le m^\theta$.
- IC$_\theta\wedge$SG$^{(\theta)}\Rightarrow$CG$_\theta$ (Theorem 3(b) at each $w$). By Theorem 3(a), IC$_\theta$ holds whenever $\sigma_3\le6\epsilon_0m^{-3\theta}g$, i.e. when the missing sets of relaxed stalls are polynomially thin in the third moment; near-fullness gives only $\sigma_3\le\delta g$.
- IC$_\theta$ alone finishes nothing (CG$_\theta$ makes it vacuous), and SG$^{(\theta)}$ is a further conjecture, so I record the pair here and card only SG$_5$, which needs no budget hypothesis.

**What is still missing, precisely.** A mechanism that forces growth from the shadow: from twisted-product families (complete terms, S38642) plus near-full hull-type and off-hull terms whose weight-$\le3$ data satisfy the $W$ identities exactly and whose determined weight-5 residual is small on average. Every proved tool acts on this shadow through kills ($2^{-r}$, S38252, S39021), through per-fibre counts that misalignment absorbs (S39022), or termwise (S39020, S39221); none uses (ii) as a constraint across terms.

## Hand-back

Line 17 (incomplete terms), file `attacks/round59-bk-star/17-incomplete-terms.md`. No gain law counting incomplete terms beyond the unit rate and the $2^{-r}$ scale. No stall structure contradicting the stall. TG$'$, PBIL$_\eta$ and CG$_\theta$ are not proved; the window is unchanged. Nothing 2-adic, nothing NORM-BASED.
- PROVED (S39220): $P_t=(\mathbb F_2^{S_t}\oplus B_t)\cap O$ with $B_t$ a code on the missing units without weight-1 words. Missing $\ge3$ units forces nothing else. Hull-type terms ($B_t=0$) are complete cores $\otimes|0\rangle$, and their kills are their cores' kills, so kill counts see incompleteness only at the unit rate.
- PROVED (S39221): pointwise determinacy. A slice at $x$ is fixed by the weight-$\le3$ slices when $x$ meets $\le2$ missing units, and on each component of the weight-2-codeword graph. Sharp: CZ (3 missing), controlled-$X$ (4 missing, referee 14), and a new cross-component CZ with only weight-2 codewords.
- PROVED (S39222), budget: at a uniform weight-$w$ point at most $\binom w3(K-g)$ terms on average carry free data. So at a stall the determined weight-5 residual $D(J)$ (a function of the weight-$\le3$ shadow) has mean stabilizer rank $<10\delta g$, against $>(1-10\delta)g$ for an $f_4$-stall. On bounded blocks small decompositions are automatically mostly complete, so a "mostly complete" TG$_l$ is just TG$_l$.
- Answer to the lead: referee 14's channel (C) is real, but at fixed weight it is an $O(\Delta)$ perturbation paid for by the unit-rate gain. It becomes essential only at weights $\gtrsim\delta^{-1/3}$ (polynomial cutoffs). Near-fullness forces no common complete set larger than $O(1/\delta)$ (SKETCH, random set systems).
- OPEN (S39223, Conj SG$_5$): families with the $W$ identities exact at weights $\le4$ and determined weight-5 residual of mean rank $\le\epsilon_0g$ still grow the step in the capped window. PROVED reduction (S39224): CG$_4\Rightarrow$SG$_5\Rightarrow$CG$_5\Rightarrow$TG$'\Rightarrow$S0023.
  - Restatement-checked: not a witness form; never easier than TG$'$; $f_4$-stalls violate it, so it does not ask for $f_4$-growth; no imitator, $T\otimes T$ or barrier family refutes it.
- Remark (not carded): for polynomial cutoffs one also needs IC$_\theta$, an incomplete-term budget at weights $\le m^\theta$. It holds if $\sigma_3\le6\epsilon_0m^{-3\theta}g$.

Cards in `attacks/round59-bk-star/cards-17/`:
- `S39220-support-code-of-a-term-P-t-is-the-odd-part-of-F2-S-t-plus-a-distance-two-code-on-the-missing-units.md`
- `S39221-pointwise-weight-3-determinacy-a-slice-at-a-point-meeting-at-most-two-missing-units-is-fixed-by-the-weight-at-most-3-slices.md`
- `S39222-incomplete-term-budget-at-a-random-weight-w-point-at-most-binom-w-3-times-K-minus-g-terms-carry-free-data.md`
- `S39223-Conj-SG5-shadow-growth-relaxed-W-tower-step-with-weight-5-identity-kept-only-on-the-determined-part.md`
- `S39224-SG5-implies-CG-with-r0-5-hence-TG-prime.md`

Ids S39225-S39259 unused.
