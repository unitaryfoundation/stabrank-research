<a id="01-referee"></a>
### 01 Referee of S42229

Fresh-context referee, 2026-12-02. Read: the card, `README.md#01-pauli-support`, and the cards
S0001, S0040, S41400 (statement as quoted in the S42221 dossier), S42222, S42223. Every step
was re-derived from first principles; no computation was used.

**Overall verdict: Correct with minor fixes** (list at the end; none changes the truth of the Statement).

#### Clause 1

**Verdict: Correct.**

*Overlap formula.* Fix Hermitian representatives $R_x$ ($x\in\mathbb F_2^{2n}$). Then
$\rho_\phi=2^{-n}\sum_{h\in G_\phi}\sigma_\phi(h)R_h$, so $\mathrm{tr}(R_x\rho_\phi)=\sigma_\phi(x)$ on $G_\phi$ and
$0$ off it (off $G_\phi=G_\phi^{\perp}$ some element of $G_\phi$ anticommutes with $R_x$). With
$\mathrm{tr}(\rho\rho')=2^{-n}\sum_x\mathrm{tr}(R_x\rho)\mathrm{tr}(R_x\rho')$ one gets
$|\langle\phi|\phi'\rangle|^2=2^{-n}\sum_{h\in H}\sigma_\phi(h)\sigma_{\phi'}(h)$, $H=G_\phi\cap G_{\phi'}$.
That $\sigma_\phi\sigma_{\phi'}$ is a character of $H$: for $h_1,h_2\in H$ (commuting), $R_{h_1}R_{h_2}=\varepsilon R_{h_1+h_2}$
with $\varepsilon=\pm1$ (the product is Hermitian), and the same $\varepsilon$ appears for $\phi$ and $\phi'$,
so it cancels ($\varepsilon^2=1$). Hence the sum is $|H|=2^{n-d}$ or $0$, i.e. $|\langle\phi|\phi'\rangle|^2\in\{2^{-d},0\}$,
nonzero iff the signs agree on $H$. Checked.

*Count.* $R_x\phi'$ has group $G_{\phi'}$ and signs $\sigma_{\phi'}(h)(-1)^{\omega(x,h)}$. So
$\langle\phi|R_x|\phi'\rangle\ne0$ iff $(-1)^{\omega(x,h)}=\sigma_\phi(h)\sigma_{\phi'}(h)$ on $H$. Restriction
$x\mapsto\omega(x,\cdot)|_H$ is a linear surjection $\mathbb F_2^{2n}\to H^*$ (nondegeneracy), with kernel $H^{\perp}$
of size $4^n/2^{n-d}=2^{n+d}$. The target $\sigma_\phi\sigma_{\phi'}$ is a character, i.e. lies in $H^*$, so the
solution set is a coset of $H^\perp$ of size exactly $2^{n+d}$. Sanity: $\phi=\phi'$ gives $G_\phi^\perp=G_\phi$, $2^n$ elements.

Remark: by surjectivity the set is **never** empty, so "empty or" in the Statement is
superfluous (the Statement is still true as written). Optional sharpening for a successor card, not required.

*Covering.* $\langle f|R_x|f\rangle=\sum_{i,j}\bar c_ic_j\langle\phi_i|R_x|\phi_j\rangle$, and
$\langle\phi_j|R_x|\phi_i\rangle=\overline{\langle\phi_i|R_x|\phi_j\rangle}$, so the sets for $(i,j)$ and $(j,i)$ coincide;
if $x$ lies in none of the $\binom{s+1}2$ sets with $i\le j$, every term vanishes. Union bound gives
$N(f)\le\sum_{i\le j}2^{n+d_{ij}}$, with $d_{ii}=0$. Nonvanishing is independent of the choice of phase
representative, so $N(f)$ is well defined. Checked.

#### Clause 2

**Verdict: Correct.**

S41400 defines $\Psi_q(f)=2^{-n}\sum_{a,b}|\langle f|P_{a,b}|f\rangle|^{2q}$ over the $4^n$ Hermitian
$P_{a,b}=i^{a\cdot b}X^aZ^b$; this is the normalisation used. Purity: $\rho=2^{-n}\sum_P\mathrm{tr}(P\rho)P$ gives
$\mathrm{tr}\rho^2=2^{-n}\sum_P\langle P\rangle^2$, so $\sum_P\langle P\rangle^2=2^n$ for unit $f$. With $x_P=\langle P\rangle^2$
supported on $N$ points, Hölder (exponents $q$, $q/(q-1)$) gives $2^n\le(\sum x_P^q)^{1/q}N^{1-1/q}$, hence
$\sum_P|\langle P\rangle|^{2q}\ge2^{nq}N^{1-q}$ and $\Psi_q\ge2^{n(q-1)}N^{1-q}=(2^n/N)^{q-1}$. At $q=1$ both sides are $1$.
Since $q-1\ge0$, inserting $N\le2^n\sum_{i\le j}2^{d_{ij}}$ from clause 1 gives the second sentence. Checked.

#### Clause 3

**Verdict: Correct.**

The $s$ diagonal terms contribute $2^0$ each and the $\binom s2$ off-diagonal ones at most $2^D$, so
$\sum_{i\le j}2^{d_{ij}}\le s+\binom s22^D$. Then $s+\binom s22^D\le s2^D+\frac{s^2-s}22^D=\frac{s^2+s}22^D\le s^22^D$
for $D\ge0$, $s\ge1$. Clause 2 at $q=2$ gives $\Psi_2\ge(s+\binom s22^D)^{-1}\ge s^{-2}2^{-D}$. Checked
(with $D=0$, $s=1$: $\Psi_2\ge1$, correct since $f$ is then a stabilizer state).

#### Clause 4

**Verdict: Correct** (with the convention of clause 3 for $M=1$, see fix 2).

*Relation to $\chi_\delta$.* With $\delta=2^{-\lambda k}$ the hypothesis is $\|P_Vt\|^2\ge1-\delta^2$, $t=T^{\otimes k}$.
Padding the $\phi_j$ to a set of $M$ distinct stabilizer states only enlarges $V$, so $\mathrm{cap}_M(t)\ge1-\delta^2$
and $M\ge\chi_\delta(t)$ by S0040. Checked.

*Distance.* $p=\|P_Vt\|\in[\sqrt{1-\delta^2},1]$, so $p\ge p^2\ge1-\delta^2$, and for $v=P_Vt/p$,
$\|v-t\|^2=2-2\mathrm{Re}\langle v|t\rangle=2-2p\le2\delta^2$. So $\|v-t\|\le\sqrt2\,\delta$. Checked.

*Lipschitz step.* S41400(1) gives $\Psi_2(T^{\otimes k})=(\frac12+\frac14)^k=2^{-\lambda k}$. S42222 at $q=2$ gives
$\Psi_2(v)\le2^{-\lambda k}+8\sqrt2\,2^{-\lambda k}=(1+8\sqrt2)2^{-\lambda k}$, and $1+8\sqrt2\approx12.31<13$. The proof
writes "$\Psi_2(v)<(1+8\sqrt2)2^{-\lambda k}$"; it should be $\le$, harmless since the strict $<13\cdot2^{-\lambda k}$ holds (fix 1).

*Conclusion.* $v\in V$ is a unit vector, $v=\sum_jc_j\phi_j$; dropping zero coefficients leaves $s\le M$
terms whose diameter $D_s$ is at most $D=\max_{i<j\le M}d(\phi_i,\phi_j)$ (if $s=1$, $D_s=0\le D$ for $M\ge2$).
Clause 3: $M^{-2}2^{-D}\le s^{-2}2^{-D_s}\le\Psi_2(v)<13\cdot2^{-\lambda k}$, i.e. $D>\lambda k-2\log_2M-\log_213$. Checked.

*The case $M=1$.* Then $\max_{i<j}$ is over the empty set. This case does occur: $F(T^{\otimes k})=\cos^{2k}\frac\pi8$
is at least $1-(9/16)^k$ for $k=1$ ($0.854\ge0.438$) and $k=2$ ($0.729\ge0.684$), not for $k\ge3$. With the convention
$D=0$ of clause 3 the conclusion reads $0>\lambda k-\log_213$, true for $k\le8$, so the Statement holds; the proof
should say which convention clause 4 uses (fix 2). Not an error in substance.

*Exact variant.* $\Psi_2(T^{\otimes k})=2^{-\lambda k}\ge M^{-2}2^{-D}$ by clause 3 directly (no Lipschitz step), giving
$D\ge\lambda k-2\log_2M$. Here $M\ge2$ automatically since $T^{\otimes k}$ is not a stabilizer state. Checked.
The structure mirrors S42223 (same $v$, same $\sqrt2\epsilon$ bound, same constant $13$), with the error $2^{-\lambda k}$ in
place of $2^{-2m}$; the arithmetic was redone here, not copied.

#### Description and `uses`

**Verdict: Correct, two wording imprecisions.**

- *Degree $2+D/\log_2s$.* $s^{-2}2^{-D}=s^{-(2+D/\log_2s)}$ for $s\ge2$. Correct. The bound is in the number of
  terms $s$, so it gives the S42221 form $\Psi_2\ge A^{-1}\chi^{-C}$ only through a decomposition with $s=\chi(f)$
  (or $s$ polynomial in $\chi$); the paragraph says so only for S42226 (fix 3).
- *Quasi-polynomial.* For $s=\chi$ and $D\le c\log_2^2s$, $\Psi_2\ge2^{-2\log_2s-c\log_2^2s}$; the extra $s^{-2}$ is not
  absorbed by a constant $A$ at the same $c$, so one needs $c$ strictly below the S42226 threshold
  $\frac1{8\log_215}$ (then pick $c<c''<$ threshold). Fix 3. (S42226 is not on this branch; its threshold was taken from the README.)
- *Far pairs.* $|\langle\phi_i|\phi_j\rangle|\le2^{-d_{ij}/2}$ follows from clause 1. "Nearly orthogonal, degree 4" is
  right once the minimum distance is at least $2\log_2s+O(1)$: then the Gram matrix has spectrum in $[\frac12,\frac32]$,
  $\sum_j|\langle\phi_j|f\rangle|^2=\|Gc\|^2\ge\frac14\|c\|^2\ge\frac16$, so $F_S\ge\frac1{6s}$ and $\Psi_2\ge F_S^4$ (S41400(4))
  gives $\Psi_2\ge(6s)^{-4}$. The Remark should state this threshold (fix 4).
- *Clause 4 description.* $\lambda=\log_2\frac43\approx0.41504$; with $M=\mathrm{poly}(k)$ the bound is $0.415k-O(\log k)$. Correct.

*`uses`.* S0001 (stabilizer states, $\chi$, $T$), S0040 ($\chi_\delta$), S41400 ($\Psi_q$, $\Psi_2(T^{\otimes k})$, and
$F_S^4\le\Psi_2$ in the Remark), S42222 (Lipschitz). The overlap formula is proved inline, so no card is needed.
Complete. S42223 is in `related`, which is appropriate since only its argument pattern is reused.

#### Fixes

None affects the Statement; all are to the proof notes or the Description.

1. README clause 4: "$\Psi_2(v)<(1+8\sqrt2)2^{-\lambda k}$" should read "$\le$" (the final strict $<13\cdot2^{-\lambda k}$ stands).
2. README clause 4: say that for $M=1$ (possible only at $k\le2$) the maximum over the empty set is read as $0$,
   the convention of clause 3, and that the conclusion then holds since $\lambda k<\log_213$.
3. Description, first paragraph: the bounds are in $s$, so they apply to decompositions with $s=\chi(f)$ terms in both
   cases; for S42226 the diameter constant must be strictly below $\frac1{8\log_215}$.
4. Remark/Description: "pairwise far" should mean minimum distance at least $2\log_2s+O(1)$ (then $F_S\ge(6s)^{-1}$).
5. Optional: clause 1's set is never empty (the restriction map is onto $H^*$ and the sign product is a character);
   a successor card could drop "empty or". Not needed for correctness.
