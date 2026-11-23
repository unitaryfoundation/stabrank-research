# Referee 07 of round 59: line 01 (linear merge law)

Status: DONE. Verdicts:
- **Correct:** S38600, S38603, S38605, S38606, S38607, S38608 (strengthened: the optimal span of $T^{\otimes2}$ is unique), S38609, S38611, S38612 (front matter), S38614.
- **Correct with fixes (Description):** S38601, S38602, S38610, S38613.
- **S38604: Statement (iv) false in a degenerate case** (unquantified $\delta'$; fails for $\delta'\le0$ and for $V=\{0\}$). Superseded by **S38820**; no downstream use is affected.
- No card Wrong, no Gap.
- **Line 04's remark applies verbatim at the PG scale.** BK$^*_\theta$ and SK$_\theta$ are PG$_\theta$ at every PG-stall step plus a high-step witness obligation, so they are not weaker than PG$_\theta$, and the line's "smallest open statement" is PG$_\theta$ (S38299), not S38610 (§1.11).
- Ids used: S38820; S38821-S38849 unused.

## 0 Inputs read

- `attacks/round59-bk-star/00-brief.md`; `01-linear-merge-law.md` in full; all fifteen cards S38600-S38614 in `cards-01/` in full.
- Round 58: `08-referee-03.md` in full (S38331, RB S38332, S38334, S38500, BK, BK$^*$); `01-near-full-rigidity.md` in full (Lemma C, Theorems F, S); `05-referee-01.md` in full (S38250 admissible iff $\alpha\in\{\pm1,\pm i\}$, S38252 re-derived); `cards-08/S38501-...`, `cards-08/S38502-...` in full; `02-tower-across-heights.md` in full (TG$''$, PG$_\theta$ §2); `07-referee-02.md` in full; `README.md`.
- Round 57: `cards-16/S38190-Conj-TG-prime-capped-tower-growth.md` in full.
- Context only: `cards-04/S38721-...` (line 04, BK$^*$ splits); first lines of `03-choice-of-decomposition.md`, `04-calibration-adversary.md`, `02-entangled-regime.md` (looking for the S38299 file name); `ledger/TEMPLATE.md`.
- **Not opened: the card file of S38299.** The Hand-back of `02-tower-across-heights.md` lists ids only, not file names; so do `07-referee-02.md` and the round-58 `README.md`. Four guessed names under `round58-tower-growth/cards-02/` do not exist, and Glob is not allowed. I check S38611 against the PG$_\theta$ display of `02-tower-across-heights.md` §2 (quoted verbatim there and checked by referee 07 of round 58, verdict Correct). The coordinator must still compare with the card file.
- No Bash, no code, no numerics beyond hand arithmetic, nothing 2-adic. Nothing below is NORM-BASED, except item (v) of the §1.11 lemma, which cites S37385 for context.

## 1 Checks

Notation as in the line: $C$ a block of $m$ qubits, $R$ the rest, $\Phi=W_m\otimes\Psi$, $g=\chi(\Psi)$, $K=\dim V$, $\Delta=K-g$, $r_j=\chi(W_m^{\otimes j})$. *Good* means admissible with $\chi(F\Phi)\ge g$.

### 1.1 S38600 (linear contraction count)

Re-derived. $V$ is spanned by stabilizer states $t$, so $F(V)$ is spanned by the $Ft$; the nonzero ones are stabilizer states (admissibility); a spanning set contains a basis, so $F(V)$ has a basis of $\dim F(V)$ stabilizer states, and $F\Theta\in F(V)$. Hence $\chi(F\Theta)\le\dim F(V)$, and rank-nullity on $V$ gives the kernel form. The case $F\Theta=0$ is the convention $\chi(0)=0$. **Correct.**

Consequences in the Description, each re-derived:
- If $\chi(F\Theta)\ge\chi(\Theta)$ then $\dim F(V)\ge\chi(\Theta)=\dim V$ for an optimal span: $F$ is injective on it. Correct.
- Gain factorization $\frac{\dim V}{g}=\frac{\dim V}{\dim F(V)}\cdot\frac{\dim F(V)}{\chi(F\Phi)}\cdot\frac{\chi(F\Phi)}{g}$. The first factor is $\ge1$ trivially, the second by LC, the third by goodness. Correct.
- Near-optimal spans: see §1.2.

### 1.2 S38601 (BK*_dim), S38602, S38603

**S38601 (conjecture).** Well posed: all quantifiers explicit, the same constants and range as S38501. A space $V$ spanned by stabilizer states with $\Phi_{j+1}\in V$ has $\dim V\ge r_{j+1}$ (stabilizer basis), so "$\dim V=r_{j+1}$" says exactly that $V$ is an optimal span. Any stabilizer basis of it is an optimal decomposition, with all coefficients nonzero (else fewer than $r_{j+1}$ terms). **Correct as a conjecture.** Restatement checks (2), (3), (4), (6): verified. Two fixes:
- (1) is literally true, but incomplete. By line 04's S38721(ii),(iii), BK$^*_{\dim}$ $\iff$ (TG$'$ and BK$^*_{\dim,\rm high}$): at a stall step every good $F$ is injective up to $\Delta<\delta' K$ (LC). So BK$^*_{\dim}$ is at least as strong as TG$'$, not merely "not TG$'$ in disguise". I re-derived S38721(i) and agree.
- (5) "entanglement $\to\infty$ with every block": what is proved is that the mean of $p_t$ over the terms is $<\delta'+\frac{40}m$ on every block, so the mean of $2^{-r_t}\mathbf 1[r_t<m]$ is $<12(\delta'+\frac{40}m)$ (via RB's moreover clause, or S38607 with LK(iv); terms with $r_t=m$ are never killed, as referee 08 noted for BK's (LE)). Say this.

**S38602 (BK$^*_{\dim}\Rightarrow$TG$'$).** If $r_{j+1}\ge m^{2+\epsilon}$ the minimum is at most the left side. Otherwise $r_j\le\chi(F\Phi_{j+1})\le\dim F(V)\le(1-\delta')r_{j+1}$ (goodness, LC, hypothesis), so $r_{j+1}\ge\frac{r_j}{1-\delta'}=(1+\delta)r_j$. The ranges, $\epsilon\in(0,1]$ and $m_0$ match S38190 verbatim. Unlike S38257 of round 58, no small-$m$ defect arises: at every $m\ge m_0$ the hypothesis supplies an explicit witness. **Correct.**

Near-optimal remark (Description of S38602, file §1.1(d)). Per step it is correct: $\dim V\le(1+\eta)r_{j+1}$ and $\dim F(V)\le(1-\delta')\dim V$ give $r_{j+1}\ge\frac{r_j}{(1-\delta')(1+\eta)}$, a gain iff $\eta<\delta$. Since $\delta'<\delta$, the coordinator's "$\eta<\delta'$" suffices. But "near-optimal spans also work" for TG$'$ needs one more sentence. The gain is $1+\delta_\eta$ with $1+\delta_\eta=\frac1{(1-\delta')(1+\eta)}<1+\delta$, and TG$'$ with constant $\delta_\eta$ demands the longer range $j\le\frac{3\log_2m}{\log_2(1+\delta_\eta)}$. A near-optimal BK$^*_{\dim}$ posited on the range of $\delta$ gives TG$'$ with $\delta_\eta$ only on that shorter range. Fix: posit it on the range of $\delta_\eta$, or route through PG$_0$/TG$''$ as in S38612. Description only. **Correct with fixes.**

**S38603 (BK$^*\Rightarrow$BK$^*_{\dim}$).** $T$ from S38501 has $|T|=r_{j+1}$ and $\Phi_{j+1}\in\mathrm{span}\,T$. If $T$ were dependent, a basis chosen inside $T$ would give fewer than $r_{j+1}$ stabilizer states spanning a space containing $\Phi_{j+1}$, which is impossible. So $\dim V=|T|$. One representative per ray spans $F(V)$, so $\dim F(V)\le\rho\le(1-\delta')|T|$. Same constants, range, cap and image condition. The converse fails as a count ($|0\rangle,|1\rangle,|{+}\rangle$: three rays, dimension $2$). **Correct.**

### 1.3 S38604 (linear kernel law)

Re-derived for an arbitrary finitely supported $\mathcal D$ on admissible maps.
- **(i).** For each $F$, $\dim V=\dim F(V)+\dim(V\cap\ker F)$; average. On the good event $\dim F(V)\ge\chi(F\Theta)\ge h$ (LC), elsewhere $\dim F(V)\ge0$. So $\mathbb E\dim F(V)\ge qh$. The factor $q$ is right (it could be sharpened to $\mathbb E\,\chi(F\Theta)$, which is not needed). **Correct.**
- **(ii).** Under $V\cong\mathbb C^T$ the kernel is $\{a:\sum_ta_tFt=0\}$. It contains $\mathbb C^{\rm Kill}$, and the quotient is the relation space of the $N$ nonzero images, of dimension $N-\dim F(V)$. Then $\rho\le N$, and $\rho\ge\dim F(V)$ (one representative per ray spans). **Correct.**
- **(iii).** The $U_l\cap\ker F$ lie in $V\cap\ker F$, and a family of subspaces of a direct sum has direct sum. **Correct.** No admissibility is used, so (iii) holds for every linear $F$.
- **(iv).** $\mathbb E[\mathbf 1_{\rm good}\dim\ker]\ge\mathbb E\dim\ker-(1-q)\dim V\ge\delta'\dim V$, and $\mathbb E[\mathbf 1_{\rm good}X]\le\max_{\rm good}X$. **The Statement is false as written, in a degenerate case.** $\delta'$ is unquantified and defined in no card in `uses` (TEMPLATE requires both). For $\delta'\le0$ it fails. Take $h=1$, $V\ne0$, and $\mathcal D$ the point mass at the zero map (admissible: it sends every stabilizer state to $0$). Then $q=0$ and $\mathbb E\dim\ker=\dim V\ge(\delta'+1-0)\dim V$, yet no $F$ in the support has $\chi(F\Theta)\ge1$. It also fails for $\delta'>0$ when $V=\{0\}$ (spanned by the empty set, $\Theta=0$, $h>0$). With $\delta'>0$ and $V\ne\{0\}$ the proof is complete: $\mathbb E[\mathbf 1_{\rm good}\dim\ker]>0$ forces a good $F$ in the support. Every use in the line has $\delta'=cm^{-\theta}>0$ and $V\ni\Phi\ne0$ (S38614, §1.6 of the file), so nothing downstream breaks. Since Statements are immutable, I supersede S38604 by **S38820**, with (i)-(iii) unchanged and (iv) for $\delta'>0$, $V\ne\{0\}$. This follows the precedent of S38257 $\to$ S38410 in round 58.

**Instances** ($\Theta=W_m\otimes\Psi$, $h=g$, $T$ an independent decomposition).
- *Uniform stabilizer bras.* $F_\sigma\Theta=\langle\sigma|W_m\rangle\Psi$, so good iff $\langle\sigma|W_m\rangle\ne0$, and $q\ge1-\frac{40}m$ (S38331(iii); $<\frac{33}m$ in fact). $\mathbb E|\mathrm{Kill}(\sigma)|=\sum_tp_t$ by linearity. LK(i) with LK(ii) gives RB (S38332) plus $\mathbb E[(N-\rho)+(\rho-\dim)]$. **Reproduces RB exactly** (kill part). Caveat: RB holds for any spanning set $T$, LK only for a basis. That is no loss for optimal decompositions, which are independent.
- *S38252's distribution* ($\langle e_i|$ with weight $\frac37$; $F_{i,x,I,\alpha}$, $x=e_i+e_j+e_k$, $\alpha$ uniform in $\{\pm1,\pm i\}$, weight $\frac47$). Every map sends $\Phi\mapsto\Psi$, so $q=1$. The per-term bound $\Pr[t\text{ killed}]\ge\frac172^{-r_t}-\frac3{7(m-1)}$ of S38252's proof is a property of each term alone (re-derived in referee 05 §1.2). So LK gives $K-g\ge\frac17\sum2^{-r_t}-\frac{3K}{7(m-1)}+\mathbb E[\text{merges}+\text{dependences}]$. **Reproduces S38252** ($m\ge3$).
- *Flat bras over $H_I$.* $H_I$ (odd-weight strings supported in $I$) is the affine hull of $\{e_i\}_{i\in I}$, and $\langle\sigma|W_m\rangle=\sum_{i\in I}\overline{\sigma(e_i)}$. After the global phase is removed the values are fourth roots of unity. For $|I|$ odd, the number of real values or the number of imaginary values is odd, so the real or imaginary part is an odd sum of $\pm1$, hence nonzero. So $q=1$. **Correct.**
- *Twisted contractions S38250.* $q=1$ is correct for $\alpha\in\{\pm1,\pm i\}$ and $Q$ in the Pauli group (referee 05 §1.1: admissible only then). Description fix: say so.

"LK is exact" (file §1.2) means: for $q=1$ the best bound obtainable is $\max_{\rm good}\dim(V\cap\ker F)$. By the gain factorization, $K-g=\dim\ker+(\dim F(V)-\chi(F\Phi))+(\chi(F\Phi)-g)$, so the bound is tight only when waste and image gain vanish. Wording only.

### 1.4 S38605 (slice-space bounds)

- *$Y_t$.* The map $f\mapsto\langle f|_Ct$ from $\mathcal H_C^*$ to $\mathcal H_R$ has rank equal to the Schmidt rank $2^{r_t}$, and its image is the span of the slices. $Y_t$ lies in the joint eigenspace of the signed $L^R_t$, which has dimension $2^{|R|-(|R|-r_t)}=2^{r_t}$, so the two are equal. Checked.
- **(a).** The $U_G=\mathrm{span}\,G$ form a direct sum ($T$ independent), and $\dim(U_G\cap\ker)=|G|-\dim\langle f|U_G\ge|G|-\dim\sum_GY_t$ (also $\ge0$). Then LK(iii). It holds for every vector $f$, including $f=0$. **Correct.**
- **(b).** By LK(ii), $\dim\ker-|\mathrm{Kill}|=N-\dim F(V)$, the dimension of the relation space of the surviving images. The map $a\mapsto(a_t\langle f|t)_t$ goes into $\ker(\bigoplus_{t\notin\rm Kill}Y_t\to\mathcal H_R)$, and it is injective because every $\langle f|t\ne0$. **Correct.**
- **(c).** If the full sum is direct, so is the sub-sum, the right side of (b) is $0$, and $\mathrm{span}\,\mathrm{Kill}$ (dimension $|\mathrm{Kill}|$) is the whole kernel. **Correct.**
- **(d).** For $\ell=m-r$, S38334's averaging gives $\mathbb E_L\Pr_{\mathcal D}[S_\sigma\cap L\ne0]\le\frac{2^{m-r}-1}{2^m+1}<2^{-r}$, so some isotropic $L$ beats the mean.
  - Edge cases: $r=0$ gives $\frac{2^m-1}{2^m+1}<1$; $r=m$ gives $L=0$, never killed, $0<2^{-m}$. Both check.
  - Realization: $r$ Bell pairs $C\!-\!R_1$ and $|0\rangle$ on the rest of $C$, moved by a Clifford on $C$ (transitive on isotropic subspaces), with a Pauli for the signs. The $C$-local group is exactly $L$ and the Schmidt rank is $2^r$.
  - $t_k=t_0\otimes|b_k\rangle\otimes|0\rangle$, with distinct $b_k$ on $\lceil\log_2K\rceil$ qubits, are pairwise orthogonal with orthogonal $Y_{t_k}$. By (c) the kernel is spanned by kills, and $\langle\sigma|t_k=(\langle\sigma|t_0)\otimes|b_k\rangle|0\rangle$, so $\mathbb E\dim\ker=K\,p_{t_0}\le K\Pr[S_\sigma\cap L\ne0]<K2^{-r}$.
  - **Correct.** The scope sentence is right: this is a per-family bound for $C$-only bras fixed before $T$, as S38334 is.

Small cases by hand.
- $m=1$, $T=\{t_1,t_2\}$ of §1.7 (both $Y=\mathbb C^2$). Bound (b): $\dim\ker\le0+4-2=2$, trivially true. At $f=T$ the kernel is $\mathbb C\,ZT\!\otimes\!ZT$, so $1\le2$. Bound (a) with $G=T$: $0\le\dim\ker$.
- $m=1$, $T=\{|00\rangle,|10\rangle\}$ ($Y=\mathbb C|0\rangle$ twice). (a) gives $\dim\ker\ge1$ for every $f$, and indeed $\langle f|V=\mathbb C|0\rangle$.
- $m=1$, $r=1$, $K=1$, a Bell pair: never killed, $0<\frac12$. Consistent.

### 1.5 S38606 (pair-merge lemma)

**(a).** Setup re-derived:
- $\pi_C(G_t)=L_t^\perp$ and $\ker\pi_C|_{G_t}=L^R_t$; the dimensions add up, $(m+r)+(|R|-r)$.
- $\theta_t$ is well defined: $g_C\in L_t$ forces $g_R\in L^R_t$. It is symplectic, because commutation inside $G_t$ gives $\omega(g_C,h_C)=\omega(g_R,h_R)$.
- For $\epsilon\,g_C\otimes g_R\in G_t$ with $g_C\in S_\sigma$: $\langle\sigma|t=\epsilon\chi_\sigma(g_C)\,g_R\langle\sigma|t$. So $\pi_R(J)$ stabilizes up to sign, where $J=\pi_C^{-1}(S_\sigma\cap L_t^\perp)\cap G_t$.
- $\dim J=\dim(S_\sigma\cap L_t^\perp)+|R|-r$. $\ker\pi_R|_J=S_\sigma\cap L_t$, and $\dim\bar S=\dim(S_\sigma\cap L_t^\perp)-\dim(S_\sigma\cap L_t)=r$ (Lagrangian reduction). So $\dim\pi_R(J)=|R|$.
- $\pi_R(J)$ is isotropic, hence Lagrangian, and it is contained in the stabilizer group of the nonzero stabilizer state $\langle\sigma|t$. So it equals that group.

Uniformity. Take a symplectic basis with $L_t^\perp=L_t\oplus M$ and $\mathbb F_2^{2m}=L_t\oplus M\oplus L'$. Each $\phi\oplus\mathrm{id}$ is realized by a Clifford, and a Pauli fixes the signs on $L_t$ ($P\mapsto\omega(P,\cdot)|_{L_t}$ is onto $L_t^*$). The resulting $U'$:
- preserves the uniform measure (it is a bijection on stabilizer states);
- fixes $S_\sigma\cap L_t$ and $\chi_\sigma$ there ($U'gU'^\dagger=g$ for $g\in L_t$), hence fixes the kill event (S38331(i));
- maps $\bar S$ to $\phi(\bar S)$, since $\phi\oplus\mathrm{id}$ preserves $L_t^\perp$.

$\mathrm{Sp}(M)$ is transitive on Lagrangians, so $\bar S$ is uniform conditionally on the kill event (when it has positive probability) and on its complement. **Correct.**

**(b).** $Y_t$ is the joint eigenspace of the *signed* $L^R_t$.
- *Equal unsigned $R$-groups, different signs.* The two eigenspaces are orthogonal, and the images never merge.
- *Different unsigned $R$-groups.* Some $Q$ lies in one $R$-local group and not the other. Say $Q\in L^R_{t'}\setminus L^R_t$ (otherwise swap; when one group contains the other, the swapped term has the larger $r$). A merge gives equal stabilizer groups, so $Q\in\Lambda_t(\sigma)\subseteq(L^R_t)^\perp$.
- If $Q\notin(L^R_t)^\perp$ the merge is impossible. Otherwise $\bar Q\ne0$ and the merge needs $\theta_t^{-1}(\bar Q)\in\bar S$. Its probability is at most $(1-p_t)\frac{2^{r_t}-1}{4^{r_t}-1}=\frac{1-p_t}{2^{r_t}+1}$, and $r_t\ge\min(r_t,r_{t'})$.
- $r_t=0$ falls under the impossible case ($L^R_t$ is Lagrangian).

**Correct.** The proof gives slightly more than the card says: $\frac{1-p_t}{2^{r_t}+1}$, with $t$ the term whose $R$-group misses $Q$.

**(c).** $\langle x|_CP=$ phase $\cdot\langle x+p_X|$, so the slices of $t'$ are slices of $t$ up to phase, and $Y_{t'}=Y_t$ (for any Pauli $P$).
- *Kill events.* $\langle\sigma|t'=\langle P\sigma|t$, and $\chi_{P\sigma}=(-1)^{\omega(P,\cdot)}\chi_\sigma=\chi_\sigma$ on $S_\sigma\cap L_t$ (as $P\in L_t^\perp$). So the kill events coincide.
- *$\bar P\in\bar S$.* Then $P=s\ell$ up to phase, with $s\in S_\sigma\cap L_t^\perp$ and $\ell\in L_t$, and $\langle\sigma|s\ell t\parallel\langle\sigma|t$.
- *$\bar P\notin\bar S=\bar S^\perp$.* Then some $s\in S_\sigma\cap L_t^\perp$ has $\omega(P,s)=1$, and its partner $g_R$ has eigenvalues $\epsilon\chi_\sigma(s)$ and $-\epsilon\chi_\sigma(s)$ on the two images. They are orthogonal.
- $\bar P\ne0$ because $P\notin L_t$, and $r\ge1$. By (a), the merge probability is exactly $(1-p_t)\cdot\frac1{2^r+1}$. **Correct.**

Small cases by hand ($\sigma$ uniform; 6 states for $m=1$, 60 for $m=2$).
- *$m=1$*, $t=|00\rangle+|11\rangle$ ($r=1=m$, $p_t=0$), partner $Z t$. Merge iff $\sigma\parallel Z\sigma$ iff $\sigma\in\{|0\rangle,|1\rangle\}$: $\frac26=\frac13=\frac{1-0}{2+1}$. The same holds for $X$ and for $Y$.
- *$m=2$*, $t=\Phi^+_{c_1y}\otimes|0\rangle_{c_2}$ ($r=1$, $L_t=\langle Z_{c_2}\rangle$, $p_t=\frac1{10}$ by referee 08 §1.1), partner $Z_{c_1}t$. The images are $\overline{(\sigma_{00},\sigma_{10})}$ and $\overline{(\sigma_{00},-\sigma_{10})}$, which are nonzero and parallel iff exactly one of $\sigma_{00},\sigma_{10}$ vanishes. Count:
  - support size 1: $|00\rangle,|10\rangle$, giving $2$;
  - lines $\{00,01\},\{10,11\},\{00,11\},\{01,10\}$, with 4 phases each, giving $16$;
  - full support: none.
  - Total $\frac{18}{60}=\frac3{10}=\frac{1-1/10}{3}$. **Exact.**
- *(b) at $m=2$*: $t$ as above and $t'=|00\rangle_C|0\rangle_y$ ($r'=0$, $Y_{t'}=\mathbb C|0\rangle\ne Y_t$). Merge iff $\sigma_{00}\ne0=\sigma_{10}$. Count $1+4+4=9$, so $\frac9{60}=\frac3{20}$. This is $\le\frac{1-p_t}3=\frac3{10}$ (with $Q=Z_y\in L^R_{t'}\setminus L^R_t$, using $t$) and $\le\frac12$.

**Overstatement in the file's Reading (§1.3), not in the card Statement.** "The most correlated pairs (Pauli partners)" and "one pair at a time, merges do not beat the $2^{-r}$ scale" are not proved. Pairs with $Y_t=Y_{t'}$ that are not Pauli partners (different $C$-local groups or different $\theta$) are covered by neither (b) nor (c).
- Example: $m=2$, $t=\Phi^+_{c_1y}|0\rangle_{c_2}$, $t'=\Phi^+_{c_2y}|0\rangle_{c_1}$, both $r=1$, $Y=\mathbb C^2$. My count gives merge probability $\frac{17}{60}$ (8 full-support, 8 line, 1 basis state). That is within $2^{-1}$, but no general bound is proved for such pairs.
- Label the sentence SKETCH, or restrict it to "pairs with distinct slice spaces and Pauli partners". The card's Meaning ("only pairs with equal slice spaces escape") is accurate.

### 1.6 S38607 (code-skeleton law)

**Main inequality, for an arbitrary basis.**
- $F_\sigma=\langle\sigma|_C\otimes I$ is admissible. It is good iff $\langle\sigma|W_m\rangle\ne0$, so $q\ge1-\frac{40}m$ (and $q\chi(\Psi)\ge(1-\frac{40}m)\chi(\Psi)$ also when $m<40$).
- LK(i) gives $\dim V\ge q\chi(\Psi)+\mathbb E\dim(V\cap\ker F_\sigma)$. LK(iii) with the direct sum $\bigoplus_l\mathbb Cv_l$ gives $\dim(V\cap\ker F_\sigma)\ge\#\{l:F_\sigma v_l=0\}$.
- Writing $v=\sum_y x_y\otimes|y\rangle$ with $x_y=(I\otimes\langle y|)v$, we get $\langle\sigma|v=\sum_y\langle\sigma|x_y\rangle|y\rangle$. This vanishes iff $\sigma\perp X_v$.
- Nothing about the $v_l$ beyond independence is used. **Correct for every independent family**, stabilizer or not.

**Code marginals.**
- For the signed group $(L,\chi)$ with $\dim L=m-s$, $\Pi=2^{-(m-s)}\sum_{g\in L}\chi(g)g$ and $\langle\sigma|g|\sigma\rangle=\chi_\sigma(g)$ or $0$. So $\|\Pi\sigma\|^2=2^{-\dim L}\sum_{g\in S_\sigma\cap L}\chi\chi_\sigma(g)$, a character sum (cocycles cancel, referee 08 §1.1(i)). It vanishes iff the character is nontrivial: exactly S38331(i) with $(L_t,\chi_t)\to(L,\chi)$.
- Every signed isotropic group of dimension $m-s$ is the $C$-local group of a stabilizer state of entanglement $s$ (Bell pairs, Clifford transitivity, Pauli signs). So the probability is the kill probability $p(s)$, which depends on $s$ only.
- Values: $p(0)=\frac13(1-2^{-m})$ (S38500); $p(s)\in[\frac1{12}2^{-s},2^{-s})$ for $1\le s\le m-1$ (S38331(ii), with $\ell=m-s$); $p(m)=0$. **Correct.**
- Hygiene: "joint $(+1)$-eigenspace of $m-s$ independent commuting Hermitian Paulis" should add "not generating $-I$". Otherwise the space is $0$, which can only be $X_0$. Implicit, since an independent $v_l$ is nonzero.

**Closed partner classes** ($r\ge1$, $A$ a Lagrangian of $L_t^\perp/L_t$).
- $\tilde A=$ the preimage of $A$ in $L_t^\perp$ is isotropic, of dimension $(m-r)+r=m$, hence Lagrangian, and it contains $L_t$.
- The $2^r$ characters $\lambda$ of $\tilde A$ extending $\chi_t|_{L_t}$ give orthogonal stabilizer states $u_\lambda$. They form an eigenbasis of the code of $(L_t,\chi_t)$, which has dimension $2^r$, so $\Pi_{L_t,\chi_t}=\sum_\lambda|u_\lambda\rangle\langle u_\lambda|/\|u_\lambda\|^2$.
- $(\Pi\otimes I)t=t$, so $t=\sum_\lambda u_\lambda\otimes w_\lambda$ with $w_\lambda\propto\langle u_\lambda|t$. This is a nonzero stabilizer state: $S_{u_\lambda}\cap L_t=L_t$, and $\lambda\chi_t$ is trivial there.
- $P_a\in\tilde A$, so $(P_a\otimes I)t=\sum_\lambda\lambda(P_a)u_\lambda\otimes w_\lambda$. Write $\lambda=\lambda_0\mu$ with $\mu$ a character of $\tilde A/L_t\cong\mathbb F_2^r$. The matrix is $\mathrm{diag}(\lambda_0(P_a))$ times the Hadamard character table, so it is invertible. **Correct.**

**"Count one third".**
- If $V$ contains the whole class, it contains $2^r$ independent product vectors, each with $\Pr[\sigma\perp u_\lambda]=p(0)=\frac13(1-2^{-m})$. The class contributes $\frac13(1-2^{-m})2^r$.
- Each partner is killed with probability $p_t$ (the same kill event, S38606(c)), so the kill count of the class is $2^rp_t<1$.
- **Correct**: one third per term against $<2^{-r}$ per term.
- Checks at $m=1$: $t=|00\rangle+|11\rangle$, $A=\{I,Z\}$ gives the span $\{|00\rangle,|11\rangle\}$ and mass $2\cdot\frac16=\frac13$ against kill $0$. With $A=\{I,X\}$ the span is $\{|{+}{+}\rangle,|{-}{-}\rangle\}$, again $\frac13$.

**Sanity tests of the law.**
- (1) $m=2$, $W_2=|01\rangle+|10\rangle$ (a stabilizer state), $\Psi=|0\rangle$, $V=\mathbb C\,W_2\otimes|0\rangle$. With the exact $q=1-p(0)=\frac34$: $1\ge\frac34+\frac14$, **equality**.
- (2) $m=1$, $\Phi=|1\rangle|1\rangle$, $V=\mathrm{span}\{|00\rangle,|11\rangle\}$: $2\ge\frac56+\frac16+\frac16$.
- In both, the exact $q$ is used; the stated $1-\frac{40}m$ is vacuous there.

### 1.7 S38608 (T tensor T calibration)

$\omega=e^{i\pi/4}$, $T=(1,\omega)$, $ZT=(1,-\omega)$.

**(i).** $(|0\rangle\pm\omega|1\rangle)^{\otimes2}=|00\rangle\pm\omega(|01\rangle+|10\rangle)+\omega^2|11\rangle=t_1\pm\omega t_2$, with $\omega^2=i$. The change of basis $\begin{pmatrix}1&\omega\\1&-\omega\end{pmatrix}$ has determinant $-2\omega\ne0$, so the spans agree. Also $t_1=\frac12(TT+ZT\,ZT)$ and $t_2=\frac1{2\omega}(TT-ZT\,ZT)$. **Correct.**

**Uniqueness (strengthening, PROVED here; it justifies the title's "the optimal span").** Every 2-dimensional stabilizer span containing $TT$ equals $\mathrm{span}\{t_1,t_2\}$.
- A product term $u\otimes w$ (with $u$, $w$ stabilizer states) is excluded. A stabilizer $\sigma\perp u$ would put $\langle\sigma|T\rangle T\ne0$ into a span of dimension $\le1$, and $\chi(T)=2$.
- So both terms are entangled, $s_i\leftrightarrow M_i$ with $s=\sum_{xy}M_{xy}|xy\rangle$. Entangled two-qubit stabilizer states are exactly the $M\propto C^{\mathsf T}$ with $C$ a one-qubit Clifford, and transposition preserves the Clifford group ($H^{\mathsf T}=H$, $S^{\mathsf T}=S$).
- $TT\leftrightarrow vv^{\mathsf T}$, $v=(1,\omega)$. Put $N=M_1^{-1}M_2$, a non-scalar Clifford (else the span is 1-dimensional), unitary up to scale. Then $M_1^{-1}vv^{\mathsf T}\in\mathrm{span}\{I,N\}$ has rank $1$, so it is a multiple of a spectral projector $e e^\dagger/\|e\|^2$ of $N$ (orthonormal eigenvectors).
- Hence $e\propto\bar v=\overline T$ (from $v^{\mathsf T}\propto e^\dagger$) and $M_1^{-1}T\propto\overline T$. A non-scalar one-qubit Clifford with eigenvector $\overline T$ is, up to phase, the unique $\pi$-rotation $\rho$ about the $\overline T$ axis (an edge axis of the octahedron, stabilizer $\{I,\rho\}$).
- $M_1\overline T\propto T$ forces $M_1\in S\{I,\rho\}$ up to phase ($S^\dagger T=\overline T$). So $\mathrm{span}\{M_1,M_2\}=M_1\mathrm{span}\{I,\rho\}=S\,\mathrm{span}\{I,\rho\}$ is unique. The known span is $\mathrm{span}\{S,X\}$ ($t_1\leftrightarrow S$, $t_2\leftrightarrow X$).
- Consistency checks:
  - $SX\,T=(\omega,i)=\omega T$, so $SX$ fixes $T$ up to phase.
  - $(SX\otimes I)t_2=t_1$ and $(SX\otimes I)t_1=it_2$: the span is invariant under the symmetry of $TT$, as uniqueness requires.

**(ii).**
- $\langle f|_1V=\mathrm{span}\{\langle f|T\rangle T,\langle f|ZT\rangle ZT\}$, with $T\perp ZT$ ($\langle T|ZT\rangle=1-|\omega|^2=0$). So $\dim\le1$ iff $f\perp T$ or $f\perp ZT$, iff $f\propto ZT$ or $f\propto T$.
- Direct computation: $\langle T|_1t_1=|0\rangle+i\bar\omega|1\rangle=T$ and $\langle T|_1t_2=\bar\omega|0\rangle+|1\rangle=\bar\omega T$, a merge. $\langle ZT|$ kills $TT$.
- Overlaps of $T$ with the six stabilizer states: $1,\ \omega,\ 1\pm\omega,\ 1\mp i\omega$, all nonzero. So every stabilizer bra is injective. **Correct.**

**(iii).** LC: $\dim\langle\sigma|V\ge\chi(\langle\sigma|\phi\rangle\Psi)=\chi(\Psi)=\dim V$. A stabilizer $\sigma=Pu\perp u$ (with $P$ anticommuting with an element of $S_u$) would kill $u\otimes w$. **Correct.**
- It applies to $T^{\otimes2}$ ($\chi=2=\chi(T)$) and to $T\otimes T^{\otimes5}$ ($\chi(T^{\otimes6})=\chi(T^{\otimes5})=6$, as recorded in the project's memory and cited by the line from S0010, S0011; I did not reopen those ledger cards).

Calibration claims of file §1.5:
- No Pauli partners. $X t_1=|10\rangle+i|01\rangle$, $Zt_1=|00\rangle-i|11\rangle$ and $Yt_1=i|10\rangle+|01\rangle$ are not parallel to $t_2$. $L_{t_1}=0$, so every non-identity $P$ would qualify.
- The only product vectors in $V$ are $TT$ and $ZT\,ZT$ (rank argument).
- Every other $v\in V$ has $X_v=\mathbb C^2$, with $p(1)=0$ at $m=1$, so the skeleton sum is $0$.
- LK: $2\ge2+0$.

All verified. **Correct**, and strengthened by uniqueness.

### 1.8 S38609 (stall rigidity)

The hypothesis $K<(1+\delta)g$ with $K\ge g$ (contraction with $\langle e_1|$) forces $\delta>0$, so the unquantified $\delta$ is harmless here: the Statement holds for every $\delta$ satisfying the hypothesis.
- **(a).** $\dim(V\cap\ker F)=K-\dim F(V)\le K-\chi(F\Phi)\le K-g=\Delta$, and $\dim F(V)\le K<(1+\delta)g\le(1+\delta)\chi(F\Phi)$. **Correct.** The listed maps are all good:
  - $\langle\sigma|$ with $\langle\sigma|W\rangle\ne0$;
  - $F_{i,x,Q,\alpha}$ ($\alpha\in\{\pm1,\pm i\}$), with image $\Psi$;
  - $M_{jk}$, with image $|{+}\rangle_a\otimes\Psi$ and $\chi(|{+}\rangle\otimes\Psi)=g$;
  - Pauli projectors fixing $\Psi$;
  - $\Pi_I$: $\prod_{l\notin I}\frac{I+Z_l}2$ already sends $W_m\mapsto W_I$, the parity factor fixes $W_I$, and $\chi(W_I\otimes\Psi)\ge g$ via $\langle e_i|$, $i\in I\ne\emptyset$.
- **(b).** S38605(a) at $f=e_1$, bounded by (a) for $\langle e_1|$. **Correct.** In the file, "generic contraction rank $\ge K-\Delta$" is trivial ($\dim\langle e_1|V\ge g$).
- **(c).**
  - S38607 with $\dim V=g+\Delta$ gives $\sum_l\Pr\le\Delta+\frac{40}mg$, and each product vector counts exactly $p(0)$. So the count is $\le\frac{3}{1-2^{-m}}(\Delta+\frac{40}mg)$. **Correct.**
  - The file's "at most that many terms of $T$ lie in closed partner classes" is also correct, including overlapping classes. The union $U$ of the classes contained in $T$ spans the same space as all their product vectors, so that space has a product basis of size $\dim\mathrm{span}\,U=|U|$.
  - Check at $m=1$: $t$ a Bell pair and $T\supseteq\{t,Zt,Xt\}$ give 3 independent product vectors among $|00\rangle,|11\rangle,|{+}{+}\rangle,|{-}{-}\rangle$.
- **(d).** It is a subspace of $V\cap\ker\langle e_1|$. **Correct** (weaker than (a)).
- **(e).** Block symmetry of $W_m^{\otimes(j+1)}$. **Correct.**

Constants: $\frac{40}m$ comes from S38331(iii) (true constant $<33$), and $3/(1-2^{-m})$ from S38500. $m\ge3$ is not needed for (a)-(d). **Correct.**

### 1.9 S38610, S38611, S38612 (BK*_theta and its reductions)

**S38610 (conjecture).** Well posed: $\epsilon,\theta,c,m_0$ are existential, the range and cap are those of PG$_\theta$, and $c<1$ keeps $1-cm^{-\theta}>0$. Restatement checks (2)-(7) verified:
- (3): LC gives injectivity when $\chi(\phi\otimes\Psi)=\chi(\Psi)$.
- (4): low entanglement. Each term with $r_t\le\rho\le m-1$ has $p_t\ge\frac1{12}2^{-\rho}$ (including products, $\frac13(1-2^{-m})\ge\frac16$), so a $12\cdot2^\rho(cm^{-\theta}+\frac{40}m)$ fraction suffices.
- (4): partner classes. A $\frac{3}{1-2^{-m}}(\ldots)\le3(1+2^{1-m})(\ldots)$ fraction suffices, using $\frac1{1-x}\le1+2x$ for $x\le\frac12$.
- (4) wording: "a counterexample needs terms of entanglement $\ge\theta\log_2m-O(1)$" holds for all but a fraction $12\cdot2^{-C}(c+40m^{\theta-1})$ of the terms when the $O(1)$ is $C$. Say "all but a small constant fraction".

**Check (1) and the "smallest open statement" claim are wrong as framed** (§1.11): BK$^*_\theta$ is at least as strong as PG$_\theta$, and at the steps that matter it *is* PG$_\theta$. **Correct with fixes** (Description).

**S38611 (BK$^*_\theta\Rightarrow$PG$_\theta$).**
- If $r_{j+1}\ge m^{2+\epsilon}$ the result is trivial. Otherwise $r_j\le\chi(F\Phi_{j+1})\le\dim F(V)\le(1-cm^{-\theta})r_{j+1}$, so $r_{j+1}\ge\frac{r_j}{1-cm^{-\theta}}\ge(1+cm^{-\theta})r_j$.
- Constants: $c\in(0,1)$ lies inside PG's "$c>0$"; $\epsilon\in(0,1]$, $\theta\in[0,\frac\epsilon2)$, and the range $1\le j\le\lceil m^\theta\rceil\log_2^2m$ agree with the PG$_\theta$ display of `02-tower-across-heights.md` §2, character for character.
- The S38299 card file was not opened (§0). **Correct**, with the same caveat the card states.

**S38612 (BK$^*_{\dim}\Rightarrow$BK$^*_\theta$).**
- For $j\le J_0$ the witness of S38601 works, since $1-\delta'\le1-\delta'm^{-\theta}$.
- For $j>J_0$: TG$'$ (S38602, $m\ge m_0$) iterated from $r_1$ gives $r_{i+1}\ge\min\{(1+\delta)^ir_1,M\}$ for $i\le\lfloor J_0\rfloor$, with $\lfloor J_0\rfloor\ge1$ iff $m^3\ge1+\delta$.
- $(1+\delta)^{\lfloor J_0\rfloor}\ge(1+\delta)^{J_0-1}=\frac{m^3}{1+\delta}$ and $r_1\ge\frac m2$, so $r_{\lfloor J_0\rfloor+1}\ge\min\{\frac{m^4}{2(1+\delta)},M\}=M$, because $m^{2-\epsilon}\ge m\ge2(1+\delta)$.
- Monotonicity then gives $r_{j+1}\ge M$ for $j\ge\lfloor J_0\rfloor+1$, which contradicts the window. $m_0'$ is as stated.
- **Correct.** Front matter: $r_1=\lceil m/2\rceil$ is [[S0030]], which is missing from `uses`.

### 1.10 S38613, S38614 (SK_theta)

**S38613 (conjecture).** Well posed: the same quantifiers as S38610, plus an existential block and an existential independent family. Restatement checks verified:
- (3): at $m=1$ the only code marginals are $\mathbb C u$ ($s=0$) and $\mathbb C^2$ ($p(1)=0$), and S38608(iii) excludes the first.
- (4): pair states $|e_{2a-1}\rangle+|e_{2a}\rangle$ are stabilizer states. A product span has mass $\approx\frac K3$.
- (5): taking the terms as the $v_l$ is the kill-only case, i.e. RB.
- (6), (7): verified.

Check (1) has the same defect as S38610, §1.11. **Correct with fixes** (Description).

**S38614 (SK$_\theta\Rightarrow$BK$^*_\theta$).**
- Block symmetry gives $\Phi_{j+1}=W_m(C)\otimes W_m^{\otimes j}$. Uniform $\sigma$ on $C$ gives $q\ge1-\frac{40}m$.
- LK(iii) with $\mathbb Cv_l$: $\mathbb E\dim\ker\ge\sum_l\Pr\ge(cm^{-\theta}+\frac{40}m)\dim V\ge(cm^{-\theta}+1-q)\dim V$.
- LK(iv) applies with $\delta'=cm^{-\theta}>0$ and $V\ni\Phi_{j+1}\ne0$, so the corrected S38820(iv) covers it. It gives $\sigma$ with $\chi(F_\sigma\Phi_{j+1})\ge r_j\ge1$, hence $\langle\sigma|W_m\rangle\ne0$, and $\dim F_\sigma(V)\le(1-cm^{-\theta})\dim V$.
- $F_\sigma$ is admissible. The constants are the same.
- **Correct.** `uses` should cite S38820 instead of S38604 after supersession.

### 1.11 Are BK*_theta and SK_theta weaker than PG_theta at the steps that matter?

**No. Line 04's remark (S38721) applies verbatim** to BK$^*_\theta$, BK$^*_{\dim}$-type statements at the PG scale, and SK$_\theta$.

**Lemma (PROVED here).** Fix $\epsilon,\theta,c\in(0,1),m_0$. Call $(m,j)$ a *PG-window step* if $m\ge m_0$, $1\le j\le\lceil m^\theta\rceil\log_2^2m$ and $r_{j+1}<m^{2+\epsilon}$. Call it a *PG-stall step* if moreover $r_{j+1}<(1+cm^{-\theta})r_j$, and a *PG-high step* otherwise. At every PG-stall step:
- (i) every optimal span $V$ of $\Phi_{j+1}$ and every good $F$ have $\dim F(V)>(1-cm^{-\theta})\dim V$;
- (ii) every optimal span $V$, every block $C$ and every independent $v_l\in V$ have $\sum_l\Pr_\sigma[\sigma\perp X_{v_l}]<(cm^{-\theta}+\frac{40}m)\dim V$.

Hence, with the same constants:
- (iii) BK$^*_\theta\iff$ (PG$_\theta$ and BK$^*_{\theta,\rm high}$), and SK$_\theta\iff$ (PG$_\theta$ and SK$_{\theta,\rm high}$);
- (iv) the stall parts of BK$^*_\theta$ and SK$_\theta$ are each equivalent to PG$_\theta$;
- (v) for $m\ge m_1(c)$, $(m,1)$ is a PG-high step.

*Proof.*
- (i) LC and goodness: $\dim F(V)\ge r_j>\frac{r_{j+1}}{1+cm^{-\theta}}\ge(1-cm^{-\theta})r_{j+1}$.
- (ii) S38607: $\sum_l\Pr\le r_{j+1}-(1-\frac{40}m)r_j<cm^{-\theta}r_j+\frac{40}mr_j\le(cm^{-\theta}+\frac{40}m)r_{j+1}$.
- (iii) "$\Rightarrow$": S38611 for BK$^*_\theta$. For SK$_\theta$ use (ii) directly: at a PG-window step SK$_\theta$'s conclusion excludes stall, so $r_{j+1}\ge(1+cm^{-\theta})r_j$, and steps outside the window satisfy PG trivially. Restriction gives the high parts. "$\Leftarrow$": under PG$_\theta$ every PG-window step is high.
- (iv) By (i)/(ii), the stall part holds iff there is no PG-stall step, iff PG$_\theta$.
- (v) $r_2\le\lceil m/2\rceil^2<m^{2+\epsilon}$, and $r_2\ge m^{6/5-o(1)}\ge(1+c)\lceil m/2\rceil$ for large $m$ (S37385, as in S38721(iv)). $\square$

Labels: (i)-(iv) PROVED, using only LC and S38607 (not NORM-BASED). (v) is the only item that imports an external lower bound, S37385. It inherits that card's NORM-BASED label if it has one; I did not reopen it. Item (v) is context only: it shows that the high part is not empty.

**Reading.**
- (1) BK$^*_\theta$ and SK$_\theta$ are **not weaker than PG$_\theta$**. They are PG$_\theta$ plus a witness obligation at PG-high steps, including $j=1$, where PG$_\theta$ holds unconditionally and no witness is known (file §2 check 6).
- (2) At the steps that matter, the PG-stall steps, they are PG$_\theta$ in disguise. Their conclusion is unsatisfiable there (by LC for BK$^*_\theta$, by S38607/S38609(c) for SK$_\theta$), so asserting them there asserts that no such step exists.
- (3) Therefore the file's "Smallest open statement (S38610, BK$^*_\theta$)" is wrong as stated. PG$_\theta$ ([[S38299]], open since round 58) is implied by BK$^*_\theta$ and is no stronger at any step. The chain BK$^*_{\dim}\Rightarrow$BK$^*_\theta\Rightarrow$PG$_\theta$ is correct, but it ends one step above the weakest card.
- (4) "SK$_\theta$ is the sharp rigidity statement whose positive resolution finishes" is true but weak information. SK$_\theta$ restricted to stall steps is the negation of the existence of a stalled span, by the skeleton bound S38609(c). A *useful* rigidity statement must instead derive skeleton mass (or kernel) from some *other* property of small spans. That is line 04's S38725 point (a law about all spans of a size range), now at the PG scale.
- (5) The tools themselves are not affected. S38607 and S38609(c) are genuine constraints a contradiction proof can use, and S38612 is a correct comparison of two witness forms.

The same holds one level up. BK$^*_{\dim}$ is at least as strong as TG$'$ (S38721(iii)). BK$^*_{\dim}\Rightarrow$BK$^*_\theta$ (S38612) relates two strengthenings of PG$_\theta$; it does not make BK$^*_\theta$ a weakening of anything already open.

### 1.12 File-level claims not on cards

- §1.4, hyperplane-section form. $\langle\sigma|_Cv=0\iff v\in\sigma^\perp\otimes\mathcal H_R$. Sections through $W$ contain $\Phi$. Stabilizer sections not through $W$ cut an optimal span in dimension $\le\Delta$. **Correct.**
- §1.4, "What I could not do". Labelled OPEN/SKETCH; fine.
- §1.5, lesson. The $C$-factor $W_m$ of $\Phi$ is orthogonal to at most a $\frac{40}m$ fraction of stabilizer states (S38331(iii)). **Correct**, and the point is well taken: on $\Phi$ alone, $W$ and $T$ look alike to stabilizer bras.
- §1.6, "where BK$^*_\theta$ already holds" (low-entanglement and partner-class fractions). **Correct**, re-derived in §1.9.
- §2, "Smallest open statement (S38610)". **Wrong as framed**: see §1.11. PG$_\theta$ (S38299) is weaker and already open.
- §2, the missing mechanisms (α), (β), (γ). Reasonable as a SKETCH. But (γ) at the PG scale is SK$_\theta$, which at stall steps is PG$_\theta$ (§1.11).
- Hand-back, "Pairwise merges stay at the kill scale". Proved only for pairs with distinct slice spaces and for Pauli partners (§1.5).
- Labels. Nothing in the line uses S2303 or Sinha-Lovitz. "No claim is NORM-BASED" is **correct**. The line's §2 check 6 correctly records S37700 as NORM-BASED.

## 2 Verdicts table

| card | kind | verdict | note |
|---|---|---|---|
| S38600 linear contraction count | lemma | **Correct** | — |
| S38601 Conj BK$^*_{\dim}$ | conjecture | **Correct with fixes** | well posed; check (1): BK$^*_{\dim}\iff$ TG$'\wedge$ BK$^*_{\dim,\rm high}$ (S38721), at least as strong as TG$'$; check (5): "entanglement $\to\infty$" means mean $2^{-r_t}<12(\delta'+\frac{40}m)$ |
| S38602 BK$^*_{\dim}\Rightarrow$TG$'$ | reduction | **Correct with fixes** (Description) | near-optimal remark: per-step gain right; TG$'$ with $\delta_\eta$ needs the range of $\delta_\eta$ |
| S38603 BK$^*\Rightarrow$BK$^*_{\dim}$ | reduction | **Correct** | — |
| S38604 linear kernel law | theorem | **Correct with fixes; Statement (iv) false in a degenerate case** | $\delta'$ unquantified: fails for $\delta'\le0$ (zero map) and for $V=\{0\}$; superseded by **S38820**; (i)-(iii) and all uses correct; RB and S38252 reproduced as the kill part |
| S38605 slice-space bounds | theorem | **Correct** | (a)-(d) re-derived, $r=0,m$ edge cases checked, small cases $m=1$ |
| S38606 pair-merge lemma | theorem | **Correct** | (a)-(c) re-derived; partner rate exact at $m=1$ ($\frac13$) and $m=2$ ($\frac3{10}$); (b) checked at $m=2$ ($\frac3{20}$); file Reading overstates (equal-$Y$ non-partner pairs unbounded by the lemma) |
| S38607 code-skeleton law | theorem | **Correct** | any independent family; code marginals $=p(s)$; partner classes $\frac13(1-2^{-m})$ per term, checked at $m=1$; equality test at $m=2$ |
| S38608 $T\otimes T$ calibration | theorem | **Correct** (strengthened) | uniqueness of the optimal span of $T^{\otimes2}$ proved here (§1.7), justifying the title |
| S38609 stall rigidity | theorem | **Correct** | constants $\Delta+\frac{40}mg$, $\frac3{1-2^{-m}}$ checked; partner-class count holds for overlapping classes |
| S38610 Conj BK$^*_\theta$ | conjecture | **Correct with fixes** | well posed; not weaker than PG$_\theta$: $\iff$ PG$_\theta\wedge$ BK$^*_{\theta,\rm high}$ (§1.11); "smallest open statement" wrong |
| S38611 BK$^*_\theta\Rightarrow$PG$_\theta$ | reduction | **Correct** | matched to the PG$_\theta$ display of line 02 §2; S38299 card file not opened (name unavailable) |
| S38612 BK$^*_{\dim}\Rightarrow$BK$^*_\theta$ | reduction | **Correct** (front matter) | add S0030 to `uses` |
| S38613 Conj SK$_\theta$ | conjecture | **Correct with fixes** | well posed; at PG-stall steps its conclusion is impossible (S38609(c)), so SK$_\theta\iff$ PG$_\theta\wedge$ SK$_{\theta,\rm high}$ |
| S38614 SK$_\theta\Rightarrow$BK$^*_\theta$ | reduction | **Correct** | uses LK(iv) with $\delta'=cm^{-\theta}>0$, $V\ne0$: covered by S38820 |

No card is Wrong; no Gap affects a conclusion. One Statement (S38604) is superseded for a missing quantifier.

Line-level verdicts.
- "BK$^*$, BK$^*_{\dim}$, TG$'$ not proved; window unchanged": agreed.
- "Remark 1 is correct": **Correct** (re-derived; line 04 agrees).
- "BK$^*_\theta$ is the smallest open statement": **Wrong as framed**. PG$_\theta$ is weaker, and BK$^*_\theta$, SK$_\theta$ are PG$_\theta$ at every stall step plus a high-step obligation.
- "SK$_\theta$ resolves positively $\Rightarrow$ goal": **Correct**, but SK$_\theta$ is not a weakening.
- "Merges stay at the kill scale, pairwise": **Correct** only for distinct slice spaces and Pauli partners.

Attempts to break the line that failed:
- (1) I looked for a stabilizer span where LK(i) fails with $q<1$. With the exact $q$ it is an equality for stabilizer $\phi$ (§1.6 test 1), consistent with referee 08's generalized RB.
- (2) I tried to find a closed partner class whose product vectors are not independent: impossible, since the character table is invertible.
- (3) I looked for a second optimal span of $T^{\otimes2}$ that might be skeleton-bearing: there is none (uniqueness).
- (4) I tried to beat $\frac1{2^{r}+1}$ in S38606(b) at $m=2$: the counts are $\frac3{20}$ and $\frac{17}{60}$ (the latter outside the lemma's hypothesis).

## 3 Fixes

Statements are untouched except S38604, which is superseded. Everything else is Description or front matter, for the coordinator at adoption.

1. **S38604**: deprecate, `superseded_by: S38820`. S38820 (`cards-07/`) repeats (i)-(iii) verbatim and states (iv) for $\delta'>0$ and $V\ne\{0\}$. Replace S38604 by S38820 in `uses` of S38605, S38607, S38609, S38614 and in the `related` lists.
2. **S38601** Description:
   - Check (1): add "by S38721, BK$^*_{\dim}\iff$ (TG$'$ and BK$^*_{\dim,\rm high}$); it is at least as strong as TG$'$".
   - Check (5): "mean of $2^{-r_t}$ below $12(\delta'+\frac{40}m)$ on every block" in place of "entanglement $\to\infty$".
3. **S38602** Description, near-optimal remark: add "this gives TG$'$ with $1+\delta_\eta=\frac1{(1-\delta')(1+\eta)}$ only if the near-optimal hypothesis is posited on the range $j\le\frac{3\log_2m}{\log_2(1+\delta_\eta)}$".
4. **S38604/S38820** Description: twisted contractions need $\alpha\in\{\pm1,\pm i\}$ and $Q$ in the Pauli group (referee 05); LK reproduces RB for independent $T$ (RB itself holds for any spanning set); "LK is exact" means "best bound obtainable"; it is tight only when waste and image gain vanish.
5. **S38607** Statement hygiene (no supersession needed, since $X_v\ne0$ for independent $v$): "group of $m-s$ independent commuting Hermitian Paulis not containing $-I$". Mention in the Description.
6. **S38608**: add the uniqueness of the optimal span of $T^{\otimes2}$ (§1.7) to the Description, which justifies the title.
7. **S38610** Description:
   - Replace "The smallest open statement found by round 59 line 01" with "a witness form of PG$_\theta$ (S38299)".
   - Replace check (1) by: "BK$^*_\theta\iff$ (PG$_\theta$ and BK$^*_{\theta,\rm high}$) (referee 07 of round 59, §1.11). At PG-stall steps its conclusion is impossible by LC, so it is PG$_\theta$ there. It adds a witness obligation at high steps, including $j=1$."
   - Check (4): "all but a small constant fraction" of the terms.
8. **S38613** Description, check (1): the same, with S38609(c) in place of LC: "SK$_\theta\iff$ (PG$_\theta$ and SK$_{\theta,\rm high}$)". "Sharp rigidity statement" should be qualified: restricted to stall steps it is PG$_\theta$.
9. **S38612** `uses`: add S0030.
10. **S38614** `uses`: S38604 $\to$ S38820.
11. **S38611**: before adoption the coordinator compares the Statement with the S38299 card file (name not available to line 01 or to me).
12. **Line file** `01-linear-merge-law.md`:
    - Status and §2: "OPEN: BK$^*_\theta$ (smallest)" becomes "OPEN: BK$^*_\theta$, a witness form of PG$_\theta$ (S38299); not weaker than PG$_\theta$".
    - §2 restatement check 1: as fix 7.
    - §1.3 Reading and Hand-back: "One pair at a time, merges do not beat the $2^{-r}$ scale" and "most correlated pairs (Pauli partners)" restricted to pairs with distinct slice spaces and Pauli partners. Equal-slice-space non-partner pairs are SKETCH (example in §1.5).
13. **Optional card for the coordinator** (not written here, since no Statement of the line is wrong in this respect): the lemma of §1.11, "BK$^*_\theta$ and SK$_\theta$ split into PG$_\theta$ at stall steps and a high part", as the PG-scale analogue of S38721.

## Hand-back

Referee 07 of round 59 (line 01, linear merge law): `attacks/round59-bk-star/07-referee-01.md`. Every proof re-derived by hand. No card Wrong, no Gap affecting a conclusion.

**Correct:** S38600, S38603, S38605, S38606, S38607, S38608, S38609, S38611, S38612, S38614.
- S38606: partner rate $\frac{1-p_t}{2^r+1}$ exact at $m=1$ ($\frac13$) and $m=2$ ($\frac3{10}$).
- S38607: holds for every independent family; partner classes count $\frac13(1-2^{-m})$ per term.
- S38608 strengthened: the optimal span of $T^{\otimes2}$ is unique.
- S38612 needs S0030 in `uses`.

**Correct with fixes (Description):**
- S38601: BK$^*_{\dim}$ is at least as strong as TG$'$ (S38721).
- S38602: the near-optimal remark gives TG$'$ only on the range of $\delta_\eta$.
- S38610, S38613: see the answer below.

**S38604: Statement (iv) false as written.** Its $\delta'$ is unquantified, and (iv) fails for $\delta'\le0$ (zero map) and for $V=\{0\}$. Superseded by **S38820**, with (iv) stated for $\delta'>0$, $V\ne\{0\}$. All downstream uses are covered. LK reproduces RB (for independent $T$) and S38252 exactly as its kill part.

**Answer to the line-04 question: yes, the remark applies verbatim.** At a PG-stall step ($r_{j+1}<(1+cm^{-\theta})r_j$):
- LC makes every good map lose less than a $cm^{-\theta}$ fraction of every optimal span;
- S38607 caps the skeleton mass below $(cm^{-\theta}+\frac{40}m)\dim V$ on every block.

So BK$^*_\theta\iff$ (PG$_\theta$ and BK$^*_{\theta,\rm high}$) and SK$_\theta\iff$ (PG$_\theta$ and SK$_{\theta,\rm high}$). Neither is weaker than PG$_\theta$. At the steps that matter they are PG$_\theta$ in disguise, and they add a witness obligation at high steps, including $j=1$. The line's "smallest open statement" is therefore PG$_\theta$ (S38299), not BK$^*_\theta$. Proof in §1.11 (PROVED, not NORM-BASED except the context item (v), which cites S37385).

Other points:
- The file's "pairwise merges stay at the kill scale" is proved only for distinct slice spaces and for Pauli partners.
- The S38299 card file could not be opened (no file name in line 02's Hand-back, referee file or README). S38611 is matched to the PG$_\theta$ display of `02-tower-across-heights.md` §2; the coordinator must compare it with the card file.

Card written: `attacks/round59-bk-star/cards-07/S38820-linear-kernel-law-corrected-averaging-step-for-delta-prime-positive-supersedes-S38604.md`. Ids S38821-S38849 unused. No ledger edits, no Bash.
