# Line 02: from near-full to full support

Status: done. No exponent moved; TG$'$ and S0023 not proved. Result: an exact conversion (price $=Q(\text{codim})$), a base-uniform twist-free single-block bound $\sum_t\sigma_t\ge\frac12Q(m-2)$ that is tight at both ends, and the split SBP$_a\wedge$AND$_A$ ($A>2+a+\epsilon$) ⇒ TG$'$. Cards S39440–S39447 in `cards-02/`.

## 0 Inputs read

- `00-brief.md` (all), `attacks/round59-bk-star/README.md` (Outcome and wave tables).
- Ledger cards: S2303, S2306, S2320 (Sinha–Lovitz); S4481, S4483, S4484 (round 39 full-support pricing); S38250–S38253, S38330, S38333 (round 58); S38850, S39220, S39222, S39264 (round 59).
- `attacks/round51-restriction/23-codimension-ladder.md` §0–§2 (S9040 ladder, S9041 sharpness, Lemmas 1.1–1.2 on phases and slices). Not read: §3 onward of that file, so novelty of Claims 3–4 (partial-Hadamard frames, single-block bound) is checked only against its §0 summary ("nothing found on local-Clifford frames").
- Not read: `writeup/dicke-proxy/`, `attacks/dicke-program/` (rule). No Bash, no numerics.

**Notation.** $O\subseteq\mathbb F_2^m$ odd strings, $E\subseteq O$ units, $n=mJ$, blocks $C_1,\dots,C_J$, $\Phi_J=W_m^{\otimes J}=\mathbf 1_{E^J}$. $Q(c)=\mathrm{fs}(|0^c\rangle)$, the least number of full-support $\mathbb Z_4$-quadratic phases spanning $\delta_0$ on $\mathbb F_2^c$ (S4483), $Q(0)=1$. Known: $Q(c)\ge c^2/(288\log_2c+O(1))$ (S2303(3)), $Q(c)\le\min(2^{\lceil c/2\rceil},7^{\lceil c/6\rceil})$ (S4481/S2385, S4532), $Q$ nondecreasing and submultiplicative (S9040(3)). $\Pi=\bigotimes_b\frac12(I-Z^{\otimes m}_{C_b})$ is the parity projection (S38850(a), applied block by block); after it every term is supported in $O^J$, an affine flat of dimension $n-J$.

For a stabilizer state $t$ supported in $O^J$: $c_t$ = codimension of $\mathrm{supp}\,t$ in $O^J$; $c_{t,b}$ = codimension of $\pi_b(\mathrm{supp}\,t)$ in $O$; $\kappa_t=\sum_b\dim\pi_b(\mathrm{supp}\,t)-\dim\mathrm{supp}\,t$ (cross-block codimension). The *price* of $t$ is $Q(c_t)$, and $K_{\rm eff}=\sum_tQ(c_t)$.

## 1 Claims

### Claim 1 (S39440; PROVED). Exact price of a term, and its anatomy

(a) A stabilizer state $s$ on $\mathbb F_2^N$ whose support has codimension $c$ has $\mathrm{fs}(s)=Q(c)$. Monomial (Hadamard-free) Cliffords preserve $c$ and $\mathrm{fs}$.

(b) For $t$ supported in $O^J$: $c_t=\sum_bc_{t,b}+\kappa_t$. With $S_{t,b}$, $M_{t,b}$, $B_{t,b}$ the present units, missing units and support code of S39220 in block $b$, $\mu_{t,b}=|M_{t,b}|$: $c_{t,b}=\mu_{t,b}-\dim B_{t,b}$, so $c_{t,b}=0$ iff $t$ is complete on $C_b$, and $1\le c_{t,b}\le\mu_{t,b}$ otherwise; $c_{t,b}=\mu_{t,b}$ iff $B_{t,b}=0$ (hull type).

(c) Let $\kappa_{t,b}=\dim\pi_b A+\dim\pi_{-b}A-\dim A$ ($A=\mathrm{supp}\,t$) be the support correlation across $C_b\mid\mathrm{rest}$. Then $\max_b\kappa_{t,b}\le\kappa_t\le\sum_b\kappa_{t,b}$, and in the normal form of S38330 across $C_b\mid R$ ($t=\kappa\sum_xi^{a(x)}|x\rangle\otimes U|\tau(x)\rangle$), $\kappa_{t,b}$ is the rank, modulo the common direction space $L_t$ of the $R$-slices, of the $X$-part of the twist $x\mapsto\tau(x)$. Hence $\kappa_{t,b}\le r_{t,b}$ (entanglement across the cut), and twists with trivial $X$-part (phase or $Z$-type entanglement) cost nothing.

*Proof.* (a) $\le$: S4483 (or S9040 at $c=0$). $\ge$: pick a $c$-dimensional flat $B$ meeting $\mathrm{supp}\,s$ in one point $p$ (a complement of the direction space through $p$). Restricting any full-support decomposition of $s$ to $B$ gives one of $s(p)\delta_p$ on $B\cong\mathbb F_2^c$, since restrictions of phases are phases (round 51 file 23, Lemma 1.1(c)); so $\mathrm{fs}(s)\ge Q(c)$. Monomial Cliffords are $D\,X^a\,P_L$ ($D$ diagonal Clifford, $P_L$ a linear permutation of the basis); they map flats to flats of the same codimension and phases to phases (Lemma 1.1(a),(b) there). This is S9041 transported by monomial Cliffords.
(b) $\dim O^J=(m-1)J$ and $\dim A=\sum_b\dim\pi_bA-\kappa_t$. By S39220(a), $\pi_bA=(\mathbb F_2^{S}\oplus B)\cap O$ has codimension $|M|-\dim B$ in $O$, and $\dim B\le|M|-1$ when $M\ne\emptyset$ (a code without weight-1 words is proper).
(c) $\kappa_t-\kappa_{t,b}=\sum_{b'\ne b}\dim\pi_{b'}A-\dim\pi_{-b}A\ge0$ (the cross-block codimension of $\pi_{-b}A$). For the upper bound, $\sum_b\kappa_{t,b}-\kappa_t=\sum_b\dim\pi_{-b}A-(J-1)\dim A=\dim A-\sum_b\dim(A_0\cap V_b)\ge0$, where $A_0$ is the direction space and $V_b$ the $b$-th coordinate block: the subspaces $A_0\cap V_b$ are independent. In the normal form the $R$-slices are $U|\tau(x)\rangle$, all Pauli images of one state, so their supports are translates $v(x)+L_t$ with $v$ affine and equal to the $X$-part of the Pauli $|\tau(x_0)\rangle\mapsto|\tau(x)\rangle$ conjugated by $U$. So $A=\{(x,y):x\in P_t,\ y\in v(x)+L_t\}$, $\dim A=\dim P_t+\dim L_t$, $\dim\pi_RA=\dim L_t+\mathrm{rank}_{L_t}(v)$, and $\kappa_{t,b}=\mathrm{rank}_{L_t}(v)\le\mathrm{rank}\,\tau=r_{t,b}$. $\square$

**Reading.** $K_{\rm eff}/K=\mathbb E_tQ(c_t)$ exactly (termwise; no smarter conversion of one term exists by (a)). The price is driven by two things only: hull-type missing units (per block) and $X$-type twists between blocks (support correlation). Refereed stall facts bound neither in an exponential moment: S38251(a) bounds $\sum_t\mu_{t,b}\le m\Delta$ (a first moment, mean $<\delta m$ per block), and S38251(e)/S38252 bound entanglement from *below* ($\mathbb E2^{-r_t}<7\delta+\frac3{m-1}$), without splitting it into $X$ and $Z$ parts.

### Claim 2 (S39441; PROVED). The transversal slice: in the computational frame a W tower poses the AND problem

Let $\Phi_J=\sum_{t\in T}c_tt$ with every $t$ supported in $O^J$ (WLOG by $\Pi$). For $u=(u_b)\in C_1\times\dots\times C_J$ put $\Lambda_u=\{x\in O^J:x_{b,u_b}=1\ \forall b\}$, a flat of dimension $n-2J$ on which $\Phi_J$ is the point indicator of $(e_{u_1},\dots,e_{u_J})$.
(a) $Q(n-2J)\le\sum_{t:\,t|_{\Lambda_u}\ne0}Q(c_t^{\Lambda_u})\le\sum_tQ(c_t)=K_{\rm eff}$, where $c^{\Lambda}_t\le c_t$ is the codimension in $\Lambda$ of $\mathrm{supp}\,t\cap\Lambda$. Hence $|T|\ge Q(n-2J)/\max_tQ(c_t)$ and $|T|\cdot\mathbb E_tQ(c_t)\ge Q(n-2J)$.
(a$'$) **Averaged slice.** With $u$ uniform and the *slice price* $\pi_t:=\mathbb E_u\big[\mathbf 1[t|_{\Lambda_u}\ne0]\,Q(c^{\Lambda_u}_t)\big]\le p_tQ(c_t)$, $p_t=\Pr_u[t|_{\Lambda_u}\ne0]$:
$$\sum_{t\in T}\pi_t\ \ge\ Q(n-2J).$$
It is exact at both ends: for pair products $t=\bigotimes_b(|e_{i_b}\rangle+|e_{j_b}\rangle)$ one has $\pi_t=(2/m)^JQ(n-2J)$, so it gives $|T|\ge(m/2)^J$, the covering (product) bound; for complete decompositions $\pi_t=1$ and it gives $|T|\ge Q(n-2J)$.
(b) If a nondecreasing $f$ satisfies $\mathrm{fs}(g)\ge f(N-\log_2|\mathrm{supp}\,g|)$ for all $g$ on all $\mathbb F_2^N$ (a support-uncertainty law, e.g. S2303(2) or any SUP$_\gamma$), then on $\Phi_J$ the slice certifies at least as much: $\mathrm{fs}(\Phi_J|_{O^J})\ge Q(n-2J)\ge f(n-2J)\ge f((m-1-\log_2m)J)$, the last being what $f$ gives on $O^J$ directly.
(c) For $W_m\otimes\Psi$ with general $\Psi$ the slice exists on the new block only and gives $\mathrm{fs}\ge Q(m-2)$: additive, as S38333.

*Proof.* (a) Restriction to $\Lambda_u$ is linear and maps each $t$ to $0$ or a stabilizer function on $\Lambda_u$ of codimension $\le c_t$ (round 51 file 23, Lemma 1.2, with flats in place of slices: intersecting with $\Lambda$ adds no equation on $\mathrm{dir}\,\Lambda$ beyond those of $A_t$). Apply S4483 on $\Lambda_u\cong\mathbb F_2^{n-2J}$ to a nonzero multiple of $\delta_{pt}$, whose fs is $Q(n-2J)$; $Q$ is nondecreasing. (a$'$) Average the first inequality of (a) over $u$. For a pair product, $t|_{\Lambda_u}\ne0$ iff $u_b\in\{i_b,j_b\}$ for all $b$, and then it is the point $(e_{u_b})_b$, of codimension $n-2J$ in $\Lambda_u$. (b) $f$ applied to the point on $\Lambda_u$; $(m-2)J\ge(m-1-\log_2m)J$ for $m\ge2$. (c) $\Lambda=\{x_{u}=1\}$ on $C$ only leaves $\delta^{(m-2)}\otimes\Psi$. $\square$

**Readings.**
- The full-support problem a W tower poses in the computational frame is *the point problem $Q$ at size $n-2J$, priced against $Q$ at the term codimensions*. Support uncertainty on $O^J$ (the brief's "absolute form") is dominated by it, by (b). So in this frame SUP$_\gamma$ for W skeletons and the AND exponent (line 05) are the same lever: SUP$_\gamma$ gives $Q(N)\ge(N/C)^{1/\gamma}$, and only that is used.
- Survival is what makes (a$'$) tight for pairs. A term missing $u_b$ hull-type vanishes on $\Lambda_u$; a hull-type term with $\mu_{t,b}$ missing units has $p_t=\prod_b(1-\mu_{t,b}/m)$. When $u_b\in S_{t,b}$ the per-block codimension is unchanged ($\pi_bA\cap\Lambda_{u,b}$ has codimension $c_{t,b}$ in $\Lambda_{u,b}$ unless $\pi_bA=\{e_{u_b}\}$), so prices drop on surviving slices only through cross-block coincidences; complete terms with $X$-twists keep $p_t=1$ and pay at least $Q(\kappa_t-J)$, since always $c_t-J\le c^{\Lambda_u}_t\le c_t$ (intersection with $J$ equations, inside a flat of codimension $J$).
- Calibrations. Pair products (W$_m$ optimal, $\chi(W_m)=\lceil m/2\rceil$, products for $W_m^{\otimes J}$): $c_t=n-2J$, so (a) certifies $|T|\ge1$ but (a$'$) certifies $(m/2)^J$, exactly the product count. Complete decompositions ($c_t=0$ for all $t$): $|T|\ge Q(n-2J)$, the Sinha–Lovitz order $(n-2J)^2/\log n$. $f_4=\frac12(s_1+s_2)$ (S39061): both terms complete, price 1. $T$-power bases: full support, no slice beyond the W blocks, so this frame is never base-uniform (consistent with S39264: only W-specific sparse support is used).

### Claim 3 (S39442; PROVED). Partial-Hadamard frames: the price counts hidden $Z$-constraints

Every Clifford is $M_1H_SM_2$ with $M_i$ monomial (Bruhat form, Maslov–Roetteler), and $M_1$ changes neither codimensions nor support sizes. So the frames that matter are $H_SDL$: $L$ a linear basis permutation, $D$ a diagonal Clifford, $H_S$ Hadamards on $S\subseteq[n]$.

For a stabilizer state $t$ let $Z_t=\{w:\pm Z^w\in G_t\}$ (its $Z$-constraint code, $\dim Z_t=c(t)$, the codimension of its support) and $e_t(S)=\dim(Z_t\cap\mathbb F_2^{S^c})$, the number of independent constraints of $t$ that avoid $S$. Let $D_B$ be the diagonal Clifford with uniform symmetric $B\in\mathbb F_2^{n\times n}$ ($S$ gates on the diagonal, CZ off it).
(a) $\mathbb E_B\,2^{c(H_SD_Bt)}=2^{e_t(S)+1}-2^{c(t)-|S|}$, and $c(H_SD_Bt)\ge e_t(S)$ always. Hence $\mathbb E_B\,Q(c(H_SD_Bt))\le2\,Q(e_t(S))$ (by $Q(c')\le Q(e)Q(c'-e)\le Q(e)2^{c'-e}$, S9040(3)).
(b) Hence for $v=\sum_{t\in T}c_tt$ some $B$ makes $H_SD_Bv$ a combination of fewer than $2F_S$ full-support $\mathbb Z_4$ phases, $F_S:=\sum_t2^{e_t(S)}$, while $|\mathrm{supp}\,H_SD_Bv|\le2^{|S|}|\pi_{S^c}(\mathrm{supp}\,v)|$. With S2303(2): $12\sqrt{2F_S\log_2(4F_S)}\ge\beta(S):=n-|S|-\log_2|\pi_{S^c}\mathrm{supp}\,v|$.
(c) For $\Phi_J$ with $s_b=|S\cap C_b|\ge1$: $\beta(S)\ge\sum_b(m-s_b-\log_2(m-s_b+1))$. $S=\emptyset$ gives Claim 2's frame ($e_t=c(t)$), one qubit per block gives the $O^J$ budget, $S=[n]$ gives S2322 ($\mathbb E<2$) with budget $\le0$ for $\Phi_J$.

*Proof.* (a) $D_B$ maps $X^uZ^w$ to $X^uZ^{w+Bu}$ up to phase; $H_S$ exchanges $X$ and $Z$ on $S$. The image is $Z$-type iff $u\subseteq S$ and $(w+Bu)_S=0$. For $u=0$ this is $w\cap S=\emptyset$: $2^{e_t(S)}$ elements, always. For $0\ne u\subseteq S$, $Bu$ is uniform on $\mathbb F_2^n$ (S2321: $B\mapsto Bu$ is a surjective linear map), so the condition has probability $2^{-|S|}$. The elements of $G_t$ with $X$-part $u$ form a coset of $Z_t$ when $u\in X_t$, the $X$-part space, and $X_t=Z_t^\perp$ (maximal isotropy, $\dim X_t+\dim Z_t=n$). So the second count is $2^{c-|S|}(2^{\dim(X_t\cap\mathbb F_2^S)}-1)$, and $\dim(X_t\cap\mathbb F_2^S)=|S|-\dim\pi_S(Z_t)=|S|-c+e_t(S)$. The number of $Z$-type elements of a stabilizer group is $2^{\text{codim of support}}$ (S2306(1)). (b) Linearity over $T$, integrality, and the support of $H_S$ applied to $\sum_y|y\rangle_{S^c}\otimes v_y$. (c) $\pi_{S^c}(E)$ has $m-s_b+1$ points. $\square$

**Readings.**
- The price in a frame is exponential in the constraints the frame cannot see; the budget loses only $|S|$. Losing a constant fraction of every block costs only a constant factor in $\beta$, so the useful frames have $|S\cap C_b|\le(1-\rho)m$.
- A single term's $X$-twist is neutralized by Hadamards on one side of its twist: for $t_\sigma=\sum_{x\in O}|x\rangle_C|\sigma x\rangle_{C'}$ ($\sigma$ a coordinate permutation; constraints $x_i+y_{\sigma(i)}$), $S\cap C'\supseteq\sigma(C\setminus S)$ gives $e=0$ on that pair at budget about $m$ instead of $2m$. Diverse twists defeat multi-block frames (Claim 4, last reading); the single-block frame of Claim 4 is immune to them.
- The random full frame of S2320/S4500 keeps no budget for $\Phi_J$: there the only usable input is the extent, and S2320(2) with $\xi(\Phi_J)\ge(4m/9)^{J-1}$ (S39060) gives $|T|\gtrsim(J\log m)^2/\log(J\log m)$, polylogarithmic (NORM-BASED).

### Claim 4 (S39443; PROVED). Single-block bound: base-uniform, twist-free, survival-discounted

Let $\Psi\ne0$ on $R$, $C$ a block of $m\ge3$ qubits, and $W_m\otimes\Psi=\sum_{t\in T}c_tt$ with every $t$ having $C$-support $P_t=\pi_C(\mathrm{supp}\,t)\subseteq O$ (apply $\Pi_C$; $|T|$ does not grow). For $u\in C$ let $\Gamma_u=\{x\in O:x_u=1\}$ (dimension $m-2$, $\Gamma_u\cap E=\{e_u\}$), $\hat c_{t,u}$ the codimension of $P_t\cap\Gamma_u$ in $\Gamma_u$, and
$$\sigma_t:=\mathbb E_{u\in C}\big[\mathbf 1[P_t\cap\Gamma_u\ne\emptyset]\;Q(\hat c_{t,u})\big]\ \le\ p_tQ(c_{t,C}),\qquad p_t=\Pr_u[P_t\cap\Gamma_u\ne\emptyset].$$
Then $\sum_{t\in T}\sigma_t\ge\frac12Q(m-2)$. Hence $|T|\ge Q(m-2)/(2\max_t\sigma_t)$, and by S2303(3) $\sum_t\sigma_t\ge(m-2)^2/(576\log_2m+O(1))$.

*Proof.* Fix $u$. Restricting $x_C$ to the flat $\Gamma_u$ maps each $t$ to $0$ or a stabilizer state $t_u$ on $\Gamma_u\times\mathbb F_2^R$ with $\pi_C(\mathrm{supp}\,t_u)=P_t\cap\Gamma_u$, and the target to $\delta_{e_u}\otimes\Psi$. Coordinatize $\Gamma_u\cong\mathbb F_2^{m-2}$ (monomial). In Claim 3 take $S=R$: the constraints of $t_u$ avoiding $R$ are those of its $\Gamma_u$-marginal, so $e_{t_u}(R)=\hat c_{t,u}$, and some $B$ gives $\sum_tQ(c(H_RD_Bt_u))\le2\sum_tQ(\hat c_{t,u})$. Now $H_RD_B(\delta_{e_u}\otimes\Psi)$ vanishes off $x=e_u$ and equals a phase times $H_RD'\Psi\ne0$ there; restrict to $y=y_0$ with $(H_RD'\Psi)(y_0)\ne0$. Each $H_RD_Bt_u$ is $Q(c(\cdot))$ full-support phases (Claim 1(a)), which restrict to full-support phases on $\Gamma_u$, spanning a multiple of $\delta_{e_u}$. So $Q(m-2)\le2\sum_{t:\,t_u\ne0}Q(\hat c_{t,u})$; average over $u$. $\hat c_{t,u}\le c_{t,C}$ since $P_t\cap\Gamma_u$ is a hyperplane section of $P_t$ inside $O$. $\square$

**Readings.**
- Tight up to the factor 2 at both ends: the pair decomposition of $W_m$ has $\sigma_t=\frac2mQ(m-2)$ and $\sum\sigma=Q(m-2)$; complete terms have $\sigma_t=1$.
- *Twists are free.* $\sigma_t$ depends only on the $C$-marginal $P_t$, so $X$-twists, Schmidt rank, and the $GL_m$ family $t_\pi$ of S38253(i) (complete on $C$, $\sigma=1$) cost nothing. This is S38333(a) without its twist loss: pairing with a fixed stabilizer bra on $R$ pays $P_t\cap\tau_t^{-1}(\Lambda)$; the averaged frame $H_RD_B$ does not.
- *Base-uniform and absolute.* Any $\Psi$; the bound does not involve $\chi(\Psi)$. It reaches the window top only through $Q$: under S2303 it caps at $m^2/\log m$ (the S38253(ii)/S37853 order), under AND$_A$ at $m^A$.
- Versus the tower slice (Claim 2): budget $m-2$ instead of $n-2J$, i.e. only a polylog factor in $Q$ since $n=O(m\log m)$ in the window, but one block's price instead of all blocks' and no cross-block cost. Diverse $X$-twists across many blocks, which defeat every multi-block partial-Hadamard frame (two blocks twisted by $K\ge12/\rho^2$ random coordinate permutations leave, for every $S$ keeping $\rho m$ qubits of each, a term with $e\ge\rho^2m/2$: hypergeometric Chernoff and a union bound over $4^m$ pairs; SKETCH-level reading, not carded), are irrelevant here.

### Claim 5 (S39444, S39445 OPEN; S39446 PROVED). The split that finishes

**SBP$_a$ (S39444), single-block price at stalls.** Constants $a\ge0$, $\delta>0$, $\epsilon\in(0,1]$, $m_0$. For all $m\ge m_0$ and $1\le j\le3\log_2m/\log_2(1+\delta)$ with $g_j=\chi(W_m^{\otimes j})<m^{2+\epsilon}$ and $\chi(W_m^{\otimes(j+1)})<(1+\delta)g_j$: some optimal decomposition $T$ of $W_m^{\otimes(j+1)}$ and some block $C_b$ have, after $\Pi_{C_b}$, $\frac1{|T|}\sum_t\sigma_{t,b}\le m^a$.
**AND$_A$ (S39445).** $Q(N)\ge c_0N^A$ for all $N\ge N_0$.
**Reduction (S39446).** SBP$_a$ and AND$_A$ with $A>2+a+\epsilon$ imply TG$'$ (S38190) with the same $\delta,\epsilon$ and some $m_0'$, hence S0023 (S38191). With $\Psi$ arbitrary in place of $W_m^{\otimes j}$ (SBP$_a$ at every base below the cap), the same proof gives UTG (S39261); at $T$-power bases this is goal strength directly (S39264).

*Proof.* If $g_j\ge m^{2+\epsilon}$, a unit bra gives $\chi(W_m^{\otimes(j+1)})\ge g_j$. Otherwise assume a stall and take $T$, $C_b$ from SBP$_a$, $K=|T|$. Claim 4 with $C=C_b$, $\Psi=W_m^{\otimes j}$: $Km^a\ge\sum_t\sigma_{t,b}\ge\frac12Q(m-2)\ge\frac{c_0}2(m-2)^A$, so $K\ge\frac{c_0}2(m-2)^Am^{-a}>(1+\delta)m^{2+\epsilon}>K$ for large $m$. $\square$

**Restatement checks.**
1. TG$'$ ⇒ SBP$_a$ vacuously; SBP$_a$ alone does not give TG$'$ (if $Q(N)=N^{2+o(1)}$, Claim 4 certifies only $m^{2-a+o(1)}$). AND$_A$ is about $\delta_0$ alone.
2. The one-line form "mean $\sigma\le Q(m-2)/(2m^{2+\epsilon})$ at stalls" is a restatement (with Claim 4 it says $|T|\ge m^{2+\epsilon}$); it is not carded. SBP$_a$ keeps the price bound free of $Q(m-2)$.
3. Not a witness or collapse form (S38721): no map, no kernel. Not a scalar law (S39063, S39064): $\sigma_t$ is a per-term support datum.
4. Calibrations: products and pair decompositions are not stalls; complete or $Z$-twisted terms and the $t_\pi$ family pass with $\sigma=1$; $f_4$ passes. Nothing known refutes SBP$_a$.
5. If $Q(N)\le N^{A'}$ then SBP$_a$ is trivial for $a\ge A'$ and useless; the route is live only for $a<A-2-\epsilon$, i.e. mean single-block price below $Q(m)/m^{2+\epsilon}$.

**$\gamma$ needed.** SUP$_\gamma$ gives AND$_{1/\gamma}$; the route needs $\gamma<1/(2+a+\epsilon)$. At $a=0$ (bounded block price) this is the brief's $\gamma<\frac12$.

### Claim 6 (no new card; PROVED as stated). Tower-slice variant LP$_a$, kept for line 01's absolute form

This was the first split found. Claim 5 supersedes it as a target (one block instead of all, twists free, polylog loss only). Its checks carry over.

**LP$_a$ (not carded), low tower-slice price at stalls.** Constants $a\ge0$, $\delta>0$, $\epsilon\in(0,1]$, $m_0$. For all $m\ge m_0$ and $1\le j\le3\log_2m/\log_2(1+\delta)$ with $g_j=\chi(W_m^{\otimes j})<m^{2+\epsilon}$ and $\chi(W_m^{\otimes(j+1)})<(1+\delta)g_j$, some optimal decomposition $T$ of $W_m^{\otimes(j+1)}$, parity-projected, has $\frac1{|T|}\sum_{t\in T}\pi_t\le n^a$, $n=(j+1)m$, $J=j+1$.

**AND$_A$ (S39445, carded in Claim 5).** $Q(N)\ge c_0N^A$ for all $N\ge N_0$ (some $c_0>0$, $N_0$).

**Reduction (not carded; same proof as S39446).** LP$_a$ and AND$_A$ with $A>2+a+\epsilon$ imply TG$'$ (S38190) with the same $\delta,\epsilon$ and some $m_0'$, hence S0023 (S38191).

*Proof.* Let $j$ be in range. If $g_j\ge m^{2+\epsilon}$, then $\chi(W_m^{\otimes(j+1)})\ge g_j$ (a unit bra on one block, S38850(b)). Otherwise suppose $\chi(W_m^{\otimes(j+1)})<(1+\delta)g_j$ and take $T$ from LP$_a$, $K=|T|$. By Claim 2(a$'$), $Kn^a\ge\sum_t\pi_t\ge Q(n-2J)\ge c_0(\frac23n)^A$ for $m\ge6$ and $n-2J\ge N_0$. So $K\ge c_0(\frac23)^Am^{A-a}>(1+\delta)m^{2+\epsilon}>K$ for $m$ large: contradiction. $\square$

**Variant (same proof, PROVED).** If instead $Q(N)\ge c_02^{\alpha N}$ (exponential AND), it suffices that some optimal stall decomposition has mean slice price at most $c_02^{\alpha(n-2J)}/((1+\delta)m^{2+\epsilon})$. Typical terms are then harmless (codimension $\theta(n-2J)$ costs at most $2^{0.468\theta(n-2J)+O(1)}$ by S4532, below the threshold when $0.468\theta<\alpha$), but the mean is at least $\max_t\pi_t/|T|$, so the binding constraint is the *worst* term. One term with $p_t$ bounded below and $c^{\Lambda}_t\ge n-2J-O(\log m)$ voids the bound by itself.

**Restatement checks (LP$_a$).**
1. TG$'$ ⇒ LP$_a$ vacuously (no stall in the window). LP$_a$ alone does not give TG$'$: if $Q(N)=N^{2+o(1)}$, Claim 2 certifies at most $n^{2-a+o(1)}$, which lies inside the window. So LP$_a$ is not TG$'$ in disguise, and AND$_A$ (a statement about $\delta_0$ alone) is independent of the tower.
2. The one-statement form "$\sum_t\pi_t\le|T|Q(n-2J)m^{-2-\epsilon}$ at stalls" *is* a restatement: with Claim 2(a$'$) it says $|T|\ge m^{2+\epsilon}$, i.e. no stall. It is not carded. The split must keep the price bound free of $Q(n-2J)$, as LP$_a$ does.
3. LP$_a$ is not BK$^*$-type (S38721): it asks for no collapse and no witness map, only for a property of the terms of an optimal span.
4. Calibrations. Product decompositions are not stalls ($|T|=\lceil m/2\rceil g_j$), so their price $(2/m)^JQ(n-2J)$ does not test LP$_a$. Complete, $Z$-twisted terms have $\pi_t=1$ and pass. Twisting by $GL_m$ ($t_\pi$ of S38253(i), parity-projected: support correlation $\kappa\ge m-2$ between two blocks, and survival $p_t$ bounded below for generic $\pi$, since three affine conditions on $\mathbb F_2^m$ are generically consistent) gives $\pi_t\ge p_tQ(m-2-J)$, which fails LP$_a$ once $Q(m-2-J)>n^a/p_t$; so LP$_a$ asserts that stall twists are not of $t_\pi$ type. $\mathbb Z_q$-gons and code trees are products across the cut (S38724) and are not stalls.
5. If $Q(N)\le N^{A'}$, LP$_a$ holds trivially for $a\ge A'$, and then $A>2+a$ is impossible. So the route is live only when the stall's mean slice price is a power of $n$ *below* $Q(n)/n^{2+\epsilon}$: sublinear codimension on surviving slices, or survival below $n^{-2-\epsilon}$.

**The $\gamma$ needed.** SUP$_\gamma$ (support form) gives $Q(N)\ge(N/C)^{1/\gamma}$, i.e. AND$_{1/\gamma}$, and by Claim 2(b) nothing more is used in this frame. So the computational-frame route needs $\gamma<1/(2+a+\epsilon)$; at $a=0$ (stall terms of bounded price) this is the brief's $\gamma<\frac12$, and every unit of $a$ costs one unit of $1/\gamma$.

### Claim 7 (S39447; (a),(b),(d) PROVED, (c) conditional). What the refereed stall facts cannot give

(a) A term that is hull-type on $C$ ($B_t=0$) with $h\le m/2$ missing units has $\sigma_t=(1-\frac hm)\,Q(h)$ exactly: for $u\in S_t$, $P_t\cap\Gamma_u$ is the odd part of $\mathbb F_2^{S_t}$ with $x_u=1$, of dimension $m-h-2$; for $u\in M_t$ it is empty.
(b) A family in which every term is hull-type with $h=\lfloor\eta m\rfloor$ missing units in *every* block satisfies S38251(a) in every block iff $h|T|\le m\Delta$, and then also S38251(e) at that $\eta$, S39220 and S39222(a), which are first-moment consequences. At a stall ($\Delta<\delta g\le\delta|T|$) this allows every $\eta<\Delta/|T|$, so up to $\eta\approx\delta$. Twists may be $Z$-type, so S38251(c),(d), S38252 and incoherence put no further constraint on $P_t$.
(c) For such a family the mean single-block price is $(1-\eta)Q(\lfloor\eta m\rfloor)$ in every block. If $Q(N)=N^{A+o(1)}$, SBP$_a$ then holds only for $a\ge A-o(1)$, and Claim 4 certifies only $|T|\ge Q(m-2)/(2Q(\eta m))\approx\frac12\eta^{-A}$, a constant.
(d) For $m$ even, a term with $P_t=\{e_1,\mathbf 1-e_1\}$ has $p_t=1$ and every slice a point, so $\sigma_t=Q(m-2)$: one such term satisfies Claim 4 by itself. S38251(e) allows up to $17\Delta/\eta$ terms that are not near-full, so the stall facts do not exclude it. SBP$_a$ forces at most $|T|m^a/Q(m-2)$ terms of this kind.

**Meaning.** A proof of SBP$_a$ must show, for one block, an *exponential-moment* (in the polynomial-$Q$ regime, a $Q$-moment) bound on hull-type missing units, and a near-absence of spread small-support terms. Refereed stall facts are first-moment bounds on missing units (S38251(a)) and lower bounds on entanglement; they give neither. In the exponential-$Q$ regime (c) is harmless ($Q(\eta m)\ll Q(m-2)$ for small $\eta$), and only (d), the worst incomplete term, remains.





## 2 Obstruction

**The exact phase-sum problem a stall poses.** After the parity projection and the averaged single-block frame (Claim 4), an optimal stall decomposition of $W_m^{\otimes(j+1)}$ becomes, for each unit $u$ of a chosen block, a decomposition of the point indicator $\delta_{e_u}$ on $\Gamma_u\cong\mathbb F_2^{m-2}$ into full-support $\mathbb Z_4$ phases, at total cost $\le2\sum_t\sigma_t$, where $\sigma_t$ is the survival-weighted $Q$-price of the term's block marginal. Nothing else of the skeleton survives the conversion: twists, entanglement, incoherence and the other blocks are spent by the frame. In the computational tower frame (Claim 2) the problem is again the point, at size $n-2J$, priced by full codimension including $X$-twists. So:

- *For line 04:* in both frames the full-support problem is AND (the point indicator). Support uncertainty on W skeletons is dominated by AND (Claim 2(b)), and every W-specific input lives in the *price* of the terms, not in the phase sums.
- *For line 03:* a structured elimination on the converted sums is an elimination for decompositions of $\delta_0$; the structure available there is only that the sum came from few cheap terms.
- *For line 05:* AND$_A$ with $A>2+a+\epsilon$ is exactly what is needed, where $m^a$ bounds the stall's mean block price.

**Smallest open statement that would finish (restatement-checked in Claim 5).**
$$\text{SBP}_a\ \text{(S39444)}\ \wedge\ \text{AND}_A\ \text{(S39445)},\qquad A>2+a+\epsilon\quad\Longrightarrow\quad\text{TG}'\ \Rightarrow\ \text{S0023}\quad\text{(S39446)}.$$
- The two halves cannot be merged into one price bound relative to $Q(m-2)$ without becoming TG$'$ itself (check 2).
- Regimes. If $Q(N)=N^{A+o(1)}$ with $A>2$, SBP$_a$ needs mean block price $\le m^{A-2-\epsilon}$: sublinear hull-type missing units in a $Q$-moment, which first-moment stall facts do not give (Claim 7(c)). If $Q$ is exponential, AND$_A$ holds for every $A$ and SBP$_a$ is needed only for some fixed $a$; then the only enemy is a few spread small-support terms (Claim 7(d)): at most $|T|m^a/Q(m-2)$ of them, i.e. none for large $m$.
- What is open on each side. SBP$_a$: no refereed fact bounds a $Q$-moment (or the worst term) of block codimension at a stall. AND$_A$: the best is $A=2-o(1)$ (S2303(3)); upper bound $Q(N)\le7^{\lceil N/6\rceil}$ (S4532).
- Exponent: $\gamma<1/(2+a+\epsilon)$ in SUP$_\gamma$ form. The brief's "$\gamma<\frac12$" is the case $a=0$, bounded block price, which is the strongest structural demand on the stall.

## Hand-back

Line 02, round 60. No exponent moved. TG$'$ and S0023 are not proved.
1. **Exact price (S39440, PROVED).** A stabilizer state whose support has codimension $c$ has full-support rank exactly $Q(c)=\mathrm{fs}(|0^c\rangle)$. So $K_{\rm eff}/K=\mathbb E_tQ(c_t)$. A W-tower term's codimension is its per-block hull-type missing units (S39220) plus its cross-block $X$-twist rank ($\le$ entanglement). $Z$-twists are free. The ratio is exponential in both if $Q$ is, and polynomial only if $Q$ is.
2. **Tower slice (S39441, PROVED).** $\sum_t\pi_t\ge Q(n-2J)$, with survival-weighted prices. It is exact for pair products (gives $(m/2)^J$) and for complete terms (Sinha–Lovitz order). Support uncertainty on $O^J$ is dominated by the AND problem $Q(n-2J)$.
3. **Partial-Hadamard frames (S39442, PROVED).** $\mathbb E_B2^{c(H_SD_Bt)}=2^{e+1}-2^{c-|S|}$ and $\mathbb E\,Q\le2Q(e)$, where $e$ counts the $Z$-constraints avoiding $S$. This interpolates between the computational frame and S2322. The random full frame keeps only the extent, which gives a polylog bound (NORM-BASED).
4. **Single-block bound (S39443, PROVED; main result).** For every $\Psi$ and every decomposition of $W_m\otimes\Psi$: $\sum_t\sigma_t\ge\frac12Q(m-2)$, where $\sigma_t$ is the survival-weighted $Q$-price of the term's W-block marginal. It is base-uniform and twist-free, and exact up to a factor 2 at both ends. After conversion, nothing of the skeleton survives except the prices: the phase-sum problem is the point indicator on $m-2$ bits.
5. **Split (S39444 SBP$_a$ and S39445 AND$_A$ OPEN; reduction S39446 PROVED).** Mean single-block price $\le m^a$ at stalls, together with $Q(N)\ge cN^A$ for some $A>2+a+\epsilon$, gives TG$'$ and hence S0023. At every base below the cap the same gives UTG. Required $\gamma$: $\gamma<1/(2+a+\epsilon)$. The merged one-line form is a restatement of TG$'$ and is not carded.
6. **Barrier (S39447, PROVED except (c), which is conditional on $Q$ being polynomial).** The refereed stall facts are first moments of missing units and lower bounds on entanglement. They allow linear hull-type missing units in every block, which gives only a constant if $Q$ is polynomial. They also allow spread small-support terms, each with price $Q(m-2)$. So SBP$_a$ needs a $Q$-moment bound on block codimension, plus the absence of such terms.
7. **For the other lines.** Line 04: in both frames the conversion is the AND problem, and W-specific content lives only in the term prices. Line 05: AND$_A$ is exactly the needed input. Line 01: the tower-slice variant LP$_a$ (Claim 6) is not carded.
8. **Caveats.** The novelty of S39442 and S39443 was checked only against round 51 file 23, §0–§2. The canonical AND card may be line 05's; merge S39445 if so. No ledger edits.
