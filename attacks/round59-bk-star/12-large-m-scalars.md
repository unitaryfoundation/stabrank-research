# Round 59 wave 2, line 12: large-$m$ scalars

Status: DONE. No growth law found; TG$'$, PBIL and PG$_\theta$ are not proved, and the window is unchanged.

PROVED, all NORM-BASED:
- **Contraction norm.** Contracting the new block with $\langle\hat W_m|$ shrinks the stabilizer atomic (extent) norm by exactly $\nu(W_m)=\frac3{2\sqrt m}$. Hence $F(W_m\otimes\Psi)=\frac9{4m}F(\Psi)$ *exactly* for every $\Psi$ ($m\ge3$), and $\xi(W_m\otimes\Psi)\in[\frac{4m}9,\frac{m+1}2]\,\xi(\Psi)$. The same method gives $F(T\otimes\Psi)\le\cos^2\frac\pi8\,F(\Psi)$ (S39060).
- **$f_4$.** $f_4=\frac12(s_1+s_2)$ with $s_1,s_2$ odd-coset stabilizer states, so $\chi(f_4)=2$, and $F(f_4)\ge\frac12+2^{-m/2}\sin\frac{m\pi}4$. Every fidelity or extent scalar separates $W_m$ from $f_4$ (S39061).
- **Orthogonality and moments are not W-inputs.** The orthogonality scalar is not W-specific: $q_T=1$, and Born-weighted RB has no loss term for any block state. Moments of order $\le3$ are state-independent (S39062).
- **Pinning barrier** (S39063). Amplitude accounting at the tower is a restatement: $\chi(W_m\otimes\Psi)/\chi(\Psi)=\frac{4m}9\,\theta(\Psi)/\theta(W_m\otimes\Psi)$ exactly, with $\theta=1/(F\chi)$. Every optimal tower decomposition has $\lambda_{\min}(G)\le\chi_j(\frac9{4m})^j$. An amplitude certificate is TG$'$ itself at stall steps.
- **Transfer barrier** (S39064). $T^{\otimes k}$ with $k=O(\log m)$ matches every pinned scalar of $W_m$. So a scalar-only law that is uniform in the base would give $\chi(T^{\otimes N})\ge2^{c\sqrt N}$.

OPEN (S39065), with a proved reduction to TG$'$ (S39066): AT$_3$, a polynomially conditioned optimal decomposition at height 3. It is the exact form of what the norm route needs. It is **not** smaller than known targets.

## 0 Inputs read

- Round 59: `00-brief-wave2.md`, `00-brief.md`, `README.md` (full); `01-linear-merge-law.md` (full: LC S38600, LK S38604, S38605–S38609, S38613); `02-entangled-regime.md` (full: S38640–S38647, mod-4 wall S38645); `08-referee-02.md` (status lines 1–23 only, after the coordinator's update); `cards-05/S38761` (PBIL, full).
- Round 58: `08-referee-03.md` (full: RB, S38331(iii), generalized RB with $q_\phi$, S38500); `01-near-full-rigidity.md` (full: S38250–S38257); `02-tower-across-heights.md` lines 1–40 and 60–127 (S38290, S38294–S38300, PG$_\theta$, TG$''$).
- Round 57: `cards-16/S38190` (TG$'$, full).
- Ledger: `TEMPLATE.md`; `INDEX.md` rows 1–150 (S0001–S0206). Relevant rows: **S0032** ($F(W_n)=\frac9{4n}$, refereed), S0109, S0125, **S0134** ($f_4$ is the mod-4 sieve vector; multiplicativity of $\chi$ on its powers is open), S0182. Card files not opened. The rest of INDEX was not scanned (no Grep), so round-7 and round-51 cards are cited only as the brief states them.
- Not used: the private folders.

The coordinator's update is taken into account in §1.2 and §1.6. Referee 08 found $\chi(f_4)=2$ and $\chi(W_3\otimes\Psi)\le\chi(W_4\otimes\Psi)\le\chi(f_4\otimes\Psi)$. So the mod-4 wall is a *calibration*, not an obstruction.

## 1 Claims

### 1.1 Setting; the contraction norm (PROVED, NORM-BASED; S39060)

**Notation.** $C$ is the new block ($m$ qubits), $R$ the rest, $W=W_m$, $\Phi=W\otimes\Psi$, $g=\chi(\Psi)$, $\chi_j=\chi(W_m^{\otimes j})$. Hats denote normalized vectors.
- Atomic norm: $\|v\|_\xi=\min\{\sum|a_k|:v=\sum_ka_k\hat s_k\}$ over normalized stabilizer states $\hat s_k$.
- Extent: $\xi(v)=\|v\|_\xi^2/\|v\|^2$. Fidelity: $F(v)=\max_s|\langle\hat s|\hat v\rangle|^2$.
- Duality inequality: $|\langle u|\hat v\rangle|\le\|u\|_\xi\sqrt{F(v)}$, by the triangle inequality.

For a vector $\phi$ on $C$ the **contraction norm** is
$$\nu(\phi)=\sup_{R,\ \hat t}\ \big\|(\langle\hat\phi|_C\otimes I_R)\,\hat t\big\|_\xi ,$$
with the supremum over normalized stabilizer states $\hat t$ on $C\cup R$. Taking $\hat t=\hat s\otimes\hat r$ gives $\nu(\phi)^2\ge F(\phi)$.

**Lemma A.** For all $\phi$ on $C$, $\phi'$ on $C'$, and $\Psi$ on $R$:
- (i) $F(\phi\otimes\Psi)\le\nu(\phi)^2F(\Psi)$;
- (ii) $\xi(\phi\otimes\Psi)\ge\xi(\Psi)/\nu(\phi)^2$;
- (iii) $F(\phi\otimes\Psi)\ge F(\phi)F(\Psi)$ and $\xi(\phi\otimes\Psi)\le\xi(\phi)\xi(\Psi)$;
- (iv) $\nu(\phi\otimes\phi')\le\nu(\phi)\nu(\phi')$.

*Proof.*
- (i) Write $s_x=\langle x|_Cs$. Then $\langle\hat s|\hat\phi\otimes\hat\Psi\rangle=\sum_x\hat\phi(x)\langle\hat s_x|\hat\Psi\rangle=\langle(\langle\hat\phi|_C\otimes I)\hat s\,|\,\hat\Psi\rangle$. Apply the duality inequality.
- (ii) Take $\hat\phi\otimes\hat\Psi=\sum_tc_t\hat t$ with $\sum|c_t|=\sqrt{\xi(\phi\otimes\Psi)}$ and apply $\langle\hat\phi|_C$. This gives $\hat\Psi=\sum_tc_t\langle\hat\phi|_C\hat t$, so $\|\hat\Psi\|_\xi\le\nu(\phi)\sqrt{\xi(\phi\otimes\Psi)}$.
- (iii) Product states and tensor products of decompositions.
- (iv) $\langle\hat\phi\otimes\hat\phi'|=\langle\hat\phi|_C\circ\langle\hat\phi'|_{C'}$. By the triangle inequality each factor multiplies the atomic norm of any vector by at most its $\nu$. $\square$

**Lemma B ($W$).** For $m\ge3$, $\nu(W_m)=\frac3{2\sqrt m}$.

*Proof.* Let $\hat t$ be a normalized stabilizer state on $C\cup R$, with $C$-support flat $P_t$ of dimension $d$.
- Its slices $\hat t_x$, $x\in P_t$, are nonzero stabilizer vectors of equal norm $2^{-d/2}$: $|\hat t|$ is constant on its support, which is a flat whose projection to $C$ has fibres of equal size.
- The unit vectors are affinely independent, so $P_t$ contains $n_t\le d+1$ of them.
- So $\langle\hat W|_C\hat t=m^{-1/2}\sum_{i\in S_t}\hat t_{e_i}$ has atomic norm at most $(d+1)2^{-d/2}m^{-1/2}$. The values of $(d+1)2^{-d/2}$ are $1,\sqrt2,\frac32,\sqrt2,\frac54,\dots$, with maximum $\frac32$ at $d=2$.
- Equality holds for the plane state on $\{e_a,e_b,e_c,e_a+e_b+e_c\}$ with $R=\emptyset$, which gives $F(W_m)\ge\frac9{4m}$; this is ledger S0032. $\square$

**Corollary C.** For $m\ge3$ and every $\Psi\ne0$:
- $F(W_m\otimes\Psi)=\frac9{4m}F(\Psi)$, and $F(W_m^{\otimes j})=(\frac9{4m})^j$;
- $\frac{4m}9\xi(\Psi)\le\xi(W_m\otimes\Psi)\le\frac{m+1}2\xi(\Psi)$, and $\xi(W_m^{\otimes j})\ge(\frac{4m}9)^j$.

*Proof.* Lemma A(i),(iii) with Lemma B gives the fidelity; Lemma A(ii) gives the extent lower bound. Pair states give $\xi(W_m)\le\frac{((m-1)/\sqrt2+1)^2}m\le\frac{m+1}2$ for odd $m$, using $\sqrt2(m-1)+1\le\frac{3m-1}2$, and $\frac m2$ for even $m$. Then apply A(iii). $\square$

**Lemma D ($T$).** $\nu(T)=\cos\frac\pi8$. Hence $F(T\otimes\Psi)\le\cos^2\frac\pi8\,F(\Psi)$, $F(T^{\otimes k})=\cos^{2k}\frac\pi8$, and $\nu(T^{\otimes k})\le\cos^k\frac\pi8$.

*Proof.* Let $\hat t$ be a stabilizer state on $\{c\}\cup R$.
- If $\hat t$ is a product $\hat u\otimes\hat r$, the image has norm $|\langle\hat T|\hat u\rangle|\le\cos\frac\pi8$ (the six one-qubit states).
- Otherwise $\hat t_1=\mu P\hat t_0$, with $\|\hat t_b\|=2^{-1/2}$, $P$ a Pauli and $\mu^4=1$. Then $\langle\hat T|\hat t=\frac12(I+\alpha P)\hat t_0'$, with $\hat t_0'$ normalized and $\alpha=\bar\omega\mu$ an odd eighth root of unity.
- If $P\hat t_0'=\pm\hat t_0'$, then $\hat t$ would be a product. Otherwise $\hat t_0'=a_++a_-$ with $a_\pm=\frac12(I\pm P)\hat t_0'$ stabilizer vectors of norm $2^{-1/2}$.
- So the atomic norm is at most $\frac1{2\sqrt2}(|1+\alpha|+|1-\alpha|)=\frac{\cos(\pi/8)+\sin(\pi/8)}{\sqrt2}=\cos\frac\pi8$.

Equality: $\hat t=|{+}\rangle$. The rest follows from Lemma A. $\square$

**Reading.** $\nu$ is the large-$m$ scalar in operator form. Contracting the new block with $\hat W$ shrinks the atomic norm of *every* stabilizer state by $\frac3{2\sqrt m}$; contracting with $\hat T$ shrinks it by only $\cos\frac\pi8\approx0.92$.

The proof of Lemma B uses only that $\mathrm{supp}\,W_m=E$ is affinely independent, i.e. **the vanishing of $W_m$ at every non-unit point, all weights at once**. The maximizers are weight-$\le3$ planes, but the bound reads all weights. This is why $f_4$, which is nonzero at weights $5,9,\dots$, fails it (§1.2).

### 1.2 The scalars of $f_4$ (PROVED; S39061)

Let $f_4=\sum_{|x|\equiv1\,(4)}|x\rangle$, the mod-4 sieve vector of ledger S0134. Put $s_1=\sum_{|x|\text{ odd}}|x\rangle$ and $s_2=\sum_{|x|\text{ odd}}i^{|x|-1}|x\rangle=-i\,S^{\otimes m}s_1$; both are stabilizer states with norm$^2$ $2^{m-1}$.

**Lemma E.**
- (a) $f_4=\frac12(s_1+s_2)$, because $1+i^{|x|-1}$ is $2$ for $|x|\equiv1$ and $0$ for $|x|\equiv3\pmod4$. So $\chi(f_4)\le2$, with equality for $m\ge3$ (restrict $m-3$ qubits to $\langle0|$ to get $W_3$). Referee 08 found the same.
- (b) $N_1:=\|f_4\|^2=\frac14\sum_{k=0}^3i^{-k}(1+i^k)^m=2^{m-2}+2^{m/2-1}\sin\frac{m\pi}4$. Checks: $m=1,3,5$ give $1,3,6$.
- (c) $F(f_4)\ge|\langle\hat s_1|\hat f_4\rangle|^2=\frac{N_1}{2^{m-1}}=\frac12+2^{-m/2}\sin\frac{m\pi}4\ge\frac12-2^{-m/2}$.
- (d) $\xi(f_4)\le\frac{2^{m-1}}{N_1}\to2$, and $\nu(f_4)\ge\sqrt{F(f_4)}\to\frac1{\sqrt2}$ or more.
- (e) Fix a Lagrangian $S$, so that the $2^m$ stabilizer states with Lagrangian $S$ form an orthogonal basis. Then $\Pr[\sigma\perp f_4\mid S]\ge1-2^{-k_1}-2^{-k_2}$, where $k_b=\dim(S\cap L_b)$ and $L_b$ is the Lagrangian of $s_b$.

*Proof.* (a), (b) are as displayed, with $(1-1)^m=0$ for $k=2$. (c), (d) follow from (a). (e) $s_b$ has nonzero overlap with exactly the $2^{m-k_b}$ basis states whose sign character agrees with that of $s_b$ on $S\cap L_b$ (S38331(i)), and $\langle\sigma|f_4\rangle\ne0$ requires one of these. $\square$

So $f_4$ has constant fidelity, extent and contraction norm, while $W_m$ has $F=\frac9{4m}$. **Every fidelity or extent scalar distinguishes $W_m$ from $f_4$**, and the bound $\nu(W_m)^2=\frac9{4m}$ is exactly the norm shadow of the vanishing that $f_4$ violates at weights $5,9,\dots$ (§1.1 Reading).

An unconditional constant lower bound on $\Pr[\sigma\perp f_4]$ is not proved here; referee 08 exhibits one bra killing $f_4$ but not $W_m$. This is not needed below.

**Calibration after referee 08.** $\chi(W_3\otimes\Psi)\le\chi(W_4\otimes\Psi)\le\chi(f_4\otimes\Psi)$. So growth under $f_4$ is implied by growth under $W_3$ (a $\lambda(3)$-type statement), and an argument reading weights $\le4$ must also prove $f_4$-growth.

A scalar law triggered by $\nu(\phi)^2\le c/m$ (or $F(\phi)\le c/m$) applies neither to $f_4$ nor to $W_3$, since $F(W_3)=\frac34$. So it is never asked to prove these bounded-block statements. Scalar laws therefore meet the heredity requirement of S38641 (use $\omega(1)$ units at once) automatically: $\nu(W_l)$ is small only for large $l$.

### 1.3 Scalars that are not W-inputs; Born-weighted RB (PROVED; S39062)

**(a) Orthogonality.** Put $q_\phi=\Pr_\sigma[\langle\sigma|\phi\rangle\ne0]$. Then $q_T=1$, since $T$ is orthogonal to none of the six one-qubit stabilizer states, while $q_{W_m}\ge1-\frac{40}m$ (S38331(iii)). So any law $\chi(\phi\otimes\Psi)\ge h(q_\phi)\chi(\Psi)$ with $h(1)>1$ is refuted by $\chi(T\otimes T)=\chi(T)$. The orthogonality scalar is a *weakness* of $W$ relative to $T$. RB uses it only to show that contraction keeps rank $g$.

**(b) Born-weighted RB (Theorem RB$^{\rm w}$).** Let $\phi\ne0$ be on $C$, $\Psi\ne0$ on $R$, and $T$ any decomposition of $\phi\otimes\Psi$. For a term $t$, let $(L_t,\chi_t)$ be its signed $C$-local group. Let $S$ be a uniform Lagrangian of $C$, and $\Pi_{J,\chi}$ the projector onto the joint eigenspace of the signed group $(J,\chi)$. Then
$$|T|\ \ge\ \chi(\Psi)+\sum_{t\in T}p^\phi_t,\qquad p^\phi_t=1-\mathbb E_S\big\|\Pi_{S\cap L_t,\chi_t}\hat\phi\big\|^2 .$$
There is no loss term, for every $\phi$.

*Proof.*
- For fixed $S$, the $2^m$ stabilizer states $\sigma_{S,\lambda}$ (one per sign character $\lambda$) form an orthogonal basis. Draw $S$ uniformly, then $\lambda$ with probability $|\langle\hat\sigma_{S,\lambda}|\hat\phi\rangle|^2$; these weights sum to $1$.
- Almost surely $\langle\sigma|\phi\rangle\ne0$, so $\langle\sigma|_C(\phi\otimes\Psi)=\langle\sigma|\phi\rangle\Psi$ is a combination of the surviving $\langle\sigma|_Ct$. Hence $N(\sigma)\ge g$, and taking expectations gives $|T|-\sum_t\Pr[\langle\sigma|_Ct=0]\ge g$.
- By S38331(i), $t$ survives iff $\lambda$ agrees with $\chi_t$ on $J=S\cap L_t$. The surviving $\sigma_{S,\lambda}$ span exactly the joint eigenspace of $(J,\chi_t)$, so the survival weight is $\|\Pi_{J,\chi_t}\hat\phi\|^2$. $\square$

Sanity checks:
- For $\phi$ a stabilizer state and a product decomposition $\{\phi\otimes\psi_t\}$: $\hat\phi$ lies in every such eigenspace, so $p=0$ and the bound is equality.
- For $T\otimes T=t_1+\omega t_2$: $L_t=0$, $\Pi=I$, $p=0$, and $2\ge2$.

Reading. RB's large-$m$ scalar $\Pr[\sigma\perp W]\le\frac{40}m$ can be removed entirely. What depends on $W$ is the per-term rate $p^W_t$, through projections of $\hat W$ onto the local codes. The Born distribution is a distribution on $C$-stabilizer states fixed before $T$, so the per-term sharpness S38334 (rate $\le2^{-r_t}$ for a worst-case term) and the linear barrier S38605(d) apply verbatim. RB$^{\rm w}$ does not bite on near-magic skeletons, for the same reason RB does not.

**(c) Moments.** Stabilizer states form a projective $3$-design (literature: Kueng–Gross, Webb, Zhu; not re-derived). So for $k\le3$, $\mathbb E_\sigma|\langle\hat\sigma|\hat\phi\rangle|^{2k}=k!\big/\prod_{i=0}^{k-1}(2^m+i)$ for every unit $\phi$. **Second and third moments of $\langle\sigma|W_m\rangle$ carry no information about $W_m$.**

The fourth moment depends on $\phi$ through $P_4(\phi)=2^{-m}\sum_P\langle\hat\phi|P|\hat\phi\rangle^4$ (literature: Gross–Nezami–Walter; not re-derived). By hand:
- $P_4(W_m)=\frac{7m-6}{m^3}$. The $Z$-strings $Z^a$ give $\langle Z^a\rangle=1-\frac{2|a|}m$ and contribute $\frac{3m-2}{m^3}$, since $\mathbb E(\sum_{i\le m}\epsilon_i)^4=3m^2-2m$. The strings with $X$-part $e_i+e_j$ have $|\langle\cdot\rangle|\in\{0,\frac2m\}$, each value $\frac2m$ on half of the $2^m$ $Z$-parts, and contribute $\frac{4(m-1)}{m^3}$.
- $P_4(T)=\frac34$.

$P_4$ is exactly multiplicative under $\otimes$, so it is a *pinned* scalar in the sense of §1.4.

### 1.4 Pinning barrier: amplitude accounting at the tower (PROVED, NORM-BASED; S39063)

**Frame lemma.** Let $T$ be linearly independent normalized stabilizer states with Gram matrix $G$, and let $\hat\varphi\in\mathrm{span}\,T$ be a unit vector. Then
- (i) $|T|\ge\lambda_{\min}(G)/F(\varphi)$;
- (ii) $|T|\ge\lambda_{\min}(G)\,\xi(\varphi)$, which is stronger since $\xi\ge1/F$.

*Proof.* Let $A$ be the matrix with columns $\hat t$.
- (i) $\sum_t|\langle\hat t|\hat\varphi\rangle|^2=\langle\hat\varphi|AA^*|\hat\varphi\rangle\ge\lambda_{\min}(G)$, because $\hat\varphi\in\mathrm{range}A$ and $AA^*$ on its range has the spectrum of $G=A^*A$. The left side is $\le|T|F(\varphi)$.
- (ii) $\hat\varphi=Ac$ gives $\|c\|^2\le1/\lambda_{\min}$, and $\sqrt{\xi}\le\|c\|_1\le\sqrt{|T|}\,\|c\|$. $\square$

This is the amplitude accounting $\chi\ge\lambda_{\min}\xi$ of the brief.

**Theorem P.** Let $m\ge3$, $F_j=F(W_m^{\otimes j})=(\frac9{4m})^j$, and $\theta(\varphi)=1/(F(\varphi)\chi(\varphi))$.
- (a) *Exponential conditioning decay.* Every independent decomposition $T$ of $W_m^{\otimes j}$ has $\lambda_{\min}(G_T)\le|T|(\frac9{4m})^j$. While $\chi_j<m^{2+\epsilon}$, every optimal one has $\lambda_{\min}\le m^{2+\epsilon}(\frac9{4m})^j$. At $j\asymp\log m$ this is $m^{-\Omega(\log m)}$: quasi-polynomially small in the number of terms.
- (b) *Exact restatement.* For every $\Psi$ and $\ell\ge1$,
$$\frac{\chi(W_m^{\otimes\ell}\otimes\Psi)}{\chi(\Psi)}=\Big(\frac{4m}9\Big)^\ell\frac{\theta(\Psi)}{\theta(W_m^{\otimes\ell}\otimes\Psi)} .$$
So TG$'$ ($\ell=1$), TG$''$ ($\ell=\lceil m^\theta\rceil$) and PG$_\theta$ are *equivalent*, with the same constants, to bounds $\theta_{j+\ell}\le(\frac{4m}9)^\ell\theta_j/(1+\delta)$ (with the cap). With $\xi$ in place of $1/F$ the identity holds up to the factor $(\frac{9(m+1)}{8m})^\ell$ (Corollary C).
- (c) *Certificates are TG$'$ at stalls.* Call an optimal $T$ of $W_m^{\otimes(j+1)}$ an *amplitude certificate* if $\lambda_{\min}(G_T)\ge(1+\delta)\chi_jF_{j+1}$. If one exists, then $\chi_{j+1}\ge(1+\delta)\chi_j$ by (i). At a stall step ($\chi_{j+1}<(1+\delta)\chi_j$), (a) shows that none exists. At a growth step, existence asks in addition for amplitude tightness $\tau_{j+1}:=\lambda_{\min}/(\chi_{j+1}F_{j+1})\ge(1+\delta)\chi_j/\chi_{j+1}$. So "a certificate at every step" is TG$'$ plus a high-step part: the pattern of S38721.
- (d) *Relative conditioning does not escape (c).* Let $\Lambda_j=\max_{T\text{ optimal}}\lambda_{\min}(G_T)$ and $\tau_j=\Lambda_j/(\chi_jF_j)\in(0,1]$. Then exactly
$$\frac{\chi_{j+1}}{\chi_j}=\frac{4m}9\cdot\frac{\Lambda_{j+1}}{\Lambda_j}\cdot\frac{\tau_j}{\tau_{j+1}} .$$
A law $\Lambda_{j+1}\ge\kappa\Lambda_j$ gives only $\chi_{j+1}\ge\frac{4m\kappa}9\tau_j\chi_j$. This is useful only if $\kappa>\frac{9(1+\delta)}{4m\tau_j}\ge\frac{9(1+\delta)}{4m}$. That needs conditioning to degrade by *less* than the fidelity factor, *and* a lower bound on $\tau_j$, which is an amplitude certificate at height $j$.

*Proof.* (a) Frame lemma (i) with $F_j$ from Corollary C. (b) Divide $\chi=1/(F\theta)$ at both heights and use $F(W_m^{\otimes\ell}\otimes\Psi)=(\frac9{4m})^\ell F(\Psi)$, which is exact. (c) (i) and (a). (d) Substitute $\chi=\Lambda/(\tau F)$ at both heights. $\square$

**Reading.**
- The W-input of every amplitude argument is pinned: per block it is exactly the factor $\frac{4m}9$ (fidelity), or $\frac{4m}9$ to $\frac{m+1}2$ (extent), or $P_4(W_m)$ (fourth moment), independent of $\Psi$ and of the decomposition.
- What remains is the conditioning ratio, and (b) shows it *is* the rank ratio.
- Round 7's cap (no target-independent conditioning bound) is thus sharpened for the tower: **any** conditioning statement strong enough to give growth is TG$'$ at stall steps by (c), or needs certificates at both heights by (d). The barrier does not depend on the span, so it covers near-magic skeleton spans in particular. On them the conditioning is free, as for $\mathrm{span}\{TT,ZT\,ZT\}$ (orthonormal, §1.6).
- Round 51's phenomenon is forced here: by Corollary C and (a), any stall world has restricted extent $\ge(\frac{4m}9)^j$ at polynomial rank.

### 1.5 Transfer barrier: $\Theta(\log m)$ T-qubits carry the same scalars (PROVED, NORM-BASED; S39064)

**Theorem Q.** Put $c_T=\log_2(1/\cos^2\frac\pi8)\approx0.2284$. Take $k(m)$ as the larger of $\lceil\log_2(\frac{4m}9)/c_T\rceil$ (about $4.38\log_2m$) and $\lceil\log_2(\frac{m^3}{7m-6})/\log_2\frac43\rceil$. Then $\phi_m=T^{\otimes k(m)}$ satisfies
$$\nu(\phi_m)^2\le\tfrac9{4m}=\nu(W_m)^2,\quad F(\phi_m)\le F(W_m),\quad\xi(\phi_m)\ge\tfrac{4m}9,\quad P_4(\phi_m)\le P_4(W_m).$$
Let $\mathcal L$ be any statement of the form: *there are $\delta,\epsilon>0$ and $m_0$ such that for all $m\ge m_0$, every $\phi$ whose scalars from the list $(\nu^2,F,1/\xi,P_4)$ are at most those of $W_m$, and every $\Psi$ with $\chi(\Psi)<m^{2+\epsilon}$, satisfy $\chi(\phi\otimes\Psi)\ge(1+\delta)\chi(\Psi)$.* Then $\mathcal L$ implies $\chi(T^{\otimes N})\ge2^{c\sqrt N}$ for all large $N$, with $c=c(\delta,\epsilon)>0$.

*Proof.*
- Scalars: Lemma D gives $\nu(\phi_m)^2\le\cos^{2k}\frac\pi8\le\frac9{4m}$; also $F\le\nu^2$ and $\xi\ge1/F$; and $P_4(T^{\otimes k})=(\frac34)^k$.
- Iteration: apply $\mathcal L$ with $\phi=\phi_m$ and $\Psi=T^{\otimes ik}$. This gives $\chi(T^{\otimes(i+1)k})\ge\min\{(1+\delta)\chi(T^{\otimes ik}),m^{2+\epsilon}\}$, using that $n\mapsto\chi(T^{\otimes n})$ is nondecreasing ($\langle0|$ on one qubit is admissible).
- After $s=\lceil(2+\epsilon)\log_2m/\log_2(1+\delta)\rceil$ steps, $\chi(T^{\otimes sk})\ge m^{2+\epsilon}$, with $sk\le C(\log_2m)^2$.
- For given $N$, take the largest $m$ with $s(m)k(m)\le N$. Then $\log_2m\ge c'\sqrt N$ and $\chi(T^{\otimes N})\ge2^{(2+\epsilon)c'\sqrt N}$. $\square$

**Reading.**
1. Scalar-wise, what large $m$ buys is exactly what $\Theta(\log m)$ T-gates buy. The ranks differ: $\chi(\phi_m)\le2^{0.3963k}=O(m^{1.74})$ (S0006), against $\chi(W_m)=\lceil m/2\rceil$. So the scalars do not determine rank.
2. A law whose W-input is only pinned scalars, and which is uniform in the base, proves a $2^{\Omega(\sqrt N)}$ bound for $T$. That is far beyond S0023, and circular in the sense of round 58 (`00-brief.md`, risks). This holds without any T-tower structure.
3. A viable scalar law must therefore restrict the base to the W-tower (or use W-structure beyond the scalars). There, by Theorem P(b), the scalar contributes the known factor $\frac{4m}9$ and the rest is the rank ratio.
4. Not covered: laws whose trigger also asks $q_\phi\ge1-\frac cm$. The orthogonality probability of $T^{\otimes k}$ is not computed here; $q_T=1$ at $k=1$. By RB$^{\rm w}$ (§1.3(b)) the known laws do not need $q$.

### 1.6 Calibration: $T\otimes T$, $T^{\otimes6}$, $f_4$, $W_m\otimes W_m$

All claims of §1.1–1.5 were tested by hand on the following cases.

- **$T\otimes T$** ($m=1$, $\chi=2$).
  - $F=\cos^4\frac\pi8\approx0.729$ (Lemma D).
  - Optimal span $\mathrm{span}\{t_1,t_2\}$ with $t_1\perp t_2$ (S38608), so $\lambda_{\min}=1$, and the frame lemma gives $2\ge1/0.729=1.37$. Amplitude tightness is $\tau=\frac1{2\cdot0.729}\approx0.69$: amplitude accounting is nearly tight, yet there is no growth. Conditioning is free on this near-magic skeleton.
  - RB$^{\rm w}$: $2\ge2+0$.
  - No scalar law is triggered: $\nu(T)^2=0.854>\frac9{4m}$ for every block size $m\ge3$ a law could ask for.
- **$T^{\otimes6}$** ($\chi(T^{\otimes6})=\chi(T^{\otimes5})=6$, S0011).
  - $F(T^{\otimes6})=\cos^{12}\frac\pi8\approx0.387$, so the frame lemma gives $\lambda_{\min}\le6\cdot0.387$: no constraint.
  - The one-qubit step $T\otimes T^{\otimes5}$ has a factor $\cos^2\frac\pi8$ fidelity drop with zero rank growth. By Theorem P(b), with $T$ in place of $W_m$, $\theta$ grows by exactly $1/\cos^2\frac\pi8$ there. This is a stall in $\theta$-form, as it must be.
- **$f_4$.** $F(f_4)\ge\frac12-2^{-m/2}$ (Lemma E), so no scalar law of §1.5 is triggered by $f_4$. $f_4$-growth is a $W_3$-type statement (referee 08), which a scalar route is not asked to prove. Nothing false is implied.
- **$W_m\otimes W_m$** ($j=1$; TG$'$ is known by S37700).
  - The product of pair decompositions is orthonormal, so $\lambda_{\min}=1$ and $\tau\ge\frac{(4m/9)^2}{\lceil m/2\rceil^2}\approx\frac{64}{81}$ if it is optimal.
  - If $\chi_2\ll m^2/4$ (only $m^{6/5-o(1)}$ is known), Theorem P(a) forces $\lambda_{\min}\le\chi_2(\frac9{4m})^2\ll1$ for every optimal decomposition.
  - At $j=1$ the amplitude route proves TG$'$ iff some optimal decomposition of $W_m^{\otimes2}$ has $\lambda_{\min}\ge(1+\delta)\lceil\frac m2\rceil(\frac9{4m})^2\approx\frac{2.53(1+\delta)}m$, which is Theorem P(c). That is a certificate statement about unknown optimal decompositions. It is not known, although TG$'$ at $j=1$ is.

### 1.7 Outcome

No growth law with a large-$m$ scalar as W-input was found that bites on near-magic skeleton spans. The reason is proved.
- Each scalar is either **not W-specific** (orthogonality: $T$ beats $W$; moments of order $\le3$ are state-independent) or **pinned**. Fidelity, extent, contraction norm and $P_4$ change by a fixed factor per block, for every base (Corollary C, §1.3(c)).
- A pinned scalar enters amplitude accounting only as a known factor. The remainder is the conditioning ratio, which equals the rank ratio exactly (Theorem P(b)).
- Conditioning certificates are TG$'$ at stall steps (P(c)), and relative conditioning laws need certificates at both heights (P(d)).
- Scalar laws uniform in the base are circular: they would give $2^{\Omega(\sqrt N)}$ bounds for $T$ (Theorem Q).

The one per-term place where $W$'s structure enters a norm law is the Born-weighted kill rate $p^W_t=1-\mathbb E_S\|\Pi_{S\cap L_t}\hat W\|^2$ of RB$^{\rm w}$. It is a kill rate, so S38334 and S38605(d) cap it on entangled terms.

## 2 Obstruction

**What is open on this route.** By Theorem P(b), the scalar route has no open statement smaller than the rank statements themselves, PG$_\theta$ (S38299) and PBIL (S38761): in fidelity form they are *identical*. What a norm proof would have to supply beyond them is a conditioning certificate. Its sharpest form at bounded height is the following.

**Conjecture AT$_3$ (amplitude-tight optimal decomposition at height 3; S39065).** There are $C\in[0,\frac12)$ and $m_0$ such that for every $m\ge m_0$ some optimal decomposition $T$ of $W_m^{\otimes3}$, with normalized terms, has $\lambda_{\min}(G_T)\ge\chi(W_m^{\otimes3})^{-C}$.

**Reduction (PROVED; S39066).** AT$_3$ implies TG$'$ (S38190), hence S0023 by S38191.

*Proof.*
- By the frame lemma, $\chi_3\ge\lambda_{\min}/F_3\ge\chi_3^{-C}(\frac{4m}9)^3$, so $\chi_3\ge(\frac{4m}9)^{3/(1+C)}$.
- Fix $\epsilon\in(0,1]$ with $\epsilon<\frac3{1+C}-2$. Then $\chi_3\ge m^{2+\epsilon}$ for large $m$.
- For $j\ge2$: $\chi_{j+1}\ge\chi_3\ge m^{2+\epsilon}$, by monotonicity in $j$ (contract a block with $\langle e_1|$).
- For $j=1$: $\chi_1=\lceil\frac m2\rceil\le m^{4/3}2^{-C'\sqrt{\log m}}$ for large $m$, so S37700 gives $\chi_2\ge(1+\delta)\chi_1$ for any fixed $\delta$ (round 58 Theorem 1.6 at $\ell=1$ gives $\delta=1$).
- So TG$'$ holds with that $\delta$, this $\epsilon$, and $m_0$ large. $\square$

**Restatement checks.**
1. *Not smaller than known targets.* AT$_3$ implies HT$_3$: $\chi(W_m^{\otimes3})\ge m^{2+\epsilon}$ for large $m$, the height-three statement of S38192, which already implies TG$'$ by the same proof. AT$_3$ is HT$_3$ plus a conditioning witness, so it is **not progress** in the brief's sense. It is carded only as the exact requirement of the norm route, so that no later round re-proposes a weaker-looking amplitude target.
2. *Not a stall witness in disguise.* It is a single-height absolute statement. Its relative form is excluded by Theorem P(c), (d).
3. *Consistent.* If $\chi(W_m^{\otimes3})=\lceil m/2\rceil^3$, products of pair decompositions are optimal and orthonormal, so AT$_3$ holds with $C=0$. If $\chi_3\le m^{2+\epsilon}$, Theorem P(a) gives $\lambda_{\min}\le m^{2+\epsilon}(\frac9{4m})^3=O(m^{\epsilon-1})$ for every optimal decomposition, so AT$_3$ fails, as it must.
4. *Round-7 cap respected.* AT$_3$ is target-specific. It claims nothing about general stabilizer spans, where conditioning can be exponentially bad.
5. *$T$-analogue.* "Optimal decompositions of $T^{\otimes n}$ with $\lambda_{\min}\ge\chi^{-C}$" would give $\chi(T^{\otimes n})\ge(\cos\frac\pi8)^{-2n/(1+C)}$, an exponential bound. It is not refuted by $T^{\otimes2}$ ($\lambda_{\min}=1$). It is circular as a route to the goal.

**Where a large-$m$ scalar could still help.** Only jointly with the exact vanishing used as linear relations (line 11), or with the slice structure of a specific span. For example, a bound on $\sum_tp^W_t$ for spans whose terms have near-full $C$-support uses $\|\Pi_J\hat W\|^2$, which depends on all weights. I found no such bound beyond the kill scale.

## Hand-back

Line 12 (large-$m$ scalars), `attacks/round59-bk-star/12-large-m-scalars.md`. No growth law found; TG$'$, PBIL and PG$_\theta$ are not proved; window unchanged. Everything is NORM-BASED, with no 2-adic depth.

- PROVED (S39060): contracting the new block with $\hat W_m$ shrinks the atomic norm of every stabilizer state by $\nu(W_m)=\frac3{2\sqrt m}$. The proof reads the vanishing at all weights.
  - So $F(W_m\otimes\Psi)=\frac9{4m}F(\Psi)$ exactly for every $\Psi$, and $\xi(W_m\otimes\Psi)\in[\frac{4m}9,\frac{m+1}2]\xi(\Psi)$.
  - Also $\nu(T)=\cos\frac\pi8$ and $F(T^{\otimes k})=\cos^{2k}\frac\pi8$.
  - $F(W_m)=\frac9{4m}$ itself is ledger S0032.
- PROVED (S39061): $f_4=\frac12(s_1+s_2)$ with $s_1,s_2$ odd-coset stabilizer states, so $\chi(f_4)=2$. $F(f_4)\ge\frac12-2^{-m/2}$ and $\xi(f_4)\le2+o(1)$, so every fidelity or extent scalar separates $W_m$ from $f_4$. Consistent with referee 08: scalar laws are never asked to prove $f_4$- or $W_3$-growth.
- PROVED (S39062): the orthogonality scalar is not a W-input.
  - $q_T=1$, so $q$-monotone laws are refuted by $T\otimes T$.
  - Born-weighted RB: $|T|\ge\chi(\Psi)+\sum_t(1-\mathbb E_S\|\Pi_{S\cap L_t}\hat\phi\|^2)$ with no loss term, for every block state $\phi$. It is capped by S38334.
  - Moments of order $\le3$ are state-independent (3-design). $P_4(W_m)=\frac{7m-6}{m^3}$ is multiplicative.
- PROVED barrier (S39063, pinning):
  - Every independent decomposition of $W_m^{\otimes j}$ has $\lambda_{\min}\le|T|(\frac9{4m})^j$.
  - $\chi$-ratio $=\frac{4m}9\times\theta$-ratio exactly, with $\theta=1/(F\chi)$. So relative fidelity laws are TG$'$/TG$''$/PG$_\theta$ verbatim.
  - Amplitude certificates are TG$'$ at stall steps, and relative conditioning laws need certificates at both heights.
  - It is span-independent, hence blind to near-magic skeletons (on $\mathrm{span}\{TT,ZT\,ZT\}$, $\lambda_{\min}=1$).
- PROVED barrier (S39064, transfer): $T^{\otimes k}$ with $k\approx4.4\log_2m$ matches $\nu$, $F$, $\xi$ and $P_4$ of $W_m$. So a scalar-only growth law uniform in the base gives $\chi(T^{\otimes N})\ge2^{c\sqrt N}$, which is circular.
- OPEN (S39065, Conj AT$_3$): some optimal decomposition of $W_m^{\otimes3}$ has $\lambda_{\min}\ge\chi^{-C}$, $C<\frac12$. PROVED reduction S39066: AT$_3\Rightarrow$TG$'\Rightarrow$S0023. Restatement check: AT$_3$ is stronger than the height-three bound $\chi(W_m^{\otimes3})\ge m^{2+\epsilon}$ (S38192), so it is **not progress**. It records what the norm route needs; there is no smaller open statement on this route than PG$_\theta$/PBIL.
- Cards in `attacks/round59-bk-star/cards-12/`:
  - `S39060-contraction-norm-of-W-m-is-3-over-2-root-m-fidelity-exactly-multiplicative-extent-pinned.md`
  - `S39061-f4-is-half-the-sum-of-two-odd-coset-stabilizer-states-rank-2-constant-fidelity.md`
  - `S39062-orthogonality-and-low-moments-are-not-W-inputs-born-weighted-RB-has-no-loss-term.md`
  - `S39063-pinning-barrier-amplitude-accounting-on-the-W-tower-is-a-restatement-of-rank-growth.md`
  - `S39064-transfer-barrier-log-m-T-qubits-carry-the-scalars-of-W-m.md`
  - `S39065-Conj-AT3-amplitude-tight-optimal-decomposition-of-W-m-tensor-3.md`
  - `S39066-AT3-implies-TG-prime.md`
- Ids S39067–S39099 are unused. Only INDEX rows 1–150 were scanned; the 3-design and $P_4$-moment facts are cited from the literature, not re-derived.
