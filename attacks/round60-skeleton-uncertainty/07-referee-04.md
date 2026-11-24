# Referee 07 on line 04 (embedding adversary)

Status: DONE (2026-11-23). Every PROVED claim of line 04 re-derived. S39520, S39521, S39523 and S39525 Correct; S39522 Correct with fixes; the open cards' restatement checks are right with fixes: SC is false for $J\le2$, contains AND beyond quadratic, and is never witnessed by products. One new PROVED card, S39630 (summed slice inequality). The recommendation to drop direction 1 is endorsed and agrees with line 01.

Ids: S39630–S39659. Cards (if any) in `cards-07/`.

## 0 Inputs read

- `00-brief.md` (all); line 04's report `04-embedding-adversary.md` (all); all seven cards in `cards-04/` (S39520–S39526); line 01's report `01-formulation.md` (all).
- Ledger cards read in full: S2300, S2301, S2303, S4483, S4484, S38018, S38250, S38251, S38253, S38333, S39220, `ledger/TEMPLATE.md`. INDEX rows: S0001–S0031, S2283–S2441, S4452–S4491 (S4485 row), S37974–S39268.
- Not read: `writeup/dicke-proxy/`, `attacks/dicke-program/` (forbidden), S4532 and S38330 (rows only; their uses here are remarks).

Notation as in line 04: $a(N)=\mathrm{fs}(|0^N\rangle)$ ($\mathbb Z_4$ phases, S2303(3)), $O\subseteq\mathbb F_2^m$ the odd strings, $E^J$ the slice domain of S39520, $F_J(m)$ as in S39522, $\Sigma_q=\bigotimes_b\langle1|_{q_b}$ for $q=(q_b)\in\prod_bC_b$.

Independent re-derivations are written out below only where they differ from line 04's text or where a step was not written there.

<!-- INPUTS-END -->

## 1 Verdicts per card

### 1.1 S39520 (slice lemma): **Correct** (two cosmetic fixes)

Re-derivation.
- *Which bras.* $\Sigma=\bigotimes_b\langle1|_{q_b}\otimes\langle f|_R$: one computational bra $\langle1|$ on one qubit of each block, and one stabilizer bra on $R$. Each factor is a stabilizer bra, so $\Sigma$ maps stabilizer states to stabilizer states or $0$.
- *Image.* $\langle1|_qW_m=\langle1|_q\sum_i|e_i\rangle=|0^{m-1}\rangle$ (only $e_q$ has bit $q$ set). So $\Sigma(W_m^{\otimes J}\otimes\Psi)=\langle f|\Psi\rangle|0^{J(m-1)}\rangle$, with a factor $m^{-J/2}$ if $W_m$ is normalized (fix 1, cosmetic). $\langle f|\Psi\rangle\ne0$ for some stabilizer $f$ because computational basis bras are stabilizer bras and $\Psi\ne0$.
- *Why $E^J$.* A term with odd $C_b$-support has, after fixing $x_{q_b}=1$, even weight on $C_b\setminus\{q_b\}$. So $\mathrm{supp}\,\Sigma t\subseteq E^J$, a linear space of dimension $J(m-2)$ containing $0$, and the image $|0^{J(m-1)}\rangle$ is $\delta_0$ on $E^J$. Supports of stabilizer states are flats, so $\mathrm{supp}\,\Sigma t$ is a flat of $E^J$; $c'_t$ is well defined.
- *Parity projection is legitimate.* $\Pi_b=\frac12(I-Z^{\otimes C_b})$ fixes $W_m$ (weight 1 is odd). For a stabilizer state $t$ and Pauli $P=Z^{\otimes C_b}$: $\Pi_bt=t$ if $-P\in G_t$, $0$ if $P\in G_t$, and $\frac1{\sqrt2}\times$ a stabilizer state otherwise. The $\Pi_b$ commute. So $\prod_b\Pi_b$ maps a decomposition with $|T|$ terms to one with at most $|T|$ terms, all with odd $C_b$-support. (Equivalently: restrict every function to $O^J$; restriction of a stabilizer function to a flat is a stabilizer function or $0$.)
- *The inequality.* A stabilizer function on $E^J$ with support a flat $A$ of codimension $c$ is $\kappa\,\mathbf 1_A\cdot i^{\ell+2q}$. Extend the phase to $E^J$ through an affine retraction onto $A$; write $\mathbf 1_A=\delta_0\circ L$ with $L:E^J\to\mathbb F_2^c$ affine and onto. The class of $\mathbb Z_4$-quadratic phases $i^{\mu\cdot x+2q(x)}$ is closed under affine substitution (integer lift of $y_1\oplus\dots\oplus y_k$ is $\sum y_i-2\sum_{i<j}y_iy_j$ mod 4) and under products. So $\Sigma t$ is a combination of $a(c'_t)$ phases on $E^J$, and summing over $t$ with the coefficients $c_t/\langle f|\Psi\rangle$ (complex coefficients are allowed in $\mathrm{fs}$, S2303(2)) gives $\delta_0$ on $E^J\cong\mathbb F_2^{J(m-2)}$. Hence $a(J(m-2))\le\sum_{t:\Sigma t\ne0}a(c'_t)$. Checked.
- *$c'_t\le c_t$ at $R=\emptyset$.* $O^J\cap\{x_{q_b}=1\ \forall b\}$ has dimension $J(m-2)$; a flat $A\subseteq O^J$ of codimension $c$ meets it, if at all, in dimension $\ge J(m-1)-c-J$, i.e. codimension $\le c$ in the slice. Checked.

Remarks of the card.
- "$R\ne\emptyset$ adds at most $r_t$": the support of $\langle f|_Rt$ is the preimage under the affine twist map $\tau$ (rank $r_t$) of a subset of an $r_t$-dimensional flat, and it is a flat, so codimension $\le r_t$ in $P_t$. Checked (SKETCH-level, as written).
- "Near-fullness survives": for one block, $q\in S_t$, $P_t=(\mathbb F_2^S\oplus B_t)\cap O$ (S39220(a)) slices to $(\mathbb F_2^{S\setminus q}\oplus B_t)\cap E$ of codimension $|M_t|-\dim B_t$ in $E$. Correct for $|S_t|\ge2$. For $J\ge2$ this is only the per-block part of $c'_t$; the cross-block part is added on top and is not controlled (fix 2: say so; report §1.1 last bullet "complete terms slice to full phases" holds only for terms with support all of $O^J$, not for terms complete on each block separately).

### 1.2 S39521 (point reduction): **Correct**; duplicate of line 01's S39401

- $\Pr[v\in L]=\frac{2^{n-c}-1}{2^n-1}<2^{-c}$ for $c\ge1$ (and $S=1$ needs no $L$). Expected number of other support points in $x_0+L$ is $<(S-1)2^{-c}<1$ since $S\le2^c$. Restriction to $x_0+L\cong\mathbb F_2^{n-c}$ keeps the class (closure above). Checked. The consequences (forms agree up to $+1$; support-only SUP on $O^J$ is QUP, since $O^J$ is just an affine space of dimension $J(m-1)$ and $\delta_0$ has support $1\le m^J$) are correct.
- Line 01's S39401 proves the same statement for arbitrary affine domains, with $A\le U\le A+1$, and adds that effective counts do not grow under restriction. **Adopt one card, not both**: S39401 is the more general; S39521 can be dropped or cited as its AND corollary.

### 1.3 S39522 (creation sandwich): **Correct with fixes** (definition; labels)

*Is $F_J$ well defined?* Yes, once "$\mathbb Z_4$-quadratic phase on the affine space $O^J$" is fixed. Two natural definitions: (i) restrictions to $O^J$ of $\mathbb Z_4$-quadratic phases on $\mathbb F_2^{mJ}$; (ii) pullbacks $i^{a\circ\phi^{-1}}$ along an affine bijection $\phi:\mathbb F_2^{J(m-1)}\to O^J$. They coincide and (ii) is independent of $\phi$, by closure of the class under affine substitution (a phase on $O^J$ extends to $\mathbb F_2^{mJ}$ through an affine retraction). The restricted target is nonzero and characters span all functions on $O^J$, so $F_J(m)<\infty$; scaling of $W$ is irrelevant. The card should state definition (i) (fix 3).

Re-derivation of the display.
- $\chi\le F_J$: a phase on $O^J$, extended by $0$, is $\sum_{x\in O^J}i^{\ell(x)+2q(x)}|x\rangle$, a stabilizer state (Dehaene–De Moor form; $i^{\mu\cdot x}$ with $\mu\in\mathbb Z_4^n$ and $i^{\oplus}$ differ by a quadratic). $W_m^{\otimes J}$ vanishes off $O^J$. Checked.
- $a(J(m-2))\le F_J$: S39520 with $R=\emptyset$ and full phases on $O^J$ as terms ($c_t=0\Rightarrow c'_t=0$, and every such slice is nonzero). Checked.
- $F_J\le\chi\,a(J(m-1))$: parity-project an optimal decomposition ($\chi$ terms), price each term on $O^J\cong\mathbb F_2^{J(m-1)}$ by the S4483 argument with $a$ in place of $Q$ (the argument only uses a decomposition of $\delta_0$, an affine pullback and a phase extension), and use monotonicity of $a$ (restriction to $x_N=0$). Checked.
- $a(J(m-1))\le a(J)a(J(m-2))\le2^Ja(J(m-2))$: tensor products of phases on disjoint variables; $a(1)=2$ ($\delta_0=\frac12(1+(-1)^x)$, and one phase has full support). Checked.

Readings.
- $\max\{1,\chi/a\}\le\rho_J\le2^J\chi$, "$\rho_J\ge g\Rightarrow\chi\ge2^{-J}g$", the $e>4$ disjunction, and the embedding loss "$F_J\ge cm^e\Rightarrow a(N)\ge c'N^{e-J}$" (from $2^J\lceil m/2\rceil^J\le(m+1)^J$ and monotonicity of $a$) are all correct.
- $W_m=(I+\sum_{i<m}X_iX_m)|0^{m-1}1\rangle$: correct. "Unique function on $O^J$ all of whose $m^J$ slices are $\delta_0$": correct, because every odd string is nonzero, so every point of $O^J$ lies in some slice $\{x_{q_b}=1\ \forall b\}$, and the slice values fix $g$. (With slices $\lambda_q\delta_0$ one gets exactly the weighted tensors $\sum_q\lambda_q\bigotimes_be_{q_b}$.)
- Labels: "That simultaneity is the property ... and $\rho_J$ is its whole value" and "This is S4484's direct-sum barrier on the tower" are readings, not theorems; the report labels the readings block PROVED (fix 4: label them interpretive).
- Sharper middle bound (not needed): pricing termwise at the true codimension, a product decomposition with pair factors has $c_t=J(m-2)$ in $O^J$, so $F_J\le\lfloor m/2\rfloor^Ja(J(m-2))$ for $m$ even; the factor $2^J$ is only needed for full-codimension terms.

Small exact values (PROVED here, used in §1.7). On $O\cong\mathbb F_2^{m-1}$ (drop the last bit), $W_m|_O=\mathbf 1[|y|\le1]$. For $m-1\in\{2,3\}$, $\mathbf 1[|y|\le1]=\frac12(1+(-1)^{\sigma_2(y)})$ with $\sigma_2=\sum_{i<j}y_iy_j$ (check: $\binom{|y|}2$ is even iff $|y|\le1$ when $|y|\le3$). So $F_1(3)=F_1(4)=2=a(1)=a(2)$ and $\rho_1(3)=\rho_1(4)=1$.

### 1.4 S39523 (cluster lemma): **Correct**; barrier reading correct and in fact stronger

Re-derivation.
- $t\in\mathcal C$ and $ht=t$ for all $h\in H$ give $H\le G_t$; $|H|=2^n/D$, $|G_t|=2^n$, index $D$. Checked.
- $\mathrm{supp}\,t=x_0+X(G_t)$, so the direction of $P_t=\pi_C(\mathrm{supp}\,t)$ is $\pi_CX(G_t)$. For $j,k\in S_{t_0}$, $e_j+e_k$ is a difference of two points of $P_{t_0}$, so $E_S\le U:=\pi_CX(G_{t_0})$. With $V=\pi_CX(H)$: $[U:V]\le[G_{t_0}:H]=D$ (image of a subgroup under a surjective homomorphism), hence $[E_S:V\cap E_S]\le D$. Checked.
- All $e_j$, $j\in S$, lie in one coset of $E_S$, which splits into at most $D<|S|$ cosets of $V\cap E_S$: two collide, $e_j+e_k\in V$, so $h=\omega Z^uX^{e_j+e_k}\otimes h_R\in H$. Checked.
- $\langle e_k|_CZ^uX^{e_j+e_k}=(-1)^{u_k}\langle e_j|_C$, so $t_{e_k}=\langle e_k|_Cht=\omega(-1)^{u_k}h_Rt_{e_j}$; both slices are nonzero since $e_j,e_k\in P_t$. S38251(d) with $Q=h_R$ (valid for every decomposition of $W_m\otimes\Psi$, $m\ge3$) bounds these terms by $5\Delta$. Checked. The "in particular" clause: a complete term in $\mathcal C$ is a valid $t_0$ when $D<m$, and every complete term contains the pair $j,k$. Checked.

Barrier reading (SKETCH in the card; I confirm it and sharpen it, PROVED as arithmetic). Even inside codes of dimension $D<m$ the lemma excludes only clusters of more than $5\Delta$ terms sharing the pair. At a stall $\Delta<\delta K$, while S2301(3) uses clusters of size $r=\lceil\sqrt{K/(2\log_2(2K))}\rceil$, which is $<5\delta K$ once $K\ge C\delta^{-2}$. So the lemma excludes no Sinha–Lovitz cluster of the size actually used, in a code of any dimension. The factor 2 in $b_t=D+2b_{t-r}$ comes from $\mathbb E_g\|Q_gv\|^2=\frac12\|(I-P)v\|^2$ in S2301(1) and is independent of $D$. Reading correct.

### 1.5 Report §1.5 (adversaries): **Correct with fixes**; the $t_\pi$ bullet has a **Gap**

- Bullet 1 (full-phase adversary): correct. With $N=J(m-2)$ and $m\ge3$, $J(m-1-\log_2m)<N$, so $s\le(N/c)^2$ and S39520 gives $a(N)\le s$. Fix: "strictly harder to build than a quadratic AND decomposition" should read "at least as hard": the converse (a quadratic AND decomposition gives a Sinha–Lovitz-tight skeleton sum) fails through the sandwich only by the factor $\chi\le\lceil m/2\rceil^J$, and "strictly" is exactly Question EMB.
- Bullet 2 (stabilizer-term adversary): $K\ge a(J(m-2))/L$ is correct. "A tight adversary needs both a quadratic AND decomposition and $L=O(1)$" is not what follows: with $K=O(N^2)$ the inequality only forces $L\ge a(N)/K$, which is vacuous while $a(N)=\Theta(N^2/\log N)$ is possible. Correct reading: an adversary with $K=O(N^2)$ terms *and* $L=m^{o(1)}$ certifies $a(N)\le N^{2+o(1)}$; products ($K=\lceil m/2\rceil^J$, $L=a(N)$) are tight for any count-only uncertainty and certify nothing, which is S39403(a) of line 01.
- Bullet 3 ($t_\pi$, SKETCH): correct for $R=\emptyset$ with $C$, $R'$ two tower blocks (the parity-projected graph has codimension about $m$ in $O^2$ and slices at codimension about $m-1$). **Gap** in the relative setting: S39520 lets one choose $f$ on $R$, and $\langle+^{R'}0|_R\,t_\pi=2^{-m/2}\sum_x|x\rangle_C$ is a full phase on $C$, so $t_\pi$ then slices at cost 1. The slice cost of a twisted term is $f$-dependent; the sentence "its slice cost is $a(\Theta(m))$" must name $f$ or be restricted to $R=\emptyset$.
- Report §1.4 header "not exponent-preserving": not proved. Proved is "loses at most one exponent per block; no smaller loss known". Whether it is exponent-preserving is EMB.

### 1.6 S39525 (SC ⇒ S0023): **Correct**

- From S39524: $a(J(m-2))\le\sum_{t\in T'}a(c'_t)\le|T|\max_ta(c'_t)\le|T|\,m^{-(2+\epsilon)}a(J(m-2))$, so $\chi=|T|\ge m^{2+\epsilon}$ for $m\ge m_0$. ($T'$ is nonempty since the slices sum to $\delta_0\ne0$.)
- Height lemma S38018: hypotheses are $\epsilon>0$, $0\le\eta<\frac\epsilon2$, $1\le J(m)\le m^\eta$ and $\chi(W_m^{\otimes J(m)})\ge m^{2+\epsilon}$ for large $m$. With $J$ constant take any $\eta\in(0,\frac\epsilon2)$; $J\le m^\eta$ for $m\ge J^{1/\eta}$. Its proof then gives $\chi(D^n_J)\ge(4n)^{2+\epsilon'}$ with $\epsilon'=\frac12(\frac{2+\epsilon}{1+\eta}-2)$, arbitrarily close to $\frac\epsilon2$. Bookkeeping checked. (At constant $J$ one even gets S0622 at layer $J$ directly, since $\chi(D^n_J)\ge\chi(W_{\lfloor n/J\rfloor}^{\otimes J})$; not needed.)
- Frontmatter: `assumes: [S39524]`, `concludes: [S0023]`, S38018 in `uses`: correct.

### 1.7 S39524 (SC), restatement check: **Correct with fixes**; not the smallest statement of the slice route

Answers to the three questions.
1. *False at $J=1$?* Yes, PROVED: S39525's argument at $J=1$ would give $\chi(W_m)\ge m^{2+\epsilon}$ against $\lceil m/2\rceil$. **It is also false at $J=2$**: $\chi(W_m^{\otimes2})\le\lceil m/2\rceil^2<m^{2+\epsilon}$. The Statement's "$J\ge2$" is harmless (the conjecture is existential in $J$) but item 3 of the card should read "false for $J\le2$; only $J\ge3$ can witness it" (fix 5). Line 01 found the same threshold for CMP$_{\rm abs}$ (S39403(b)).
2. *Contains superquadratic AND?* Yes, PROVED: $T'\ne\emptyset$ and $a(c'_t)\ge1$, so $a(J(m-2))\ge m^{2+\epsilon}$; by monotonicity $a(N)\ge(N/J)^{2+\epsilon}$ for large $N$ (take $m-2=\lfloor N/J\rfloor$). So SC ⇒ QUP$_{1/(2+\epsilon)}$ (line 01's S39404). More generally (PROVED, one line): every single-slice certificate is $|T|\ge a(J(m-2))/\max_{t\in T'_q}a(c'_{t,q})\le a(J(m-2))$, so **the single-slice route never proves more than $\chi\ge a(J(m-2))$**, whatever hypothesis is put on the decomposition.
3. *Is the rest of the check right?* Items 4–6 are right. Item 2 ("not implied by the goal") is right but incomplete: SC is also never *witnessed by a product decomposition* (the term through $(e_{q_b})_b$ slices to a point, ratio 1, for every $q$). So SC needs optimal decompositions of $W_m^{\otimes J}$, $J\ge3$, in which no term meeting the chosen slice is close to a point there. In the world where product decompositions are optimal (the product law, which already gives the goal), SC may well be false.

Why SC is not "the smallest precise open statement" of the slice route. Summing S39520 over all $m^J$ choices of $q$ (S39630, PROVED, card in `cards-07/`):
$$\sum_{t\in T}\Lambda_t\ \ge\ m^J\,a(J(m-2)),\qquad\Lambda_t:=\sum_{q:\ \Sigma_qt\ne0}a(c'_{t,q}),\qquad\text{so}\quad|T|\ge\frac{m^J\,a(J(m-2))}{\max_t\Lambda_t}.$$
- Products (pair factors, $m$ even): $\Lambda_t=2^Ja(J(m-2))$, so the bound is $(m/2)^J=|T|$: **tight, with no AND input**.
- Terms with support all of $O^J$: $\Lambda_t=m^J$, the bound is $a(J(m-2))$, which is S39520.
- So the summed slice route interpolates between a covering count (narrow terms) and the AND bound (wide terms), and is not contained in AND beyond quadratic: the corresponding sufficient condition "$\max_t\Lambda_t\le m^{J-2-\epsilon}a(J(m-2))$ for some optimal $T$" is witnessed by products at $J\ge3$, $\epsilon<1$, $m$ large, whatever $a$ is, whenever products are optimal ($2^J\le m^{J-2-\epsilon}$). Its narrow half is slice-multiplicity counting, the NS family (S37976/S37977): tower-rank content, not uncertainty. This changes the strategic reading only slightly (§2), but SC should not be adopted as *the* obstruction of the route.

### 1.8 S39526 (EMB), restatement check: **Correct with one fix**

- Dichotomy re-derived. Yes-branch: $F_J\le m^{o(1)}a$ with $F_J\ge a$ makes class SUP and AND exponent-equivalent at each fixed height; with $F_J\ge\chi\ge m^{J-o(1)}$ (product law) it gives $a(N)\ge N^{J-o(1)}$. No-branch: $\rho_J\ge m^\eta$ gives only $\chi\ge2^{-J}m^\eta$ ($\rho_J\le2^J\chi$). "Sufficient for no": if $a(N_i)\le N_i^A$, take $m_i-2=\lfloor N_i/J\rfloor$; then $\rho_J(m_i)\ge\chi/a\ge J^{-A}m_i^{\eta}$. All checked.
- "Neither answer finishes": right. Yes reduces the route to the AND exponent, and AND beyond quadratic alone moves only the bottom of the window (line 01 §1.5, SKETCH); No gives a polynomial tower bound of unspecified exponent $\eta\le J$.
- Not a restatement of SC: right (SC is about one decomposition's slices, EMB about $F_J$).
- Fix 6: the "small evidence" compares $\mathrm{fs}(D^4_1)$ on the full cube with $Q(4)$, which is not the creation ratio. On the odd domain the exact values are $\rho_1(3)=\rho_1(4)=1$ (§1.3), which is the evidence the card wants.

<!-- VERDICTS-END -->

## 2 Strategic verdict

**Recommendation "drop direction 1 as an independent route": endorsed**, with one qualification.

What is proved (PROVED, from the cards checked above):
- Support-only skeleton uncertainty is the AND bound (S39521 = S39401).
- Phase-count skeleton uncertainty on the W tower is sandwiched, $\max\{\chi,a\}\le F_J\le2^J\chi a$ (S39522). Any excess over AND certifies tower rank, and conversely tower rank alone gives it.
- The single-slice route certifies at most $a(J(m-2))$ (§1.7(2)), so SC, and every statement of that route, contains AND beyond quadratic.

What is interpretive (SKETCH): "direction 1 has no lever independent of direction 2 and of tower growth". I agree. The only additional lever I found is S39630's: summing over all unit slices adds a covering count that needs no AND input and is tight on products. But that lever is slice-multiplicity counting, which is the NS mechanism (S37976/S37977) of round 57, i.e. tower-rank content, not an uncertainty principle. It does not give direction 1 an independent exponent lever; it does show that SC is one corner of the slice route (wide terms plus AND), not its smallest finishing statement.

The qualification (SKETCH): at a stall the two corners are separated by one quantity, the **cross-block support codimension** of the terms. Low codimension needs AND beyond quadratic (SC, line 01's CMP). High codimension, if it also makes terms meet few slices, is counted without AND (S39630). Neither corner is known at stalls, and the middle (codimension $\Theta(\log m)$) is covered by neither in general. This is line 02's question, and it is where the effort on direction 1 should go if any remains, phrased as a dichotomy rather than as SC.

**Comparison with line 01** (`01-formulation.md`): **they agree; no conflict.**
- Both prove the point reduction (S39401 = S39521, same random-restriction proof; keep S39401).
- Both conclude that direction 1 does not separate from direction 2. Line 01: SUP = QUP ∧ CMP, and CMP$_{\rm stall}$ is TG$'$ modulo QUP (S38721). Line 04: class SUP = AND × tower rank (S39522), and SC = AND beyond quadratic ∧ slice concentration.
- Their W-specific halves differ in form but not in substance. CMP prices a term at $2^{\rm codim}$ and sums over terms on a domain of deficit $\ge m$; SC prices at $a(\mathrm{codim})$ and takes the maximum on one unit slice. Neither implies the other as stated. SC is more permissive about codimension when $a$ grows fast (line 01 §1.11 notes the same relaxation, SKETCH). Both ask for *cheap* terms, i.e. both sit in the wide corner.
- Both find the height threshold $J\ge3$ (S39403(b) for CMP; §1.7(1) here for SC).
- Line 01's guidance to lines 03/04, "a skeleton principle that beats AND must use the identity on many flats at once", is exactly what line 04 did not do and what S39630 does. The result confirms line 01's verdict: the many-flats lever is covering (tower rank), not uncertainty.

For the coordinator: one AND card (line 01's S39404, merged with line 05's), one point-reduction card (S39401), and S39522 and S39520 from line 04 (both sound, with the fixes in §3). SC (S39524), S39525 and EMB (S39526) can be adopted as stated; the caveats belong in their History.

<!-- STRATEGY-END -->

## 3 Fixes

None changes a Statement except as noted; the cards are not yet in the ledger, so the coordinator can apply them to Descriptions before the first build.

1. S39520, first identity: $W_m$ unnormalized, or a factor $m^{-J/2}$.
2. S39520 remark "near-fullness survives" and report §1.1 last bullet: the S39220 codimension $|M_t|-\dim B_t$ is the per-block part only (and needs $|S_t|\ge2$); for $J\ge2$ the cross-block part adds to $c'_t$. "Complete terms slice to full phases" holds for terms with support all of $O^J$, not for terms complete on each block separately.
3. S39522: define "$\mathbb Z_4$-quadratic phase on $O^J$" as the restriction of one on $\mathbb F_2^{mJ}$ (equivalently, a pullback along any affine bijection $\mathbb F_2^{J(m-1)}\to O^J$); then $F_J$ is well defined and finite.
4. S39522 Readings and report §1.3: "this simultaneity ... is its whole value" and "S4484's barrier on the tower" are interpretive; the PROVED label covers the inequalities only.
5. S39524 item 3: "false for $J\le2$" ($\chi(W_m^{\otimes2})\le\lceil m/2\rceil^2$). Add to its check: never witnessed by a product decomposition; the single-slice route is capped at $a(J(m-2))$; add S39630 to `related`. The Statement's "$J\ge2$" may stay (existential in $J$).
6. S39526 small evidence: replace "$\mathrm{fs}(D^4_1)=4=Q(4)$" by the exact odd-domain values $F_1(3)=F_1(4)=2$, $\rho_1(3)=\rho_1(4)=1$ (§1.3).
7. Report §1.4 first bullet: "not exponent-preserving" → "not known to be exponent-preserving (Question EMB)".
8. Report §1.5: bullet 1 "strictly harder" → "at least as hard"; bullet 2 as rewritten in §1.5 above; bullet 3 restricted to $R=\emptyset$ or with $f$ named ($f=\langle+^{R'}0|$ makes $t_\pi$ slice at cost 1).
9. S39523 reading: add that even in codes of dimension $<m$ only clusters of more than $5\Delta$ pair-sharing terms are excluded, while Sinha–Lovitz uses clusters of size $O(\sqrt{K/\log K})<5\delta K$.
10. S39521: duplicate of line 01's S39401; adopt S39401 and drop or cite S39521.

<!-- FIXES-END -->

## Hand-back

Referee 07 on line 04 (embedding adversary). Report `attacks/round60-skeleton-uncertainty/07-referee-04.md`. Ids used: S39630; S39631–S39659 free. No ledger edits; line 04's files untouched.

Verdicts (cards in `attacks/round60-skeleton-uncertainty/cards-04/`):
- `S39520-slice-lemma-AND-is-an-exact-slice-of-every-W-tower-decomposition.md`: **Correct.** Bras, the $\delta_0$ image on $E^J$ ($J(m-2)$ bits), parity projection and $a(J(m-2))\le\sum_ta(c'_t)$ all re-derived. Cosmetic: normalization; per-block codimension remark.
- `S39521-point-reduction-support-only-uncertainty-is-the-AND-bound.md`: **Correct**, duplicate of line 01's S39401 (keep S39401).
- `S39522-creation-sandwich-full-support-rank-of-the-W-tower-between-max-and-product-of-chi-and-AND.md`: **Correct with fixes.** Both sides re-derived; $F_J$ is well defined once phases on $O^J$ are defined as restrictions; readings are interpretive. Exact small values $\rho_1(3)=\rho_1(4)=1$.
- `S39523-stall-incoherence-caps-clusters-only-in-stabilizer-codes-of-dimension-below-m.md`: **Correct**; barrier reading confirmed and sharpened (even codes of dimension $<m$ only exclude clusters above $5\Delta\gg\sqrt K$).
- Report §1.5 adversaries: **Correct with fixes** ("strictly harder" → "at least as hard"; bullet 2 restated). The $t_\pi$ calibration has a **Gap**: its slice cost depends on the bra $f$ on $R$.
- `S39525-SC-implies-goal.md`: **Correct**; S38018 bookkeeping checked.
- `S39524-Conj-SC-slice-concentration-of-an-optimal-W-tower-decomposition.md` (OPEN): restatement check **correct with fixes**. False at $J=1$ *and* $J=2$. Contains AND beyond quadratic (every single-slice certificate is at most $a(J(m-2))$). Never witnessed by products, so it is one corner of the slice route, not its smallest statement.
- `S39526-Q-EMB-is-the-creation-ratio-of-the-W-tower-subpolynomial.md` (OPEN): dichotomy right, neither answer finishes; replace its small evidence.

New card (PROVED), `attacks/round60-skeleton-uncertainty/cards-07/S39630-summed-slice-inequality-all-unit-slices-of-a-W-tower-decomposition-give-sum-of-slice-costs-at-least-m-to-J-times-AND-tight-on-products.md`: summing S39520 over all $m^J$ unit slices gives $|T|\ge m^Ja/\max_t\Lambda_t$. This is tight on products with no AND input and equals S39520 on full-support terms. Its extra lever is slice-multiplicity covering (NS-type tower content), not uncertainty.

Strategic: **endorse "drop direction 1 as an independent route."** Line 01 agrees independently, with no conflict: SUP = QUP ∧ CMP there, and AND × tower rank here. Both W-specific halves ask for cheap terms. At stalls the remaining question is line 02's cross-block codimension, best posed as a wide/narrow dichotomy. Ten fixes are listed in §3.

<!-- HANDBACK-END -->
