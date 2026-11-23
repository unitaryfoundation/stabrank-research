# Line 19 (round 52, wave 2): referee of line 10 (`10-reduction-and-pure-case.md`, cards S33030–S33037)

Status: complete. Every mathematical claim of line 10 checks: the coordinator SKETCH, R-lin, R-bdd and R-WS (S33030, S33031, S33036), S32869 $\Rightarrow$ WS, Lemma J, Theorem C, Corollaries C1, C1 (b), C2, Theorem D, Lemma D1 and Corollary D2. Fixes are statement and citation hygiene only (S33033, S32802, S33036, S33037). One referee observation, PROVED here: the contraction thresholds of D2 improve from $19$ and $55$ to $13$ and $35$ (card S33150). Pure reasoning, no code.

## 0 Inputs read

`00-brief.md`, `00-brief-wave2.md`; `10-reduction-and-pure-case.md` (all); `cards-10/S33030`–`S33037` (all); `01-lambda3-entangled.md` (all); `06-referee-01.md` (all); `cards-01/S32801`, `S32802`; `cards-03/S32865`, `S32869`; `cards-06/S32940`; ledger cards S0326, S0366, S0373. For cross-reference only (not refereed here): `cards-08/S32981`, `cards-13/S33120`, `S33121`, `S33122`, `S33127`; grep of `11-w-stability-adversary.md` for mentions of S33037.

Conventions are line 01's and line 10's: $L=\{1,2,3\}$, $\mathcal O$ the odd space of $L$, $P=\{e_1,e_2,e_3,111\}$, $D=\operatorname{dir}P$, $B=\lceil b/2\rceil$, $e=|T|-\chi(\phi)$, $T_4$ the Schmidt-rank-4 terms, $s=(\mathbb 1\otimes J_s)\Omega$ for $s\in T_4$, $V_s,S_s,C_s,\sigma_s$ as in route file 2.0, $K=\mathcal O\cap W_3^\perp$. Pure reasoning, no code.

## 1 Part 1: the reductions (S33030, S33031, S33036, S33037)

### 1.1 The coordinator SKETCH and R-lin (S33030) — Correct

Each step was rechecked.

1. *Slice set.* $(\langle e_1|\otimes\mathbb 1)\psi_{3,b}=W_b$; each slice $s_{e_1}$ is $0$ or a stabilizer state ([[S0373]] (1), three times). So the set $S$ of nonzero slices up to scalars spans $W_b$ and $|S|\le|T|$. Preimages of distinct elements of $S$ are distinct terms. The slices are $Z_R$-odd because $T\subseteq\mathcal D(3,b)$ ([[S0326]]).
2. *$R$-dimension.* The support $\Gamma_s$ of $s$ projects into $P$, so $\dim\operatorname{pr}_L\Delta\le2$ and $\tilde d_s\le\dim\Delta\le2+\dim A_{e_1}$. Correct (Lemma 3 (d) of line 01).
3. *Theorem A.* $5(|T|-t_4)\le56e$, so at most $11.2e$ terms of Schmidt rank $\le2$ in all.
4. *SKETCH constant.* With (iii) of [[S32802]], at most $14\cdot2^{w+2}e=56\cdot2^we$ terms of $T_4$ have $\tilde d_s\le w+2$. So $\beta b\le(11.2+56\cdot2^w)e$. The SKETCH is correct as written.
5. *Improvement $56\to20$.* For $s\in T_4$ all four slice supports are translates of $\Delta_0$, so $\dim A_{e_k}=\dim A_{e_1}=d_s$ for every $k$. Prop B (i) is charged by $d_s=\dim A_{e_k}$, with kill probability exactly $2^{-d_s-2}$ (line 01, 1.6; rechecked by referee 06, 1.8). So $\#\{s\ k\text{-aligned}:d_s\le w\}\le2^w\cdot4e$ for each $k$. Class (X) terms are $L$-classical with $\ker\bar a=0$, so $\operatorname{rank}\bar a=\dim D=2$ and $\tilde d_s=d_s+2$; Prop B (ii) gives at most $2^{w+2}\cdot2e=8\cdot2^we$ of them with $d_s\le w$. Every term of $T_4$ is $k$-aligned for some $k$ or of class (X) (Corollary 3'), so the union bound gives $n_4\le(12+8)2^we=20\cdot2^we$.
6. *Conclusion.* Either $|T|>(\frac12+\epsilon)b$, or $\beta b\le(11.2+20\cdot2^w)e$ and $\gamma(3,b)=B+e\ge\frac b2+e$. Hence the bound for $b\ge m_0$. The limit $\lambda(3)$ exists ([[S0350]]). With $w=3$ the constant is $\beta/171.2$. Correct.

The route file's Remark (1) holds: only $Z_L$-oddness is used, so the bound holds for every $Z_L$-odd decomposition with $|T|$ in place of $\gamma(3,b)$. Remark (3) holds: only $Z_R$-odd slice sets occur.

One fix concerns the card hygiene of the cited card, not line 10's mathematics. S33030 and S33036 use parts (i) and (ii) of Proposition B, but the Statement of [[S32802]] contains only (iii). Before adoption, add to the Statement of S32802: "(i) for each $k\in L$, $\sum_{s\ k\text{-aligned}}2^{-\dim A_{e_k}(s)}\le4(|T|-\chi(\phi))$; (ii) $\sum_{s\ L\text{-classical}}2^{-\tilde d_s}\le2(|T|-\chi(\phi))$". Both are proved in its pointer and were checked by referee 06. Alternatively, S33030 and S33036 can cite line 01, Section 1.6. [[S32981]] (line 08) uses (i) too.

### 1.2 R-bdd (S33031) and S33032 — Correct

If $|T|>\frac b2+K$, the bound holds. Otherwise $|S|\le\frac b2+K$, and [[S32865]] at excess $K$ gives $\beta_Kb$ terms with $\dim A_{e_1}\le w_K$, so $e\ge\beta_Kb/(11.2+20\cdot2^{w_K})$ exactly as in 1.1. For fixed $K$, $\liminf_b(\gamma(3,b)-\frac b2)\ge K$, and $K$ is arbitrary. The Dicke consequence: $\chi(D^n_2)-\frac n2\ge\gamma(3,n-3)-\frac{n-3}2-\frac32$ by [[S0320]].

S33032 (conjecture). The telescoping checks: $\gamma(3,2)=2$ and the differences lie in $\{1,2\}$ ([[S0366]]), so $\gamma(3,2k)=k+1+\#\{2\le j\le k:\text{difference }2\}$. Odd $b$ follow from even $b$ by monotonicity in $b$ ([[S0314]]). "Known: $\gamma(3,b)\ge B+1$" is [[S0317]] with $a=3$. The title calls the statement "weakest form of R1": R1 implies it, and the converse is not claimed. Fine.

### 1.3 R-WS (S33036) — Correct; two minor fixes

1. *Rotation.* Take $U$ Clifford on $R$ with $U\mathcal MU^\dagger=\langle Z\rangle$. Then $T^U=(\mathbb 1\otimes U)T$ consists of $Z_L$-odd stabilizer states, Schmidt ranks are unchanged, and it decomposes $W_3\otimes UW_b$, with $\chi(UW_b)=B$.
2. *Dimension of a rotated slice.* For a stabilizer state $u$, the $Z$-type part of $\mathcal L(u)$ is the annihilator of the direction of $\operatorname{supp}u$. So $\dim\operatorname{supp}u=b-\dim(\mathcal L(u)\cap\langle Z\rangle)$, and with $\mathcal L(Uv)=U\mathcal L(v)U^\dagger$ this gives $\dim\operatorname{supp}Uv=\dim_{\mathcal M}v$.
3. *Charge.* Choose one preimage $s_v\in T$ for each $v\in S$. Terms of Schmidt rank $\le2$ have charge $\le1$ each, and there are at most $11.2e$ of them by [[S32800]] for $T^U$. A Schmidt-rank-4 term is $k$-aligned in $T^U$ (charge $2^{-d_v}$, total $\le4e$ per $k$ by [[S32802]] (i) for $T^U$, which holds for every $\phi$) or of class (X) in $T^U$ ($\tilde d=d_v+2$, total $\le4\cdot2e$ by (ii)).
4. Hence $\beta b\le\sum_{v}2^{-\dim_{\mathcal M}v}\le(11.2+12+8)e=31.2e$, and $\gamma(3,b)\ge\frac b2+\frac{\beta}{31.2}b$ in that case. Correct.

The last paragraph of route-file 2.4 is also correct. For $s\in T_4$ and $\xi\notin K$, $(\langle\xi|\otimes\mathbb 1)s=\frac12J_s\bar\xi$ is a stabilizer state $\psi\in V_s$ with $S_s\subseteq\mathcal L(\psi)\subseteq C_s$ and $[\mathcal L(\psi):S_s]=4$. So $\dim(\mathcal L(\psi)\cap\mathcal M)\le\dim(S_s\cap\mathcal M)+2$, i.e. $\dim_{\mathcal M}\psi\ge\tilde d_s(\mathcal M)-2$, and [[S33034]] (c) bounds the charge of a pure decomposition by $4\cdot6e=24e$.

Fixes (wording and citation only):
- (a) For pure decompositions the row $e_1$ with Prop B already gives $20e$, since there are no rank-$\le2$ terms. So "at the price of the constant $24$ in place of $31.2$" should read "with constant $24$, against $20$ for the row $e_1$ and $31.2$ in general". The point of the remark is the free choice of row, not the constant.
- (b) S33036's Description uses [[S33034]] (c) for that remark, so add S33034 to `related`.

Cross-reference (not a fix; line 13 is unrefereed). [[S33121]] gives $\sum_T2^{-\tilde d_s}\le6e$ over all terms, and [[S33127]] gives WM $\Rightarrow\lambda(3)\ge\frac12+\min(\epsilon,\frac\eta{12})$, with WM the fixed-basis form of WS. These do not obviously rotate.
- Their tests contract column by column in the computational basis of $R$.
- They need the rank of a *weighted* $W_b$ ([[S0317]]).
- After a Clifford $U$ on $R$, the test images are $\mathcal M$-diagonal reweightings of $W_b$, and S0317 says nothing about their rank.

Line 01's Prop B and line 10's Theorem C hold for every $\phi$, so they rotate for free. That is why R-WS is, as far as I can see, the only proved basis-free reduction, and why its constant is $31.2$ rather than $12$. Recording this does not affect any verdict.

### 1.4 WS (S33037) and S32869 $\Rightarrow$ WS — Correct; one Description fix

The statement is well posed: $\dim_{\mathcal M}v\in[0,m]$, and the charge is computed for a set $S$ of states up to scalars. [[S32869]] implies it with $\mathcal M=\langle Z\rangle$ and $\beta'=\beta2^{-w}$: at least $\beta m$ terms each contribute $\ge2^{-w}$. Correct.

WS is not trivially true (heuristic, not a proof). A uniformly random Lagrangian $\mathcal M$ meets a fixed $\mathcal L(v)$ in dimension $O(1)$ on average, so it gives exponentially small charge. And no single $\mathcal M$ need fit $\Theta(m)$ unrelated terms. Line 11 does not refute WS either: its lifted constructions are low-dimensional in a Bell basis, as its "Remark (lifted constructions are logically narrow)" says.

Calibration. Pairings: $\frac m2$ terms of dimension $1$, charge $\frac m4$. $W_4$-blocks: $\frac m2$ terms of dimension $3$, charge $\frac m{16}$. Here $W_4=\frac12(\mathbf 1_{O_4}+(-1)^{\sum_{i<j}y_iy_j}\mathbf 1_{O_4})$, and on odd $y$ the quadratic sign is $+1$ at weight $1$ and $-1$ at weight $3$. So $\beta=\frac1{16}$ fits both. Correct.

Fix (Description of S33037). Line 13's W-mass stability [[S33122]] is WS with $\mathcal M=\langle Z\rangle$ fixed. So $[[S32869]]\Rightarrow[[S33122]]\Rightarrow[[S33037]]$ ([[S33124]] for the first arrow), and WS is the weakest of the three. Add S33122 to `related` and say so.

## 2 Theorem C (S33033) — Correct; Statement fix (add the per-family bound)

**Lemma J.** Correct.
- The $16$ classes are $X^uZ^v$ with $u\in D$ and $v\in\mathbb F_2^3/\langle111\rangle$.
- $\operatorname{Stab}(\zeta_{12})=\{1,X^{110},Z^{001},X^{110}Z^{001}\}$, and the other two by symmetry. The nine nontrivial classes are distinct: the $X$-parts $110,101,011$ differ, and the $Z$-parts $001,010,100$ are distinct modulo $111$.
- $\operatorname{Stab}(|111\rangle)$ is the $Z$-type classes.
- The Pauli orbit of $\zeta_{ij}$ is, up to phases, $e_i\pm e_j$ and $e_k\pm111$. Only $e_i-e_j$ is orthogonal to $W_3$, so $\xi=Q_L\zeta\notin K$ whenever $Q_L\notin\operatorname{Stab}(\zeta)$. Also $\xi\perp\zeta$, since a two-qubit stabilizer group is a maximal commuting set.

**The functionals.** Correct.
- For each junk $\zeta$, nontrivial coset $f$, Hermitian $Q_L\in f$ and $\epsilon=\pm1$: $G(W_3\otimes\phi)=\langle\xi|W_3\rangle\phi+\epsilon\langle Q_L\xi|W_3\rangle Q_R\phi=\langle\xi|W_3\rangle\phi$, because $Q_L\xi=\zeta\perp W_3$.
- $Q_L'=iQ_Lg$, with $g\in\operatorname{Stab}(\zeta)$ Hermitian and anticommuting with $Q_L$, is Hermitian and squares to $\mathbb 1$: $(iQ_Lg)^\dagger=-igQ_L=iQ_Lg$, and $(iQ_Lg)^2=-Q_LgQ_Lg=Q_L^2g^2=\mathbb 1$. It lies in $f$, and $Q_L'\zeta=\pm i\xi$.
- $\frac12(\mathbb 1+\epsilon Q_L\otimes Q_R)$ is a Pauli projector, so $G$ maps stabilizer states to $0$ or stabilizer states. Hence each $G$ kills at most $e$ terms.

**Kill criterion (step 3).** Correct; every case was redone.
- $(\langle\gamma|\otimes\mathbb 1)s=\frac12J_s\bar\gamma$, and $\langle\xi|Q_L=\langle\zeta|$ ($Q_L$ Hermitian, $Q_L^2=\mathbb 1$). So $G(s)=\frac12(J_s\bar\xi+\epsilon Q_RJ_s\zeta)$ with $\bar\xi=\pm\xi$ and $\zeta$ real.
- $Q_R\notin C_s$: $Q_RV_s\subseteq V_s^\perp$, no kill. $Q_R\in S_s$: $Q_RJ_s\zeta\propto J_s\zeta\perp J_s\bar\xi$, no kill.
- $Q_R\in C_s\setminus S_s$ with $Q_RJ_s=\eta J_s\tau$ ($\tau$ normalised to phase in $\{\pm1,\pm i\}$; then $\eta\in\{\pm1,\pm i\}$ as an eigenvalue of the Pauli $(\tau^T)^{-1}\otimes Q_R$). If $\tau\notin f$, then $Q_L\tau\notin\operatorname{Stab}(\zeta)$, so $\tau\zeta\perp Q_L\zeta=\xi$, no kill. If $\tau\in f$, then $\tau\zeta=\kappa\xi$ with $\kappa\in\{\pm1,\pm i\}$, so $G(s)=\frac12(1+\epsilon\lambda)J_s\bar\xi$ and $G'(s)=\frac12(\bar\rho+\epsilon\lambda)J_s\bar\xi$ with $\lambda\in\{\pm1,\pm i\}$ and $\rho=\pm i$. Exactly one of the four kills $s$: $\epsilon=-\lambda$ if $\lambda$ is real, $\epsilon=-\bar\rho/\lambda$ if $\lambda$ is imaginary.

**Counting (step 4).** Correct. A class $\tau\ne1$ lies outside $\operatorname{Stab}(\zeta_{ij})$ for at least two pairs $ij$ (Lemma J), and for each such pair in exactly one nontrivial coset. So a term with $Q\in C_s\setminus S_s$ is killed by at least $2$ of the $36$ functionals with $Q_R=Q$: $2n_Q\le36e$. Within the $36$, the classes served exactly twice are the nine of Lemma J. Over all four junk states, only the three $Z^{e_k}$ are served exactly twice, since they lie in one $\operatorname{Stab}(\zeta_{ij})$ and in $\operatorname{Stab}(|111\rangle)$. So adding the $|111\rangle$ families cannot lower the constant $18$ uniformly. The per-family bound $\le4e$ (four functionals, each killing every term of the family exactly once) is correct, also for $\zeta=|111\rangle$, where it is the twisted (F1) with arbitrary $Q_R$. The measure form is $\sum_s\pi(C_s\setminus S_s)=\sum_Q\pi(Q)n_Q$.

**Fix (Statement of S33033, before adoption).** S33034 (a) and (b) use the per-family bound, but S33033's Statement has only $18e$; the per-family bound sits in the Description. Add to the Statement: "For $s\in T_4$ and $Q\in C_s$ let $\sigma_s(Q)$ be the Pauli class $\tau$ on $\mathcal O$ modulo $Z_L$ and phases with $QJ_s\propto J_s\tau$, where $s=\frac12\sum_{x\in P}|x\rangle\otimes J_s|x\rangle$. For every junk stabilizer state $\zeta\in\mathcal O\cap W_3^\perp$, every nontrivial coset $f$ of its stabilizer classes and every Pauli $Q$ on $R$: $\#\{s\in T_4:Q\in C_s,\ \sigma_s(Q)\in f\}\le4e$." No new card is needed, since S33033 is a proposal.

**Hand check (a term killed by exactly two of the 36 functionals).** Take $b=2$ and $s=\frac12\sum_{x\in P}|x\rangle|x_2x_3\rangle$, so $J_s|x\rangle=|x_2x_3\rangle$, $V_s=\mathbb C^4$, $S_s=1$. For $Q=Z_{R_1}$: $\sigma_s(Q)=Z^{e_2}$, which lies in $\operatorname{Stab}(\zeta_{13})$ and $\operatorname{Stab}(|111\rangle)$.
- In the family $(\zeta_{12},Z^{e_2}\operatorname{Stab})$: $(\mathbb 1+\epsilon Z_2\otimes Z_{R_1})s=(1+\epsilon)s$, so $\epsilon=-1$ kills and $\epsilon=+1$ gives $\frac1{\sqrt2}(|00\rangle+|10\rangle)\ne0$.
- With $Q_L'=-X_1Y_2$: $\xi'=-i(e_1+e_2)/\sqrt2$, and $G'(s)=\frac1{2\sqrt2}(i+\epsilon)(|00\rangle+|10\rangle)\ne0$ for both signs.
- In the family $(\zeta_{23},Z^{e_2}\operatorname{Stab})$, exactly one functional kills.

So two kills, as claimed. The formula gives $\lambda=1$ and $\bar\rho=i$, which matches.

## 3 Corollaries (S33034) — (a), (b), (c) Correct

**(a) Common frame, $|T'|\le4e$, slope $\frac23$.** Correct.
- $QJ_s|111\rangle\propto J_s|e_1\rangle\in V_s\setminus0$ forces $Q\in C_s$, since otherwise $QV_s\subseteq V_s^\perp$.
- It forces $Q\notin S_s$, since $J_s|111\rangle\perp J_s|e_1\rangle$.
- It forces $\tau|111\rangle\propto|e_1\rangle$, i.e. $\tau\in X^{e_2+e_3}\operatorname{Stab}(|111\rangle)$, one family of $|111\rangle$.
- Directly: the four functionals $s\mapsto s_{e_1}+\omega Qs_{111}$, $\omega\in\{\pm1,\pm i\}$, kill each $s\in T'$ exactly once, because the ratio $s_{e_1}/(Qs_{111})$ is a phase in $\{\pm1,\pm i\}$.

For pure $T$: $|T|\le4(|T|-\chi)$, so $|T|\ge\frac43\chi$. The bound $|T'|\le4e$ itself needs no purity, only $T'\subseteq T_4$.

Route-file remark after C1 (not in a card). "The controlled-Pauli Clifford $\sum_{x\in P}|x\rangle\langle x|\otimes Q_x$" is a Clifford only when $x\mapsto Q_x$ is affine on $P$, i.e. $Q_1Q_2Q_3\propto\mathbb 1$. In general the hypothesis only gives $Q_1Q_2Q_3\in\mathcal L(s_{111})$ for each $s$, since $\sigma_s(Q_1Q_2Q_3)$ is $Z$-type. Then $\Theta_s$ need not be a stabilizer state. The count that the remark describes (each term killed by $3$ of the $12$ functionals $s_{e_k}+\omega Q_ks_{111}$) does not need either, and gives $|T'|\le4e$ again. Verdict on the remark: Unchecked as worded, harmless.

**(b) Common junk basis, $|T'|\le8e$, slope $\frac47$.** Correct.
- $\mathcal L_0=\mathcal L(J_s|111\rangle)$ contains $S_s$ (with index $4$) and lies in $C_s$.
- $\sigma_s(\mathcal L_0/S_s)=\operatorname{Stab}(|111\rangle)=\{1,Z^{e_1},Z^{e_2},Z^{e_3}\}$.
- $f_{ij}=Z^{e_i}\operatorname{Stab}(\zeta_{ij})$ meets the $Z$-classes in $\{Z^{e_i},Z^{e_i+e_k}\equiv Z^{e_j}\}$, so each $Z^{e_k}$ lies in exactly two of $f_{12},f_{13},f_{23}$.
- For $Q\in\mathcal L_0$: $2\#\{s\in T':Q\notin S_s\}\le3\cdot4e$.
- Averaging over $Q$ uniform on $\mathcal L_0$: $\Pr[Q\notin S_s]=\frac34$, so $|T'|\le8e$.

For pure $T$: $7|T|\ge8\chi$, slope $\frac47$.

**(c) Basis-free charge, $\sum_{T_4}2^{-\tilde d_s(\mathcal M)}\le6e$.** Correct.
- $C_s\cap\mathcal M=(S_s+\mathcal M)^\perp$ and $\dim(S_s+\mathcal M)=2b-2-\dim(S_s\cap\mathcal M)$, so $|C_s\cap\mathcal M|=4|S_s\cap\mathcal M|$.
- The uniform $\pi$ on $\mathcal M$ gives $\pi(C_s\setminus S_s)=3\cdot2^{-\tilde d_s(\mathcal M)}$, and Theorem C gives $3\sum\le18e$.
- Identification at $\mathcal M=\langle Z\rangle$: $Z^c\in S_s$ iff $(-1)^{c\cdot y}$ is constant on the union of the slice supports, which is the $R$-support $\tilde A_s$, an affine flat of dimension $\tilde d_s$ (Lemma 3 (d)). So $\dim(S_s\cap\langle Z\rangle)=b-\tilde d_s$. General $\mathcal M$ follows by conjugation.

Independent check in class (Z) with $\mathcal M=\langle Z\rangle$. All slices lie on one flat $A$ with $s_x\propto Z^{w_x}s_{e_1}$. Then $Z^c\in C_s$ iff $Z^cs_{e_1}\in V_s$ iff $c\in w_x+\Delta_0^\perp$ for some $x$. That is $4\cdot2^{b-d}$ strings, of which $2^{b-d}$ lie in $S_s$. So the fraction $3\cdot2^{-d}$ matches.

The consequences are right: $6e$ against $14e$ in [[S32802]] (iii); $17.2=11.2+6$ against $25.2$; and "all but $6\cdot2^de$ terms have $\tilde d_s(\mathcal M_b)>d$". Compared with line 13's [[S33121]]: that bound is $6e$ over *all* terms but in the computational basis only, while (c) is over $T_4$ but in every basis and for every $\phi$. They are independent, and neither implies the other.

## 4 Theorem D (S33035) — Correct; constants correct; thresholds improvable (S33150)

**Theorem D.** Correct.
- $\langle r|_\Sigma W_b=\alpha W_{R\setminus\Sigma}+\gamma|0^{R\setminus\Sigma}\rangle$ with $\alpha=\langle r|0^\Sigma\rangle\ne0$, and $\Pi^-$ removes the even part. So $\Lambda\psi_{3,b}=\alpha W_3\otimes W_{b-m}$, with $b-m\ge1$ because $\Sigma\subsetneq R$. The case $\Sigma=\emptyset$ is allowed and reduces to Theorem A.
- $\Lambda$ acts on $R$ only, so the images are $0$ or $Z_L$-odd stabilizer states of no larger Schmidt rank.
- Theorem A for the image family, counted with multiplicity (its double count only needs $\phi$ in the span of the nonzero images), gives $56(|T|-z)\ge56\lceil\frac{b-m}2\rceil+5n$.
- $\lceil\frac b2\rceil-\lceil\frac{b-m}2\rceil\le\lceil\frac m2\rceil$ by subadditivity of $\lceil\cdot\rceil$.

**Lemma D1.** Correct. With $Q=Q_\Sigma\otimes\mathbb 1$ and $\langle r|Q_\Sigma=\mu\langle r|$: $\eta(\tau^T\otimes\mathbb 1)s'=(\mathbb 1\otimes\langle r|_\Sigma)(\mathbb 1\otimes Q)s=\mu s'$. So $\operatorname{ran}_L(s')$ lies in an eigenspace of $\tau^T|_{\mathcal O}$. That operator is a nonscalar Pauli on a two-qubit space, so its eigenspaces have dimension $2$. $\Pi^-$ does not raise the rank.

**D2 (a), (b).** Correct.
- (a) uses $r=|0^\Sigma\rangle$, an eigenvector of every $Z$-type Pauli on $\Sigma$.
- (b): with $p_0$ excluded, a term of $T'$ keeps at least $\ell-1$ good coordinates. It drops with probability $\ge1-(1-q)^{\ell-1}$. Also $\mathbb E\lceil m/2\rceil\le(q(b-1)+1)/2$.
- The slope: with $|T'|=|T|\ge\frac b2$ and $q=\frac1{\ell-1}$, $e\ge[\frac{5(1-e^{-1})}{112}-\frac1{2(\ell-1)}]b-\frac12$.

**Numbers.** $\frac{5(1-e^{-1})}{112}=0.028220$ and $\frac1{36}=0.027778$, so $c_{19}=4.42\cdot10^{-4}$ and $c_{18}<0$; $c_\infty=0.0282$. For all single-qubit types the per-coordinate rate is $\frac q3$, so the condition is $\frac3{2(\ell-1)}<0.028220$, i.e. $\ell\ge55$ ($\ell=54$ gives $0.028302$). The three states $|0\rangle,|+\rangle,|{+i}\rangle$ all have nonzero overlap with $|0\rangle$. All correct.

Route-file 2.5, item 3, "at least $(0.0078-o(1))b$ codes have fewer than $19$": correct as derived ($q=\frac1{18}$; $\frac{28}{5\cdot18}/(1-e^{-1})=0.4922$; $|T_4|\ge\frac b2-11.2e$). "For every $\ell(b)\to\infty$ all but $o(b)$": correct with $q=\ell^{-1/2}$.

**Improvement (PROVED here; card S33150).** The choice $q=\frac1{\ell-1}$ is far from optimal. Put $k=\ell-1$ and $g_k(q)=\frac5{112}(1-(1-q)^k)-\frac q2$. D2 (b) with $|T'|=|T|\ge\frac b2$ gives $|T|\ge(\frac12+g_k(q))b-\frac12$ for *every* $q\in(0,1)$.
- $g_k$ is concave with $g_k(0)=0$ and $g_k'(0)=\frac{5k}{112}-\frac12$. So $c^*_\ell:=\max_qg_k(q)>0$ iff $k>11.2$, i.e. iff $\ell\ge13$. This is exact for the method.
- Values. $c^*_{13}$: the maximum is at $(1-q)^{11}=\frac{14}{15}$, $q=0.00625$, and gives $1.1\cdot10^{-4}$. $c^*_{19}$: at $(1-q)^{17}=\frac{28}{45}$, $q=0.0275$, it gives $3.9\cdot10^{-3}$, nine times $c_{19}$. $c^*_\infty=\frac5{112}=0.0446$, with $q\to0$ and $qk\to\infty$.
- Single-qubit logicals of any type: $g_k(q)=\frac5{112}(1-(1-\frac q3)^k)-\frac q2$, positive somewhere iff $\frac{5k}{336}>\frac12$, i.e. $\ell\ge35$ (against $55$).
- Anatomy. If $e=o(b)$, then $\#\{s\in T_4:\ge\ell\text{ weight-one }Z\text{-logicals}\}\le(\frac{28}{5(\ell-1)}+o(1))b$.

Proof of the last item. For fixed $q$, D2 (b) gives $\limsup|T'|/b\le\frac{28}5\cdot\frac q{1-(1-q)^k}$, and $q/(1-(1-q)^k)$ decreases to $\frac1k$ as $q\downarrow0$ (since $1-(1-q)^k$ is concave). At $\ell=19$ this leaves at least $(\frac12-\frac{28}{90}-o(1))b=(0.189-o(1))b$ codes with fewer than $19$, against $0.0078$. $\square$

## 5 Hand checks on known decompositions

All by hand. In the three known families every term has Schmidt rank $1$ ($t_4=0$). So Theorem C and S33034 hold vacuously there, and I test them on a pure decomposition built for the purpose (test 4).

1. **$\psi_{3,3}$, both block forms** ($|T|=3$, $e=1$; $u=W_3+|111\rangle=\mathbf 1_{O_3}$, $v=W_3-|111\rangle$).
   - Slice set at $e_1$: $\{u,v\}$ in both forms, each of dimension $2$. Its $\langle Z\rangle$-charge is $\frac12$, and its charge in $\mathcal M=\mathcal L(u)$ is at most $1+\frac14$. Both are $\le31.2e$, and there are $3\le11.2e$ rank-$\le2$ terms.
   - Theorem D with $\Sigma=\{p\}$, $r=|0\rangle$: the point term dies ($z=1$), and $u,v$ contract to $\mathbf 1_{O_2}$ and $W_2$, both odd ($n=2$). Check: $3\ge1+1+\frac{10}{56}$.
   - With $\Sigma$ two coordinates and $r=|00\rangle$: $z=1$, $n=2$, $3\ge1+1+\frac{10}{56}$.
2. **Block decomposition of $\psi_{3,6}$** ($|T|=5$, $e=2$). Terms: $\frac12u\otimes u0$, $\frac12v\otimes v0$, $\frac12u\otimes0u$, $\frac12v\otimes0v$ and $-|111\rangle\otimes(|111\,000\rangle+|000\,111\rangle)$.
   - Slices at $e_1$: four states of dimension $2$, charge $1\le62.4$.
   - Theorem D with $\Sigma=B_1$ and $r=|000\rangle$: the two $B_1$-terms die ($z=2$), and the other three survive as products ($n=3$). Check: $5\ge2+2+\frac{15}{56}$, so $e\ge0.27$.
   - Same $\Sigma$ with $r=|{+}{+}{+}\rangle$: $\Pi^-$ now kills the two $B_1$-terms (their image is a multiple of $|000\rangle$ on $B_2$, which is even), and the point term keeps only $|111\rangle\otimes|111\rangle$. Again $z=2$, $n=3$.
3. **Pairing** ($|T|=2B$, $e=B$).
   - Slice set: the $B$ pair states $r_c$ (dimension $1$; dimension $0$ for a singleton when $b$ is odd), charge about $\frac B2\le31.2B$.
   - Theorem D with $\Sigma$ one pair and $r=|00\rangle$: $z=2$, $n=2B-2$, and $2B\ge B+1+\frac5{56}(2B-2)$.
4. **A pure decomposition with rank-4 terms** (built here; it tests Theorem C non-vacuously). Take $R$ of two qubits, $J_0|e_1\rangle=|00\rangle$, $J_0|e_2\rangle=|10\rangle$, $J_0|e_3\rangle=|01\rangle$, $J_0|111\rangle=|11\rangle$, and $g=|00\rangle+|10\rangle+|01\rangle$ ($\chi(g)=2$). Then $|g\rangle\langle g|=\frac14\sum_P\langle g|P|g\rangle P$ has exactly $10$ nonzero coefficients: $I,Z_1,Z_2,Z_1Z_2,X_1,X_1Z_2,X_2,Z_1X_2,X_1X_2,Y_1Y_2$. Since $J_0^\dagger g=W_3$, the terms $s_P=(\mathbb 1\otimes PJ_0)\Omega$ give $\sum_Pc_Ps_P=\frac12W_3\otimes g$. That is a decomposition by $10$ $Z_L$-odd terms of Schmidt rank $4$, with $e=8$.
   - Every $s_P$ has $V_s=\mathbb C^4$, so $S_s=1$. From $QPJ_0=\pm PJ_0\tau_0$ with $\tau_0=J_0^\dagger QJ_0$, $\sigma_{s_P}(Q)=\tau_0$ for all $P$.
   - Theorem C: $n_Q=10\le144$; per family $10\le32$.
   - Per functional: $\lambda_P=\pm\lambda_0$, with the sign the commutation of $P$ with $Q$, so a functional kills one commutation class of the $10$. That must be $\le e=8$. For $Q=X_1X_2$ the classes have sizes $6$ and $4$. In general no $Q\ne1$ has $8$ of the $10$ in one class: solving the commutation conditions against the six missing Paulis is inconsistent. So the cap holds with room.
   - S33034 (a): $Q=X_1X_2=J_0X^{e_2+e_3}J_0^\dagger$ is a common frame for all $10$ terms; $10\le4e=32$, and $10\ge\frac43\cdot2$. S33034 (c) at $\langle Z\rangle$: $10\cdot\frac14=2.5\le48$.

No test strains any inequality of line 10. As in referee 06's tests, the constants come from double counting and are slack on every small case. The tightness that occurs is per functional ($k\le e$), not in the sums.

## 6 Verdicts on the cards, and the fixes

| card | verdict | fix |
|---|---|---|
| SKETCH (coordinator) | Correct | none; constant $56\cdot2^w$ correct as written |
| S33030 R-lin | Correct | cite Prop B (i), (ii): add them to the Statement of [[S32802]] before adoption, or cite line 01, 1.6 |
| S33031 R-bdd | Correct | same citation fix |
| S33032 | Statement fine (conjecture) | none |
| S33033 Theorem C | Correct | Statement: add the per-family bound $\le4e$ ("nontrivial coset"), which S33034 (a), (b) use; text in Section 2 |
| S33034 (a), (b), (c) | Correct | none in the card; the route-file remark on the "controlled-Pauli Clifford" is Unchecked as worded and harmless (Section 3) |
| S33035 Theorem D, D1, D2 | Correct | optional: the thresholds $\ell\ge19$, $55$ can be lowered to $13$, $35$ (S33150) |
| S33036 R-WS | Correct | wording of the "$24$" remark (Section 1.3 (a)); add [[S33034]] to `related` |
| S33037 WS | Statement fine (conjecture); S32869 $\Rightarrow$ WS Correct | Description: WS is implied by line 13's [[S33122]], the fixed-basis form; add it to `related` |

Lemma J, the four junk states, the $36$ functionals, the kill criterion ($Q_R$ a nontrivial logical of $V_s$ whose class lies in the coset $f$ matched to $(\zeta,Q_L)$), and the constants $18e$ and $4e$ are all Correct. So are the reductions' constants ($11.2$, $20$, $31.2$, $171.2$ at $w=3$), $c_{19}\approx4.4\cdot10^{-4}$ and $\ell\ge55$. (O2) in route-file Section 3 is correctly called an equivalent localisation of [[S32940]], not a weakening. Nothing in line 10 is Wrong.

Card written: `cards-19/S33150` (proposition, proved here, unrefereed): optimised contraction thresholds for weight-one logicals. Ids S33151–S33169 unused. Nothing in `ledger/` was edited.

## Hand-back

All claims of line 10 check; nothing is Wrong.
- Coordinator SKETCH: **Correct** as written, constant $56\cdot2^w$ included.
- S33030 (S32869 $\Rightarrow\lambda(3)\ge\frac12+\min(\epsilon,\beta/(11.2+20\cdot2^w))$): **Correct**. Prop B (i) is charged by slice dimension, with kill probability exactly $2^{-d-2}$; all four slices of a rank-4 term have the same dimension; class (X) has $\tilde d=d+2$. So $12+8=20$ replaces $56$. Fix (citation): (i) and (ii) of S32802 are not in its card Statement. Add them before adoption, or cite line 01, 1.6.
- S33031 (S32865 $\Rightarrow\gamma(3,b)-\frac b2\to\infty$, hence S32866): **Correct**. S33032: the statement and its telescoping are fine.
- S33036 (WS $\Rightarrow$ R1, $\beta/31.2$): **Correct**. The rotation by a Clifford on $R$ is legitimate because Theorem A and Prop B hold for every $\phi$. Fix (wording): for pure decompositions the row $e_1$ gives $20$; any of the $56$ rows gives $24$. Line 13's $\eta/12$ route does not obviously rotate: it needs ranks of $\mathcal M$-reweighted $W_b$.
- S33037 (WS): well posed. S32869 $\Rightarrow$ WS is **Correct** ($\beta2^{-w}$). Fix (Description): WS is also implied by line 13's WM (S33122), so it is the weakest of the three forms.
- S33033 (Theorem C): **Correct**. Lemma J (nine distinct classes); $\xi=Q_L\zeta\notin K$; $G(\text{target})=\langle\xi|W_3\rangle\phi$; exactly one of the four functionals of the matching family kills; $2n_Q\le36e$; per family $\le4e$. Fix (Statement): add the per-family bound, which S33034 (a), (b) use.
- S33034: (a) $\frac43$, (b) $\frac87$ and (c) $6e$ in every basis are all **Correct**; $|C_s\cap\mathcal M|=4|S_s\cap\mathcal M|$ was rechecked, with an independent class-(Z) count. The route-file remark calling the map a "controlled-Pauli Clifford" needs $Q_1Q_2Q_3\propto\mathbb 1$; it is harmless.
- S33035 (Theorem D, D1, D2): **Correct**, including $c_{19}=4.4\cdot10^{-4}$, $c_{18}<0$, $\ell\ge55$ and the $0.0078$. Improvable: optimising $q$ gives slope $>\frac12$ for $\ell\ge13$ ($c^*_{19}\approx3.9\cdot10^{-3}$) and $\ell\ge35$ for all types. If $e=o(b)$, at most $(\frac{28}{5(\ell-1)}+o(1))b$ codes have $\ell$ weight-one $Z$-logicals.
- Hand tests: both $\psi_{3,3}$ blocks, the $\psi_{3,6}$ block and the pairing (all $t_4=0$; reductions and Theorem D checked, all slack). Also a 10-term pure decomposition of $W_3\otimes(|00\rangle+|10\rangle+|01\rangle)$ by rank-4 terms ($e=8$): $n_Q=10\le144$, per family $10\le32$, every functional kills $\le7\le8$, and a common frame exists. Nothing strains.
- Card: S33150 (optimised contraction thresholds, PROVED in Section 4, needs its own referee). Ids S33151–S33169 unused. No ledger edits.
