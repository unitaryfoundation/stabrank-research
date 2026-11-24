# Referee 11: the four cards of referee 06, and the 06/07 disagreement

Status: done. Verdicts: S39601 Correct with fixes; S39603 Correct (cosmetic fixes); open S39600 and S39602: restatement checks correct with fixes. Strategic: referee 06 is right in the logical sense (the stall routes need only FSW, which QUP implies and which is not known to imply QUP), lines 01/04/05 and referee 07 are right in the strategic sense (the separation is worth at most one power of $m$, and no lever for it is known). New cards S39750–S39753 in `cards-11/`.

## 0 Inputs read

- `00-brief.md`, `README.md`; `01-formulation.md` §1 and Hand-back; `06-referee-01.md` (all) and the four cards in `cards-06/`; `07-referee-04.md` (all); `02-full-support-reduction.md` (all); `08-referee-02.md` (§1–§3); cards S39522, S39526 (`cards-04/`), S39660 (`cards-08/`).
- `attacks/round39-fullsupport/README.md`; `attacks/round51-restriction/20-fullsupport-brief.md`; `22-fs-T-computational.md` (§1–§5.2, §8, Hand-back); `23-codimension-ladder.md` §0.
- Ledger cards in full: S4481, S4483, S4484, S4509, S38190, `ledger/TEMPLATE.md`. INDEX rows: S0001–S0126, S4421–S4542, S37974, S38130–S38190, S38222, S38250.
- Not read: `writeup/dicke-proxy/`, `attacks/dicke-program/`. No Bash, Glob, Grep, web, code or numerics.

Notation. $Q(c)=\mathrm{fs}(|0^c\rangle)$ ($\mathbb Z_4$ phases, S4483), $O\subseteq\mathbb F_2^m$ the odd strings, $E$ the units. $F_J(m)=\mathrm{ph}_{O^J}(W_m^{\otimes J}|_{O^J})$ as in S39522 (phases on $O^J$ = restrictions of phases on $\mathbb F_2^{mJ}$, referee 07 fix 3); referee 06's $\mathrm{ph}_{O^J}(\cdot)$ is exactly $F_J(m)$. $G(m)=\mathrm{fs}(W_m)/Q(m-1)$ (referee 06), $\rho_1(m)=F_1(m)/Q(m-2)$ (line 04). For a stabilizer state $t$ and a block $C$, $c_{t,C}$ is the codimension in $O$ of $\pi_C(\mathrm{supp}\,t)\cap O$; $\sigma_t$ is the price of S39443.

## 1 Verdicts per card

### 1.1 S39601 (gain relations): Correct with fixes (PROVED, re-derived)

- **(a) lower.** $H=\{x_2+\dots+x_m=0\}$ is a linear hyperplane; $e_1\in H$ and $e_i\notin H$ for $i\ge2$, so $W_m|_H=\delta_{e_1}$. Phases restrict to phases on flats (S39401; closure under affine substitution, referee 07 §1.1), and $X^{e_1}$ moves $e_1$ to $0$ inside $H$. So $\mathrm{fs}(W_m)\ge Q(m-1)$. No flat of dimension $m$ isolates a unit ($E$ spans $O$ affinely), so this is the full pinning bound.
- **(a) upper.** Pair terms $\delta_{e_{2i-1}}+\delta_{e_{2i}}$ are stabilizer states on 1-flats (codimension $m-1$), a singleton has codimension $m$; S4483 gives $\lfloor m/2\rfloor Q(m-1)+(m\bmod2)Q(m)$, and $Q(m)\le Q(1)Q(m-1)=2Q(m-1)$ (tensor product). Check $m=2$: $Q(1)=2\le\mathrm{fs}(W_2)\le Q(1)$. Hence $G(m)\in[1,\lfloor m/2\rfloor+2]$.
- **(b).** $F_1\le\mathrm{fs}(W_m)$ by restriction. Conversely a phase on $O$ in the coordinates $x_1,\dots,x_{m-1}$ extends to $\mathbb F_2^m$ by ignoring $x_m$, and $\mathbf 1_O=\frac12(1-(-1)^{|x|})$ makes two phases of it; $W_m=W_m\mathbf 1_O$, so $\mathrm{fs}(W_m)\le2F_1(m)$. $O\times\{e_1\}^{J-1}$ is a flat of $O^J$ on which $W_m^{\otimes J}$ restricts to $W_m|_O$, so $F_1\le F_J$; the same restriction gives $F_J\le F_{J+1}$. $O\cap H$ has dimension $m-2$ and meets $E$ only in $e_1$, so $Q(m-2)\le F_1$.
- **(c).** A phase on $O^J$, extended by $0$, is a stabilizer state, and $W_m^{\otimes J}$ vanishes off $O^J$.
- **(d).** $A(Q(\ell))\ge\ell$, so $\ell\le CQ(\ell)^\gamma$, $Q(\ell)\ge(\ell/C)^{1/\gamma}$; with (a) at $\ell=m-1$.
- **(e).** S2303(3) is $A(s)\le12\sqrt{s\log_2(2s)}$. At $s=Q(\ell)$: either $s\ge\ell^2$, or $\log_2(2s)<1+2\log_2\ell$ and $s\ge\ell^2/(288\log_2\ell+144)$. At $\ell=m-1$ this is $m^2/(288\log_2m+O(1))$. Correct.

Fixes (none touches the Statement's truth).
1. (b) last clause and (c) are S39522 at $J=1$ (the lower bounds $a(J(m-2))\le F_J$ and $\chi\le F_J$). Cite S39522 and write $\mathrm{ph}_{O^J}(W_m^{\otimes J}|_{O^J})=F_J(m)$, with phases on $O^J$ defined as restrictions (referee 07, fix 3). New in S39601 are (a), the bound $\mathrm{fs}\le2F_1$, and monotonicity in $J$.
2. **The gain is line 04's creation ratio at $J=1$.** From $F_1\le\mathrm{fs}(W_m)\le2F_1$ and $Q(m-2)\le Q(m-1)\le2Q(m-2)$: $\frac12\rho_1(m)\le G(m)\le2\rho_1(m)$ (PROVED). So "$G(m)=m^{o(1)}$" is the yes-answer of Question EMB (S39526) at $J=1$. Add S39522, S39526 to `related`.
3. "(d) ... (equivalently [[S39404]])": equivalent only up to the constant, through S39401 ($U\le A+1$). Description should say so.
4. Small values for the Description: $G(4)=1$, since $\mathrm{fs}(W_4)=\mathrm{fs}(D^4_1)=4$ (S4485) and $Q(3)=4$ (S4522); and $\rho_1(3)=\rho_1(4)=1$ (referee 07 §1.3, from $\mathbf 1[|y|\le1]=\frac12(1+(-1)^{e_2(y)})$ on at most 3 bits). Both come from the mod-4 coincidence of weights $0,1$ with $4,5$, which is void from 4 bits on, so they say nothing about large $m$.
5. Description, last sentence: "$G(m)=m^{o(1)}$ would need a phase decomposition of $W_m$ that does not go through low-dimensional stabilizer terms" is a reading of S4483's own Description (black-box constructions are termwise-priced stabilizer decompositions); label it READING.

### 1.2 S39603 (FSW $\wedge$ CMP$^Q_{\rm stall}\Rightarrow$ TG$'$): Correct (cosmetic fixes)

Re-derivation, with the bookkeeping against S38190.
- S38190 fails at $(\delta,\epsilon,m_0')$ iff some $m\ge m_0'$, $1\le j\le3\log_2m/\log_2(1+\delta)$ has $\chi(W_m^{\otimes(j+1)})<\min\{(1+\delta)\chi(W_m^{\otimes j}),m^{2+\epsilon}\}$. This is verbatim the stall of S39602 at $\epsilon$. TG$'$ needs $\epsilon\in(0,1]$; here $\epsilon\le\epsilon_1\le1$.
- For an optimal $T$ the side condition $A_t\cap O^{j+1}\ne\emptyset$ is automatic: the parity projection $\Pi$ fixes the target, so if it killed a term, the surviving terms would give a decomposition with fewer than $\chi$ terms.
- Upper bound: restriction to $D=O^{j+1}$ is linear, $t|_D$ is a stabilizer function on $D$ with support of codimension $c_t$ in $D$, and S4483 on $D\cong\mathbb F_2^{(m-1)(j+1)}$ gives $F_{j+1}(m)\le\sum_tQ(c_t)\le m^{\zeta(m)}|T|$.
- Lower bound: $F_{j+1}(m)\ge F_1(m)\ge\frac12\mathrm{fs}(W_m)\ge\frac12m^{2+\epsilon'}$ (S39601(b), S39600).
- Contradiction needs $\frac12m^{2+\epsilon'-\zeta(m)}\ge m^{2+\epsilon}$ for $m\ge m_0'$: true since $\epsilon<\epsilon'$ and $\zeta\to0$. So TG$'$ holds at $(\delta,\epsilon,m_0')$, and S0023 follows by S38191.
- Exponent: any $\epsilon'>0$ works ($\epsilon=\min(\epsilon_1,\epsilon'/2)$). With a compression at $m^a$ instead of $m^{o(1)}$ the same proof needs $\epsilon'>a+\epsilon$. There is no $\gamma$-condition because FSW enters as one number, not as a law applied at the deficit (compare S39406, where $\gamma<\frac1{2a}$ is sharp).

Fixes (cosmetic).
1. The Statement concludes S0023 "through S38191"; add S38191 to `uses`, or move that sentence to the Description.
2. Remark "no exponent condition" should read "the only condition is $\epsilon<\epsilon'-(\text{compression exponent})$".
3. The weakest input of this chain is $F_{j+1}(m)\ge m^{2+\epsilon'}$ at the stall heights, not FSW. FSW, QUP and (trivially, $\chi\le F_J$) the tower bound at height $j+1$ each imply it.
4. The card is dominated by S39752 (`cards-11/`): the compression can be taken on one block, twist-free, with a polynomial loss $m^a$, $a<\epsilon'$ (§2.1).

### 1.3 S39600 (FSW, open): restatement check correct, with fixes

- **Is it round 39's question at $k=1$?** Yes, literally. Round 39 asked for $\mathrm{fs}(D^n_k)\ge n^{2+\epsilon}$ and proved it at no $k$; $D^m_1=W_m$, and round 39's pinning bound $Q(n-k)\le\mathrm{fs}(D^n_k)$ at $k=1$ is S39601(a), lower half.
- **Settled or carded?** Neither. In INDEX rows S0001–S0126 and S4421–S4542 there is no card on $\mathrm{fs}(D^n_k)$ beyond quadratic; round 39's only question cards are S4530 (refuted) and S4531 (Gauss cover number). Round 51 line 11 (`22-fs-T-computational.md` §8, not in the ledger) records "nothing beyond round 39" for $\mathrm{fs}(D^n_k)$. So S39600 is the first card for this question and should say so, citing the round 39 README.
- **In line 04's terms** (PROVED, S39601(b)): FSW$_\epsilon$ iff $F_1(m)\ge m^{2+\epsilon-o(1)}$, i.e. S39522's phase-count skeleton uncertainty at $J=1$ with exponent $2+\epsilon$.
- **S4484.** Clause 1 at $k=1$ gives $\mathrm{fs}(W_m)\le\lceil m/2\rceil Q(m)$, so $G\le2\lceil m/2\rceil$, weaker than S39601(a). Clause 2 gives $Q(m-1)\le\frac32\cdot2^{\lceil m/2\rceil}/G$, which is void for $G\le2^{0.03m}$ by S4532. So S4484 puts no constraint on polynomial gains: FSW is **not** shown as hard as QUP (or the goal) by S4484. The card is right here.
- **Round 39's barriers at $k=1$** (the card left this unchecked).
  - The Walsh-side barriers S4504, S4506 and the cubic bound S4509 concern $F_{B,k}$, the rotated target tied to $\chi$ (S4260), not $\mathrm{fs}$ in the computational frame. They neither help nor block FSW.
  - S4509's mechanism moved to the computational frame (PROVED here): for full-support unit states $\tau$, $|\langle\tau|W_m\rangle|^2\le m2^{-m}$, so the Cauchy–Schwarz chain of S4509 gives $s\ge\lambda2^m/m$, hence $s>2^{m-1}/m$ for rank-separated decompositions. For $\delta_0$ the same chain gives $s\ge\lambda2^m$ (the close-pair fact S4493). So the W shape gives this mechanism nothing.
  - The method barriers stated for arbitrary phase sets (Cayley flattenings S4512, single witness S4517, $\lambda_{\min}$ S4461) apply to $W_m$ as to $\delta_0$, since they constrain the span, not the target (SKETCH; read from INDEX titles). Whether S4455 (stabilizer certificates, stated for $Q$) transfers was not checked.
- **Not between QUP and the tower.** QUP $\Rightarrow$ FSW (S39601(d)); the tower bound $\chi(W_m^{\otimes J(m)})\ge m^{2+\epsilon}$ neither implies nor follows from FSW by any known argument. The quantity below both is $F_{J}(m)$ (fix 3 of §1.2).
- Fixes: cite the round 39 README as the origin; add S39522, S39526, S4485, S4522, S39750–S39753 to `related`; record $G(4)=1$; replace "whether round 39's barriers ... bite at $k=1$ is unchecked" by the three bullets above.

### 1.4 S39602 (CMP$^Q_{\rm stall}$, open): restatement check correct, with fixes

- **Vacuous under TG$'$:** yes. TG$'$ at $(\delta_{TG},\epsilon_{TG},m_0)$ makes every stall at $\epsilon\le\epsilon_{TG}$ impossible for $m\ge m_0$ (a stall at $\epsilon$ is one at $\epsilon_{TG}$), so S39602 holds with $(\delta,\epsilon_1)=(\delta_{TG},\epsilon_{TG})$.
- **Restatement of TG$'$?** Not literally, but **given FSW it is TG$'$**: FSW $\wedge$ S39602 $\Rightarrow$ TG$'$ (S39603) and TG$'\Rightarrow$ S39602. So FSW $\wedge$ S39602 $\Leftrightarrow$ FSW $\wedge$ TG$'$, and likewise under QUP. It is the S38721 pattern with partner FSW, as the card says.
- **Sharper form of "modulo FSW" (PROVED here).** At a stall where the conclusion of S39602 holds, the slice lemma (S39520; S39441 at fixed $u$) gives $Q((j+1)(m-2))\le\sum_tQ(c_t)\le m^{\zeta}|T|<m^{2+\epsilon+\zeta}$, and §1.2 gives $\mathrm{fs}(W_m)\le2m^{2+\epsilon+\zeta}$. So S39602 can be true non-vacuously only at values of $m$ where both AND (at scale $(j+1)(m-2)$) and FSW fail.
- **It asks more than the route needs.** For optimal $T$ and every block $b$, $\pi_b(\mathrm{supp}\,t)\cap O\supseteq\pi_b(\mathrm{supp}\,t\cap O^{j+1})$, whose codimension in $O$ is at most $c_t$; so $c_{t,b}\le c_t$. Hence S39602 implies the single-block compression S39751 at every $a>0$, which implies S39660 (S39753(c)). Twists and the other blocks need not be priced (S39750).
- **Versus S39407.** S39407 with its domain fixed to $D=O^{j+1}$ implies S39602 ($Q(c)\le2^c$); with free $D$ the two are incomparable. The card's "neither implies the other" should say "for free $D$".
- **"Polylogarithmic codimension allowed"** holds only if $Q$ is polynomial (the card conditions on this). If $Q(c)\ge2^{\alpha c}$, S39602 and S39407 at $D=O^{j+1}$ both ask for codimension $O(\log m)$ in exponential moment.
- Calibrations (heights $\le2$ vacuous, products above the cap, $t_\pi$ excluded, not base-uniform, not a profile relation): correct.
- Fixes: add S39751, S39753, S39660, S39520 to `related`; record the two bullets "given FSW it is TG$'$" and "non-vacuous only where AND and FSW both fail" in the restatement check.

## 2 Strategic verdict

### 2.1 A single-block, twist-free form of the FSW route (S39750–S39752)

**Lemma (S39750, PROVED).** Let $C\sqcup R$ be the qubits, $\varphi\ne0$ on $\mathbb F_2^C$, $\Psi\ne0$ on $\mathbb F_2^R$, and $\varphi\otimes\Psi=\sum_{t\in T}c_tt$ with stabilizer states $t$. Let $e_t$ be the codimension in $\mathbb F_2^C$ of $\pi_C(\mathrm{supp}\,t)$. Then $\mathrm{fs}(\varphi)\le2\sum_{t}Q(e_t)$ (with factor 1 if $R=\emptyset$, which is S4483). For $\varphi=W_m$ with all $\pi_C(\mathrm{supp}\,t)\subseteq O$: $F_1(m)\le2\sum_tQ(c_{t,C})$, hence $\sum_tQ(c_{t,C})\ge\frac14\mathrm{fs}(W_m)$.

*Proof.* Take $D_B$ the diagonal Clifford of a uniform $B\in\mathrm{Sym}(R)$ ($S$ on the diagonal, CZ off it) acting on $R$ only, then $H_R$. Conjugation sends $X^uZ^w$ to $X^uZ^{w+Bu}$ with $Bu=(0,B_{RR}u_R)$, and after $H_R$ the image is $Z$-type iff $u_C=0$ and $w_R=B_{RR}u_R$. Count $Z$-type elements of the rotated group (their number is $2^{\text{codim of support}}$, S2306(1)):
- $u=0$: the $Z^w$ with $w\in Z_t\cap\mathbb F_2^C$, i.e. $2^{e_t}$ of them, for every $B$; so the rotated codimension is $c'\ge e_t$.
- $0\ne u\in X_t\cap\mathbb F_2^R$: a coset of $Z_t$ ($2^{c}$ elements, $c=\dim Z_t$), each kept with probability $2^{-|R|}$, since $B_{RR}u_R$ is uniform (S2321). As $X_t=Z_t^\perp$, $\dim(X_t\cap\mathbb F_2^R)=|R|-c+e_t$.

So $\mathbb E_B2^{c'}=2^{e_t+1}-2^{c-|R|}$, the computation of S39442(a) with $S=R$, and $\mathbb E_BQ(c')\le Q(e_t)2^{-e_t}\mathbb E2^{c'}<2Q(e_t)$ by $Q(c')\le Q(e_t)2^{c'-e_t}$. Fix $B$ at or below the mean. The rotation acts on $R$ only, so the target becomes $\varphi\otimes\Psi'$, $\Psi'=H_RD_B\Psi\ne0$; restrict to $y=y_0$ with $\Psi'(y_0)\ne0$. Each rotated term is $Q(c')$ phases (S39440(a)/S4483), and phases restrict to phases. So $\Psi'(y_0)\varphi$ lies in the span of $\sum_tQ(c'_t)<2\sum_tQ(e_t)$ phases. For the $O$-form, restrict everything to the flat $O\times\mathbb F_2^R$ first and work in affine coordinates $O\cong\mathbb F_2^{m-1}$; then use S39601(b). $\square$

What is new against S39443: S39443 uses the full $D_B$, which weights the units of the target differently, so it must slice to one unit ($\Gamma_u$) and lands on $\delta_{e_u}$, i.e. on AND. A frame on $R$ alone suffices for the averaging, keeps the target $W_m$ intact, and needs no slice. The price is the survival discount: S39443 weights by $p_t$, S39750 does not. Elementary from S39442 + S4483; novelty only as a form (round 51 `23-codimension-ladder.md` §0 lists no local-on-$R$ frame).

**Conjecture SBP$^{\rm fs}_a$ (S39751, OPEN).** S39660 with $\sigma_{t,b}$ replaced by $Q(c_{t,b})$: there are $a\ge0$, $\delta>0$, $\epsilon\in(0,1]$, $m_0$ such that at every capped stall step some optimal $T$ and some block $C_b$ have, after $\Pi_{C_b}$, $\frac1{|T|}\sum_tQ(c_{t,b})\le m^a$.

**Reduction (S39752, PROVED).** S39600 with $\epsilon'$ and S39751 with $a<\epsilon'$ imply TG$'$. *Proof.* The hypothesis of S39751 at $\epsilon$ covers every stall at $\epsilon''\le\epsilon$, so take $\epsilon''=\min(\epsilon,(\epsilon'-a)/2)$. At such a stall, optimal $T$ loses no term under $\Pi_{C_b}$, and S39750 with $C=C_b$, $\Psi=W_m^{\otimes j}$ gives $m^a|T|\ge\sum_tQ(c_{t,b})\ge\frac14m^{2+\epsilon'}$, so $|T|\ge\frac14m^{2+\epsilon'-a}>m^{2+\epsilon''}$ for large $m$, a contradiction. TG$'$ holds at $(\delta,\epsilon'',m_0')$. $\square$ The same proof works at any base $\Psi$ in place of $W_m^{\otimes j}$ (S39750 is base-uniform); its strength there is that of S39661's base-general clause and was not re-checked.

So S39603 is the special case "all blocks, twists priced, $a=o(1)$" of S39752, up to the constant.

### 2.2 How much the W shape can buy (S39753, PROVED)

For a decomposition $T$ of $W_m\otimes\Psi$ with $C$-marginals in $O$, let $\mu_\sigma=\frac1{|T|}\sum_t\sigma_t$ and $\mu_Q=\frac1{|T|}\sum_tQ(c_{t,C})$. The AND certificate is $C_A=Q(m-2)/(2\mu_\sigma)$ (S39443), the shape certificate is $C_F=F_1(m)/(2\mu_Q)$ (S39750); both are lower bounds for $|T|$.
- (a) $\mu_\sigma\le\mu_Q\le2m\,\mu_\sigma$. Left: $\sigma_t\le p_tQ(c_{t,C})$ (S39443). Right: $P_t\ne\emptyset$ consists of nonzero strings, so some unit slice meets it, $p_t\ge\frac1m$; a surviving slice has $\hat c\ge c_{t,C}-1$ and $Q(c-1)\ge\frac12Q(c)$; so $\sigma_t\ge Q(c_{t,C})/(2m)$ (for $c_{t,C}=0$, $\sigma_t=1$).
- (b) $\frac1{2m}C_A\le C_F\le(m+1)\,C_A$. Use $Q(m-2)\le F_1(m)\le2\lceil m/2\rceil Q(m-2)$ (S39522 at $J=1$) and (a).
- (c) S39602 $\Rightarrow$ S39751$_a$ for every $a>0$ (§1.4) $\Rightarrow$ S39660$_a$ (by (a)) $\Rightarrow$ S39751$_{a'}$ for every $a'>a+1$ (by (a)).

Reading. On every decomposition the shape-sensitive certificate beats the AND certificate by at most the factor $m+1$, and loses to it by at most $2m$. The gain $G\le\lfloor m/2\rfloor+2$ and the survival discount $p_t\ge\frac1m$ are the two sides of the same single power of $m$.

### 2.3 What is true

The disagreement uses "separate" in two senses. Both sides are right in one of them.

1. **Every uncertainty input of every stall route in round 60 is implied by QUP** (PROVED). The inputs are $Q(m-2)$ (S39443/S39661), $\mathrm{fs}(W_m)$ or $F_1(m)$ (S39603, S39752), and $F_{j+1}(m)$ (S39603's chain); all are at least $Q(m-2)$. So direction 1 never needs more than direction 2 on the uncertainty side.
2. **The weakest of them is not known to imply QUP** (referee 06 is right). FSW is shape-sensitive, so S39401 does not cap it; S4484 allows every $G\le\lceil m/2\rceil$ (§1.3). Line 01's "CMP$_{\rm stall}$ is TG$'$ modulo QUP" should read "the stall compressions are TG$'$ modulo FSW" for the FSW routes.
3. **FSW is "QUP or gain", not a target between QUP and the tower** (PROVED, arithmetic). $\mathrm{fs}(W_m)=G(m)\,Q(m-1)$, so FSW$_\epsilon$ says $G(m)Q(m-1)\ge m^{2+\epsilon}$ for large $m$. QUP gives it at $G\ge1$; a gain $G\ge m^\eta$ gives it with S2303(3). FSW is as hard as QUP exactly when $G(m)=m^{o(1)}$ (EMB yes at $J=1$, S39526): then FSW$_\epsilon$ is AND at exponent $2+\epsilon-o(1)$ on $m-1$ bits. It is not as hard as QUP by S4484. No implication is known between FSW and the tower bound in either direction (§1.3). What lies below both QUP and the tower is $F_J(m)$ at the stall heights.
4. **The separation is worth at most one power of $m$** (S39753, PROVED). On every decomposition the FSW certificate exceeds the AND certificate by at most $m+1$. One power of $m$ is more than the $m^\epsilon$ the goal needs, so the separation is not void: with $Q(N)=\Theta(N^2/\log N)$ and $G(m)=\Theta(m)$, FSW holds with $\epsilon$ close to $1$ while QUP fails.
5. **No lever for the gain is known** (lines 01/04/05 and referee 07 are right). Known: $1\le G\le\lfloor m/2\rfloor+2$; black-box constructions from a $\delta_0$ decomposition realize the upper order (S4483's Description); $G(4)=1$ and $\rho_1(3)=\rho_1(4)=1$, from a mod-4 coincidence that fails from 4 bits on. No argument gives $G(m)\to\infty$. The round 39 mechanisms either do not see the W shape (S4509 in the computational frame, §1.3) or are method barriers that hold for every target. Referee 08 met the same quantity: whether S39443 is tight for complete terms at $\Psi=1$ is whether $F_1(m)=O(Q(m-2))$, i.e. $\rho_1=O(1)$.
6. **The compression half is TG$'$ modulo its input, in every form** (S38721; S39602 and S39660 checked above and by referee 08). Under FSW, S39751 and S39602 are each equivalent to TG$'$; under AND$_A$, so is S39660. No refereed stall fact reaches any of them (S39447).

So: direction 1 separates from direction 2 **logically** (its finishing pairs need FSW, which is strictly weaker as a hypothesis as far as anyone knows), but **not by any known lever**. Its only independent content is the gain $G$, the $k=1$ case of round 39's open question measured against pinning, and the compression, which is TG$'$ itself once the input holds.

### 2.4 The smallest open statements of direction 1 not implied by QUP

- **Given QUP** (AND$_A$ with $A>2$), direction 1 still needs a compression, and the weakest found is **S39660** (SBP$^{\rm cap}_a$, survival-weighted, one block, twists free, $a<A-2-\epsilon$; S39661). Under AND$_A$ it is equivalent to TG$'$. Nothing smaller is known: S39602 $\Rightarrow$ S39751 $\Rightarrow$ S39660 (S39753(c)).
- **Without QUP** the smallest finishing pair is **FSW$_{\epsilon'}$ $\wedge$ S39751$_a$, $a<\epsilon'$** (S39752). It dominates S39603. The compression S39751 is at most one power of $m$ stronger than S39660 (S39753(c)).
- **On the uncertainty side alone**, the only direction-1 statement not implied by QUP is the polynomial gain
  $$\text{GAIN}_\eta:\qquad\mathrm{fs}(W_m)\ \ge\ m^{\eta}\,Q(m-1)\quad\text{for all large }m,\ \text{some }\eta>0,$$
  equivalently $\rho_1(m)\ge m^{\eta-o(1)}$, the polynomial no-answer to S39526 at $J=1$. GAIN$_\eta$ implies FSW$_{\eta-o(1)}$ unconditionally (S39601(e)). That would be the first superquadratic full-support bound for any Dicke state, a result on its own. It is OPEN, with no mechanism and no evidence either way at large $m$. It is already posed by S39526 at $J=1$, so I add no card; the coordinator may add the $J=1$ reading to S39526.

### 2.5 Recommendation

- Adopt referee 06's cards with the fixes of §3, and add S39750–S39753. Retire "TG$'$ modulo QUP" for the FSW routes in favour of "TG$'$ modulo FSW, and FSW is QUP or GAIN".
- Do not open a compression line: S39751 and S39660 are TG$'$ under their inputs, and S39447 shows that the refereed stall facts cannot reach them.
- If direction 1 gets one more line, make it **GAIN** on its own: prove $G(m)\to\infty$ (even $\omega(1)$ is new), or refute it with a decomposition of the radius-1 Hamming ball on $m-1$ bits into $m^{o(1)}Q(m-2)$ phases. A refutation settles the disagreement (FSW $\Leftrightarrow$ AND). A proof gives FSW and a superquadratic $\mathrm{fs}(W_m)$ unconditionally.

## 3 Fixes

For the coordinator; referee 06's files are not edited. No Statement needs to change, so no superseding card is written.

| card | fix | kind |
|---|---|---|
| S39600 | Say it is the $k=1$ case of round 39's question ($\mathrm{fs}(D^n_k)\ge n^{2+\epsilon}$), first carded here; cite the round 39 README. Add `related`: S39522, S39526, S4485, S4522, S39750–S39753. Add: FSW$_\epsilon$ iff $F_1(m)\ge m^{2+\epsilon-o(1)}$; $G(4)=1$. Replace "whether round 39's barriers bite at $k=1$ is unchecked" by §1.3 (S4504/S4506/S4509 concern the Walsh form; S4509's chain in the computational frame gives $s>2^{m-1}/m$ for rank-separated decompositions, nothing W-specific; S4512, S4517, S4461 apply to every target, SKETCH). Add: no implication known with the tower bound either way. | description |
| S39601 | Cite S39522 for (b) last clause and (c); define phases on $O^J$ as restrictions; write $\mathrm{ph}_{O^J}(\cdot)=F_J(m)$. Add $\frac12\rho_1\le G\le2\rho_1$, so the gain is S39526 at $J=1$. "(equivalently S39404)" holds up to the constant (S39401). Label the last Description sentence READING. | description |
| S39602 | Restatement check: add "given FSW (or QUP) it is equivalent to TG$'$; FSW $\wedge$ S39602 $\Leftrightarrow$ FSW $\wedge$ TG$'$" and "at a stall where it holds, $Q((j+1)(m-2))<m^{2+\epsilon+\zeta}$ and $\mathrm{fs}(W_m)<2m^{2+\epsilon+\zeta}$". "Neither implies nor follows from S39407" holds for free $D$; at $D=O^{j+1}$ S39407 implies it. Note it implies S39751 at every $a>0$ and S39660 (S39753). Add `related`: S39520, S39660, S39751, S39753. | restatement check |
| S39603 | Add S38191 to `uses` (or move the S0023 clause to the Description). "No exponent condition" becomes "$\epsilon<\epsilon'-(\text{compression exponent})$". Note that the weakest input of the chain is $F_{j+1}(m)\ge m^{2+\epsilon'}$, and that S39752 dominates the card. Add `related`: S39522, S39661, S39752. | cosmetic |
| 06 report §2.2 | The "READING" on whether $G$ can be $m^{o(1)}$: still open; what is known is §2.3 item 5. "FSW sits between QUP and nothing" is right; it is not between QUP and the tower. | report |
| 06 report §2.4 | "The minimal finishing pair on this route is FSW $\wedge$ CMP$^Q_{\rm stall}$": replace by FSW $\wedge$ S39751 (S39752). | report |
| 01 report, verdict line | Referee 06's fix 9 is right in substance. Suggested wording: "Support-size uncertainty is the AND case (S39401). The stall routes need only FSW (S39600), which QUP implies; FSW is QUP or a polynomial gain of $W_m$ over a point (S39526 at $J=1$), worth at most one power of $m$ (S39753), and no lever for the gain is known." | wording |
| S39526 (line 04) | Add the $J=1$ reading: $\rho_1\asymp G$; a polynomial no-answer at $J=1$ gives FSW unconditionally and, with S39751, TG$'$ (S39752). Its "No ... gives only a tower-rank bound" should add "or, with a stall compression, TG$'$". Replace its small evidence as referee 07 fix 6 says. | description |
| S39522 (line 04) | Add `related`: S39601, S39753. | cross-reference |

## Hand-back

Referee 11 (referee 06's cards, and the 06/07 disagreement). Report `attacks/round60-skeleton-uncertainty/11-referee-06-cards.md`. No exponent moved; goal and TG$'$ not proved. No ledger edits; other agents' files untouched.

Verdicts (`cards-06/`):
- `S39601-gain-of-W-m-over-a-point-and-the-odd-product-domain.md`: **Correct with fixes.** (a)–(e) and $G\in[1,\lfloor m/2\rfloor+2]$ re-derived. (b)'s last clause and (c) duplicate S39522; $\frac12\rho_1\le G\le2\rho_1$, so the gain is EMB (S39526) at $J=1$; $G(4)=1$.
- `S39603-FSW-and-CMP-Q-stall-imply-TG-prime.md`: **Correct.** Bookkeeping against S38190 checks: needs $\epsilon\le\epsilon_1$, $\epsilon<\epsilon'$, no $\gamma$-condition. Cosmetic fixes: S38191 to `uses`; weakest input is $F_{j+1}$. Dominated by S39752.
- `S39600-Conj-FSW-full-support-rank-of-W-m-is-superquadratic.md` (open): **check correct, with fixes.** Exactly round 39's question at $k=1$. Not settled, and not carded before. S4484 does not block polynomial gains. S4509's mechanism sees nothing W-specific. No implication is known with the tower bound, so FSW is not between QUP and the tower.
- `S39602-Conj-CMP-Q-stall-Q-weighted-compression-on-the-odd-product-domain.md` (open): **check correct, with fixes.** Vacuous under TG$'$. Given FSW it is TG$'$, and it is non-vacuous only where AND and FSW both fail. It implies S39751 at every $a>0$.

Strategic verdict: both sides are right, in different senses.
- Logically, referee 06 is right. The stall routes need only FSW. QUP implies FSW, and FSW is "QUP or a polynomial gain $G(m)\ge m^\eta$".
- Strategically, lines 01/04/05 and referee 07 are right. On every decomposition the shape certificate beats the AND certificate by at most $m+1$ (S39753). No lever gives even $G\to\infty$.
- Smallest open statements not implied by QUP:
  - with QUP, the compression S39660, which is TG$'$ under AND;
  - without QUP, FSW $\wedge$ S39751 (S39752);
  - on the uncertainty side, GAIN$_\eta$: $\mathrm{fs}(W_m)\ge m^\eta Q(m-1)$. This is S39526 at $J=1$; no new card.

New cards (`cards-11/`):
- PROVED: `S39750-marginal-pricing-lemma-fs-of-the-block-target-is-at-most-twice-the-Q-price-of-the-block-marginals.md`, `S39752-FSW-and-SBP-fs-with-a-below-eps-prime-imply-TG-prime.md`, `S39753-shape-and-AND-certificates-of-a-W-block-agree-within-one-power-of-m.md`.
- OPEN: `S39751-Conj-SBP-fs-single-block-marginal-Q-price-at-capped-W-tower-stalls-is-at-most-m-to-the-a.md`.
- Ids S39754–S39779 unused.

Recommendation: no compression line. If direction 1 continues, run one line on GAIN: prove $G\to\infty$, or refute it with an $m^{o(1)}Q(m-2)$ decomposition of the radius-1 Hamming ball.
