# Referee 13 on route 11 (`11-agreement.md`)

**Status (2026-09-27): complete; Hand-back at the end.** Lemma 1.4 is Correct, and I give a short improvement to $2^{-s^{O(s)}}$. No Wrong verdicts. There is one Gap: the second row of the Thm 3.2 table gives only a weaker variant of `03` Thm 6.4. The rest needs wording fixes only.

Verdict scale: **Correct** / **Correct after fixes** / **Gap** / **Wrong**. Notation as in `11`. I re-derived every step below by hand. For comparison I used `attacks/round21-D2/42-scnc-algebraic.md` §25 (Lemma 25.1), its referee `59-referee-r42.md` (Lemma 2.1, $\lambda_{\min}\ge\det G/e$) and `03-cluster.md` §§2, 6.

## 1. Lemma 1.4 (bounded-size SCNC, general): **Correct**

### 1.1 Step-by-step check
1. **Overlaps.**
   - For stabilizer states with unsigned (Lagrangian) groups $S_j,S_l\le\mathbb F_2^{2n}$, $\lvert\langle\sigma_j,\sigma_l\rangle\rvert\in\{0,2^{-k_{jl}/2}\}$ with $k_{jl}=n-\dim(S_j\cap S_l)$. This is standard (Aaronson–Gottesman): orthogonality happens exactly when a common unsigned element carries opposite signs.
   - $k_{jl}=0$ with non-zero overlap means equal rays, which independence excludes. So every non-orthogonal pair has an integer $k_{jl}\ge1$. Correct.
2. **Empty window.** There are $P=\binom s2$ pairs and $P+1$ disjoint windows $[T_i,T_{i+1})$ for $0\le i\le P$, so one window is free of the $k_{jl}$. The recursion defines $T_{P+1}$, but only $T_i$ with $i\le P$ enters $f$. Correct.
3. **Strong components share a large isotropic subspace.**
   - $I_{t+1}=I_t\cap S_b=I_t\cap(S_a\cap S_b)$, since $I_t\subseteq S_a$.
   - Codimension inside $S_a$ is subadditive, so $\operatorname{codim}_{S_a}I_{t+1}\le\operatorname{codim}_{S_a}I_t+k_{ab}$ with $k_{ab}<T_i$.
   - All $S_j$ have dimension $n$, so "codimension in each member" is just $n-\dim I_t$.
   - Hence $\dim I\ge n-(\lvert C\rvert-1)T_i$. Correct.
4. **Clifford reduction.**
   - $I$ is isotropic (it lies inside a Lagrangian), and $\mathrm{Cl}_n\to\mathrm{Sp}(2n,\mathbb F_2)$ is onto. So some $U$ maps $I$ onto $\langle Z_1,\dots,Z_{n-D}\rangle$ (unsigned).
   - Each signed group $\mathrm{Stab}(U\sigma_j)$ then contains $\pm Z_1,\dots,\pm Z_{n-D}$. So $U\sigma_j=\lvert y_j\rangle\otimes\lvert\psi_j\rangle$ with $\psi_j$ a stabilizer state on $D$ qubits. Correct.
   - Different components use different Cliffords. That is fine, because each diagonal block $G_C$ is Clifford-invariant by itself.
5. **Integrality.**
   - $\langle U\sigma_j,U\sigma_l\rangle=[y_j=y_l]\,\bar\alpha_j\alpha_l2^{-(d_j+d_l)/2}\sum_{x\in A_j\cap A_l}\overline{i^{Q_j(x)}}\,i^{Q_l(x)}$, and the sum lies in $\mathbb Z[i]$.
   - So $G_C=\Delta^\ast2^{-\mathbf d/2}K2^{-\mathbf d/2}\Delta$ with $K$ Hermitian over $\mathbb Z[i]$. Then $\det K$ is real and in $\mathbb Z[i]$, so it is a rational integer. It is positive because $G_C\succ0$, hence $\det K\ge1$.
   - $d_j\le D$ because $A_j\subseteq\mathbb F_2^D$. So $\det G_C\ge2^{-\lvert C\rvert D}\ge2^{-s(s-1)T_i}$. Correct.
6. **$\lambda_{\min}\ge\det/e$** (unit diagonal: $\prod_{i\ge2}\lambda_i\le(s/(s-1))^{s-1}<e$; refereed in route 59). Correct.
7. **Weak coupling.**
   - A cross-component non-orthogonal pair has $k\ge T_i$, since otherwise it would be a strong edge. The window is empty, so in fact $k\ge T_{i+1}$.
   - The maximal row sum of the off-block part is $\le(s-1)2^{-T_{i+1}/2}$.
   - With $T_{i+1}=2s(s-1)T_i+2\log_2(2es)$ we get $s2^{-T_{i+1}/2}=2^{-s(s-1)T_i}/(2e)=\lambda_i/2$ exactly. Weyl then gives $\lambda_{\min}(G)\ge\lambda_i/2\ge f(s)$. Correct.
8. **Asymptotics.**
   - $T_P\approx(2s(s-1))^{P-1}\cdot2\log_2(2es)$, so $s(s-1)T_P\le(2s^2)^{s^2/2+O(1)}$.
   - So $f(s)=2^{-s^{O(s^2)}}$, as claimed.

### 1.2 Independence of $n$ and of the dimensions
Yes, the bound is independent of both, and this is the point of the lemma.
- The Gaussian-integer bound $\lambda_{\min}\ge e^{-1}2^{-\sum_ld_l}$ (paper; route 42 Lemma 2.1) depends on the *support dimensions*. Those are not Clifford-invariant: $\lvert+\rangle^{\otimes n}$ has dimension $n$, and $H^{\otimes n}$ maps it to dimension $0$.
- Lemma 1.4 applies the integrality bound only *after* a Clifford that strips off the common part $I$ of a strong component. In the new frame every state has dimension $\le D\le(s-1)T_i$, which depends only on $s$.
- The large-overlap pairs (inside components) are handled by integrality. The small-overlap pairs (between components) are handled by Weyl. The window guarantees that nothing lies in between.

### 1.3 Comparison with round 21 route 42 Lemma 25.1
- 42's lemma puts windows on the **dimensions** $d_k$. It needs pure-$Z$ to get $\lvert G_{kl}\rvert\le2^{-\max(d_k,d_l)/2}$, so that high-dimensional pieces are Gershgorin-decoupled from everything.
- Without pure-$Z$ that fails: two high-dimensional states can have overlap $2^{-1/2}$ (for example $\lvert+\rangle^{\otimes n}$ and $\lvert+\rangle^{\otimes n-1}\lvert0\rangle$).
- Route 11 instead puts windows on the **pairwise ranks** $k_{jl}$ and repairs the dimension problem with the Clifford reduction. That is a genuine generalisation, and the proof is sound.
- **Quantitative remark.** 42 gets $2^{-O(s^{s+1}\log s)}$; 11 gets $2^{-s^{O(s^2)}}$, because it uses $\binom s2+1$ windows. So "generalises" holds qualitatively, but under pure-$Z$ the new bound is much weaker. The fix below closes most of that gap.

### 1.4 Improvement (Proved): $s$ windows suffice, so $f(s)=2^{-s^{O(s)}}$
**Claim.** Lemma 1.4 holds with $P$ replaced by $s-1$: $f'(s)=\frac1{2e}2^{-s(s-1)T_{s-1}}$ with the same recursion. Hence $f'(s)\ge2^{-(2s^2)^{s+O(1)}}$.

*Proof.*
- The partition of $[s]$ into components of the graph $\{k_{jl}<T\}$ becomes coarser as $T$ grows. It can change at most $s-1$ times.
- Call the at most $s-1$ values of $T$ where it changes the *merge heights*. These are the single-linkage heights, i.e. the edge weights of a minimum spanning forest.
- Among the $s$ windows $[T_i,T_{i+1})$, $0\le i\le s-1$, one contains no merge height. Fix it and take the components at threshold $T_i$.
- Suppose a cross-component non-orthogonal pair had $k_{jl}\in[T_i,T_{i+1})$. Then at threshold $k_{jl}+\tfrac12$ the vertices $j$ and $l$ are joined, so the partition changed somewhere in $(T_i,k_{jl}+\tfrac12]$. Since $k_{jl}$ is an integer, that change happens at a merge height in $[T_i,k_{jl}]$, which lies inside the window. Contradiction.
- So all cross-component non-orthogonal pairs have $k\ge T_{i+1}$. Steps 3–7 of §1.1 go through verbatim. $\square$

This is the same order as 42's pure-$Z$ bound, up to the base of the exponent. **Recommend adopting it**, since every downstream constant ($\mathrm{cap}\le2MF/f(s)$ in Cor 4.1 and Thm 3.3) improves accordingly.

### 1.5 Adversary tests
Consistency needs $f(s)\le\lambda_{\min}$ for every known independent family of size $s$. For $s\ge2$, $T_P\ge T_1=2\log_2(2es)\ge2\log_2(4e)>6.8$, so $f(s)\le2^{-6.8s(s-1)}$. With the improved $f'$ it is still $\le2^{-6.8s(s-1)}$.
- **Nested chain** ($\delta_0$ plus $t$ nested flats, $s=t+1$, $\lambda_{\min}\approx2^{-t}$): $f(t+1)\le2^{-6.8t(t+1)}\ll2^{-t}$. Consistent. The table in `11` §6 writes "$f(t)\le2^{-t}$"; it should read $f(t+1)\le\lambda_{\min}\approx2^{-t}$.
- **Fibonacci plane chain** ($m$ states of dimension $\le2$, $\lambda_{\min}=O(2^{-0.53m})$): $f(m)\le2^{-6.8m(m-1)}<2^{-0.53m}$ for all $m\ge2$. Consistent. It also shows that no $f$ better than $2^{-cm}$ is possible for general families. So the truth is between $2^{-O(m)}$ and $2^{-m^{O(m)}}$.
- **Kerdock clusters** ($p$ full-support pieces on a $\sigma$-flat, overlaps $2^{-\sigma/2}$): any $s$ of them with $s\le2^{\sigma/2}/2$ have $\lambda\ge\tfrac12$ by Gershgorin. The Kerdock–Fourier exact relation needs $2^{\sigma/2}+1$ states, i.e. unbounded $s$. Consistent.
- **Rigid 3-dimensional subspaces:** Lemma 1.4 bounds the conditioning of every independent spanning triple by $f(3)$. It says nothing about $\mu^+$ or about capture, as `11` §6 correctly notes.
- **Sanity check at $s=2$:** $f(2)=\tfrac1{2e}2^{-2T_1}\approx2^{-15}$, against the true value $1-2^{-1/2}$. Consistent, and very loose.

## 2. Corollary 1.5: **Correct**
- A stabilizer phase restricted to a flat $W$, read in affine coordinates $z$ on $W$, is again of the form $\alpha i^{\ell'(z)}(-1)^{q'(z)}$. The $\mathbb Z_4$-lift of a sum of bits is $\sum$ bits $+2\sum$ pairwise products, so the linear-over-$\mathbb Z_4$ part produces a quadratic over $\mathbb F_2$.
- So the normalised restrictions are full-support stabilizer states on $w$ qubits, and Lemma 1.4 applies with $s=\mu$.
- The second form is the rescaling $b_j=c_j2^{-m_j/2}$: $\sum_W\lvert\sum_jc_j\tau_j\rvert^2=\lvert W\rvert\,b^\ast G_Wb$. Correct.
- The $\mu=2$ remark ($1-\gamma\ge1-2^{-1/2}$) is correct.
- **Remark on the Conjecture** in `11` §1.3 (exponential decay on a common flat). It is correctly labelled, and it is nearly decided by existing data.
  - By `03` Prop 7.1, $H^{\otimes d}$ maps a stabilizer state inside $\mathbb F_2^d$ to a full-support phase exactly when its phase is nondegenerate on its own support. Since $H^{\otimes d}$ is unitary, $\lambda_{\min}$ is unchanged.
  - The dyadic nested chain does not qualify: its linear phases on flats of dimension $\ge1$ are degenerate.
  - The plane chain can qualify. Points are trivially nondegenerate. On a plane with values $(1,1,i,\sigma i)$ at $00,10,01,11$, the form is $\beta=\begin{pmatrix}0&b\\b&1\end{pmatrix}$ with $b=0$ for $\sigma=+1$ and $b=1$ for $\sigma=-1$. So the phase is nondegenerate iff $\sigma=-1$.
  - **Hence (Proved, conditional on the chain data):** if the route-40 plane chain stays exponentially ill-conditioned with all plane values $(1,1,i,-i)$, then the Conjecture holds: $\mu$ independent full-support phases on one flat can have $\lambda_{\min}=2^{-\Omega(\mu)}$.
  - The REPORT says "$(1,1,i,\pm i)$", so the coordinator should check which sign route 40 / route 47 actually used.

## 3. Section 3 (Schur private-mass theorems)

### Lemma 3.0: **Correct.**
AM–GM on each ordered pair, then relabel the second half using $S_{jl}=S_{lj}$.

### Theorem 3.1: **Correct.**
- $\lvert G_{jl}\rvert=2^{-(m_j+m_l)/2}\gamma_{jl}\lvert W_{jl}\rvert$ exactly. With weights $w_j=2^{m_j/2}$, the $(j,l)$ Schur term is $2^{-m_j}\gamma_{jl}\lvert W_{jl}\rvert$.
- $\mathrm{cap}\le MF/\eta$ follows from $\lvert\langle v,u\rangle\rvert\le\sqrt F\sum\lvert c_j\rvert$ and Cauchy–Schwarz.
- **Recovery of `03` Cor 6.5: Correct.** With no triple points, the $W_{jl}$ ($l\ne j$) are pairwise disjoint inside $B_j$. Non-agreement gives $\gamma\le2^{-1/2}$.
- **"Strictly improves Cor 6.2":** $\kappa^\phi_j\le\kappa_j$ termwise. It is strict whenever some $\gamma<1$. Fine.

### Theorem 3.2: **Correct.**
- $Y\supseteq R$ kills every heavy piece on $Y^c$.
- The diagonal of $G^{Y^c}$ is $1-2^{-m_j}\lvert B_j\cap Y\rvert$.
- For the off-diagonal entries, $\lvert\sum_{W\setminus Y}\bar\omega_j\omega_l\rvert\le\min(\lvert W\setminus Y\rvert,\ \lvert\sum_W\rvert+\lvert W\cap Y\rvert)$ with $\lvert\sum_W\rvert=\gamma\lvert W\rvert$.
- The Schur step and the finish are exactly `03` Thm 2.2. The needed $\lvert\langle\Pi_{R^c}\tau_j,u\rangle\rvert\le\sqrt F$ is the trivial-bound estimate $N^{-1/2}2^{-m_j/2}\lvert B_j\cap\Lambda\rvert\le\sqrt F$, which holds (refereed by 09).

**The special-case table.**
- **Row 1 ($Y=R\cup I$) = `03` Thm 2.2: Correct.** For light $j$, $B_j\cap R\subseteq I$, because $B_j\cap B_h$ is a pairwise intersection. So $\theta_j=2^{-m_j}\lvert B_j\cap I\rvert=1-\pi_j$ exactly.
- **Row 3 ($Y=R$, trivial bound) = `03` Cor 6.2: Correct.** For $j$ with $\kappa_j\le1-\eta$:
  $$\theta_j\le\sum_{h\in H}2^{-m_j}\lvert W_{jh}\rvert+\sum_{l\in L\setminus j}2^{-m_j}\lvert W_{jl}\setminus R\rvert\le\kappa_j,$$
  using $B_j\cap R=\bigcup_hW_{jh}$. With $H=\{j:\kappa_j>1-\eta\}$ this is exactly Cor 6.2's general form.
- **Row 4 ($Y=R$, $\gamma$ option): Correct**, as an instance of the theorem.
- **Row 2 ($Y=R\cup Q$) = `03` Thm 6.4: Gap.** It recovers only a *weaker variant*.
  - Take a light $j$ with a **clean** overlap $W_{jh}$ with a **heavy** $h$. That $W_{jh}$ misses $Q$ but lies in $R\subseteq Y$, so it is lost from $B_j\setminus Y$.
  - So row 2 gives $1-\theta_j\ge(1-2^{-1/2})\pi''_j$, with $\pi''_j=2^{-m_j}\lvert B_j\setminus(Q\cup R)\rvert\le\pi'_j$. It does not give $(1-2^{-1/2})\pi'_j$.
  - `03`'s own proof avoids this. It bounds $\lVert\Pi_{Q^c}v\rVert^2$ with **all** pieces present, and on each clean flat Lemma 6.3 is an exact $2\times2$ PSD bound that involves the heavy coefficient $c_h$. Thm 3.2 cannot do that, because it must restrict to $Y\supseteq R$ before applying the Schur test.
  - **Fix.** Either (a) state row 2 as "a variant of `03` Thm 6.4 in which the clean fraction is measured outside $R$ (identical when no light piece has a clean overlap with a heavy piece, e.g. $M_H=0$ as in Cor 6.5)", or (b) add a separate "Theorem 3.2′".
  - For (b): use $\Pi_{Q^c}$ on the whole family, let the $2\times2$ blocks on clean flats be handled exactly as in `03`, and give up the Schur test there.
  - Nothing downstream in `11` uses row 2, so this is a presentation gap. The hand-back claim "contains `03` Thm 2.2, Cor 6.2, Thm 6.4 and Cor 6.5" should become "contains Thm 2.2, Cor 6.2, Cor 6.5, and a variant of Thm 6.4".
- **The "mix" bullet** (choose the $\min$ pair by pair): Correct, since $\beta_{jl}$ is a pairwise $\min$ and $Y$ is arbitrary.

### Theorem 3.3 (block form): **Correct.**
- $\lVert\Pi_{R^c}v\rVert^2=c^\ast G_Lc-c^\ast G^R_Lc$, because $\Pi_{R^c}v=\Pi_{R^c}\sum_Lc_j\tau_j$.
- Block-diagonal part $\ge\sum_C\lambda_C\lVert c_C\rVert^2$. Off-block part by Lemma 3.0 with weights $2^{m_j/2}$, giving $-\sum\lvert c_j\rvert^2\kappa^{\rm ext}_j$.
- $G^R_L$ bound: the weighted AM–GM gives $c^\ast G^R_Lc\le\sum_j\lvert c_j\rvert^22^{-m_j}\sum_{l\in L}\lvert W_{jl}\cap R\rvert$ (diagonal $W_{jj}=B_j$ included), and $\sum_{l\in L}\lvert W_{jl}\cap R\rvert=\sum_{x\in B_j\cap R}q_L(x)$. Correct.
- The remark after it (independent blocks of size $s$ have $\lambda_C\ge f(s)$) is correct by Lemma 1.4. Use $f'$ from §1.4 above.

## 4. Section 2 (exact relations localise)

### Setup identity: **Correct.**
- Take $\ell=\sum a_ix_i$ with $a_i\in\mathbb Z_4$. From $x\oplus h=x+h-2xh$ one gets $i^{\ell(x\oplus h)-\ell(x)-\ell(h)}=(-1)^{\sum a_ix_ih_i}$.
- Hence $\beta_\phi=\sum a_ix_ih_i+b_q$, symmetric, with linear diagonal $h\mapsto\sum a_ih_i$ (the $a_i$ taken mod 2).
- On an isotropic $H$, $\chi_0(h+h')=\chi_0(h)\chi_0(h')$, and $\chi_0^2=\chi_0(0)=1$, so $\chi_0$ is $\pm1$-valued.
- Products and conjugates of stabilizer phases are stabilizer phases ($i^{-x}=i^x(-1)^x$). So $\psi_j=\bar\phi_1\phi_j$ is covered.

### Lemma 2.1: **Correct.**
- The extension conditions are $(\mu-1)(h+1)$ linear equations: $\beta_j(v,\cdot)$ vanishes on a basis of $H$, and $\beta_j(v,v)=0$ is linear in $v$. The solution space contains $H$.
- For $v$ outside $H$ in the solution space, $H+\langle v\rangle$ is isotropic, since $\beta(h+v,h'+v)=\beta(h,h')+\beta(h,v)+\beta(v,h')+\beta(v,v)=0$.
- The inequality $w-(\mu-1)(h+1)>h$ is equivalent to $h<(w-\mu+1)/\mu$. This matches §0's $(w+1)/\mu-1$.

### Theorem 2.2: **Correct.**
- (1): Linear independence of distinct characters of $H$ forces each character class to sum to zero. So a singleton class would force $c_j\psi_j(x)=0$, which is impossible.
- (2): $x\mapsto(\beta_{\psi_j}+\beta_{\psi_l})(x,\cdot)\vert_H\in H^\ast$ is linear. So the solution set of "$=\chi_{j,0}\chi_{l,0}$" is empty or a coset of its kernel, and the kernel contains $H$.
- (3): The $\le\mu-1$ affine sets $A_{jl}$ cover $W$, so one has size $\ge2^w/(\mu-1)$. Its codimension is an integer $\le\log_2(\mu-1)$.
- Example 1.1 fits as stated.
- **Wording.** The reading "a union of pairwise-agreement cancellations" is exact at the level of *character classes*. A class of size $\ge3$ is a cancellation among $\ge3$ pieces that pairwise agree on the coset; it is not a union of *pairs*. That is fine for the intended use (agreement), but "pairwise" should read "agreement classes".

## 5. Section 4 and Section 5

### Lemma 4.0: **Correct.**
- $x\mapsto\psi(x+h)\bar\psi(x)$ is a constant times the character $(-1)^{\beta(x,h)}$. So the $x$-average vanishes off $K=\mathrm{rad}\,\beta$.
- On $K$, $c(h)=\psi(h)\bar\psi(0)$ is a $\pm1$ character, and $\lvert\mathbb E\psi\rvert^2=2^{-w}\sum_Kc$.
- "Diagonal included" is automatic for the radical of a symmetric form.

### Corollary 4.1: **Correct.**
- $\sum_{l\ne j}\lvert W_{jl}\rvert=\sum_{x\in B_j}(\mathrm{mult}(x)-1)$, then Thm 3.1.
- The threshold $r\ge2\log_2(2(\mu-1))$ gives $(\mu-1)2^{-r/2}\le\tfrac12$, hence $C\le2$. Correct.
- **Real case: Correct.** For a real relative phase $(-1)^q$ the form $\beta=b_q$ is alternating (all $a_i\equiv0$). So a non-zero $\gamma$ equals $2^{-\mathrm{rank}\,b_q/2}$ with even rank. The rank is $\ge2$ unless $q$ is affine, and a non-constant affine $q$ has $\gamma=0$. Hence $\gamma\le\tfrac12$, which gives $\mu=2\Rightarrow G\succeq\tfrac12I$, and $\mu=3$ is borderline.
- **Bounded-blocks bullet: Correct**, via Thm 3.3 with $R=\emptyset$, $\eta=f(s)/2$.

### Corollary 4.2: **Correct.**
- There are $\le M-1$ terms summing to more than $\tfrac14$, so some $2^{-c-r/2}>1/(4M)$.
- The flats of Lemma 4.0 then have codimension $c+r\le2(c+r/2)<2\log_2(4M)$ in $B_j$.

### Theorem 4.3 (anatomy): **Correct after wording fixes.**
- **Main step.** For $j\notin H^\ast$, use Thm 3.2 with $L=\mathcal S\setminus H^\ast$, $Y=R^\ast$ and the second option in $\beta$:
  $$\theta_j\le\sum_{l\in L}2^{-m_j}\gamma_{jl}\lvert W_{jl}\rvert+2^{-m_j}\Big(\lvert B_j\cap R^\ast\rvert+\sum_{l\in L\setminus j}\lvert W_{jl}\cap R^\ast\rvert\Big)=\kappa^\phi_j\vert_L+2^{-m_j}\sum_{x\in B_j\cap R^\ast}q_L(x).$$
  This is $\le\tfrac14+\tfrac14$, because $H^\ast$ is closed: a $j$ outside it satisfies both closure inequalities with $R^\ast$.
- (1): $1-\delta^2\le2a+4MF\le2a+\tfrac14(1-\delta^2)$ gives $a\ge\tfrac38(1-\delta^2)$. Correct.
- (2): Cor 4.2. The common flat $W_{jl}$ has codimension $c<\log_2(4M)-r/2\le\log_2(4M)$. Correct.
- (4): Heavy pieces of dimension $\le D_\ast-1$ cover $<M\binom{D_\ast-1}{\le k}<\tfrac14(1-\delta^2)N$ points. So those of dimension $\ge D_\ast$ cover $\ge\tfrac18(1-\delta^2)N$. The asymptotics $D_\ast\approx n(1/(4M))^{1/k}$ give $n^{1/3-\epsilon/3}$ at $k=3$ and $n^{3/5-\epsilon/5}$ at $k=5$. Correct.
- **Wording fix 1.** The last bullet of §4.3 says Example 1.1's three pieces "have $\gamma=2^{-1/2}$". In fact $\gamma_{12}=\lvert\mathbb E(-1)^{x_1}\rvert=0$ and $\gamma_{13}=\gamma_{23}=2^{-1/2}$. The conclusion survives: $\kappa^\phi\in\{2^{-1/2},2^{1/2}\}$, all $>\tfrac14$.
- **Wording fix 2 (substantive framing).** "No separate triple-cover category" is true of the *statement*, but the multiplicity has moved into the propagation clause (3). That clause is a support-multiplicity condition relative to $R_t$. The genuine gain is this: a triply covered piece whose overlaps all have high relative rank, and which does not sit under intrinsically heavy supports, is now light. `03` could not say that. The hand-back should say "triple cover survives only as propagation", not that it "disappears". The REPORT line "the triple-cover case disappears" should be softened the same way.
- **Note.** The theorem does not bound how much of $H^\ast$ is propagated. In principle $H_0$ can be tiny and $H^\ast$ everything. So Q 7.3 is indeed the real content, as `11` says.

### Proposition 5.1: **Correct after a tiny fix.**
- The inequality $\binom{n-k}s/\binom ns\ge1-sk/(n-s)$ is not valid for all $s<k-1$ as written.
- The clean form is $\binom{n-k}s/\binom ns=\prod_{i<k}(1-s/(n-i))\ge1-ks/(n-k+1)$. This is $\ge\tfrac12$ for $s\le n/(4k)$ and $n\ge2k$. The conclusion is unchanged.
- The averaging ("some choice gives average layer multiplicity $\ge M/2$") and the second bullet are correct.

### Proposition 5.2: **Correct as a remark, not as a "Proved" proposition.**
- The first bullet (layer fraction $\le\binom m{\le k}2^{-m}$, which is $\le2^{-m/2}$ for $m\ge m_0(k)$) is Proved via 04 Lemma 2.1.
- "Every Gram-controlling quantity changes by $\le2^{-m/2}$ when layer points are deleted" is true for the masses $\pi_j,\kappa_j,\kappa^\phi_j,\theta_j$, taken termwise. For $\lambda_C$ it needs an operator-norm perturbation: $\le\sum_l2^{-(m_j+m_l)/2}\lvert W_{jl}\cap\Lambda\rvert$ per row, which is $\le s\cdot2^{-m_{\min}/2}$. That is fine for bounded blocks.
- "A hypothesis on layer multiplicity says nothing" is an interpretive conclusion. **Relabel as Remark / Sketch.**

## 6. Examples 1.1, 1.2 and Proposition 1.3

### Example 1.1: **Correct.**
- Checked at $x_1=0$ and at $x_1=1$ ($1+i-(1-i)-2i=0$). The relative phases $(-1)^{x_1}$, $i^{x_1}$, $(-i)^{x_1}$ are non-constant.
- **Comment.** The example is dimension-trivial: the three phases depend on one coordinate, so they are three vectors in a 2-dimensional space and must be dependent. It correctly refutes the naive $\mu=3$ lemma. The genuine content of the dichotomy is Lemma 1.4, not this example.

### Example 1.2: **Correct.**
- The vectors over $(00,10,01,11)$ are:
  - $q_1$: $(1,1,1,1)$;
  - $q_2$: $(1,-1,1,-1)$;
  - $q_3$: $(-1,1,-1,-1)$;
  - $q_4$: $(1,1,1,-1)$.
- $v_1+v_2+v_3-v_4=0$ coordinatewise.
- The six relative phases are as listed. The two affine ones have $\gamma=0$; the others, e.g. $1+x_1+x_1x_2$, have $\gamma=\tfrac12$.

### Proposition 1.3: **Correct.**
- The four vectors $(1,\pm1,\pm1)$ span $\mathbb C^3$. Their only linear relation is $v_{++}-v_{+-}-v_{-+}+v_{--}=0$, in which every coefficient is non-zero. So any three of them are independent. The $\lvert P\rvert\le2$ case is exhausted correctly.
- The claim "Lemma 6.3 extends to $\mu=3$ for real families" is correct as a *local* statement on a common flat, with constant $f(3)$ (or better). As `11` itself notes (Q 7.2), it does not give a global cell version.

## Hand-back

**Verdicts.**

| item | verdict |
|---|---|
| Lemma 1.4 (general bounded-size SCNC) | **Correct.** Independent of $n$ and of dimensions, because integrality is applied after a Clifford that strips each strong component's common isotropic part, leaving $\le(s-1)T$ qubits. |
| Lemma 1.4, improvement (§1.4 here, Proved) | windows only at the $\le s-1$ single-linkage merge heights, so $f'(s)=2^{-s^{O(s)}}$ instead of $2^{-s^{O(s^2)}}$; recommend adopting |
| Cor 1.5 | **Correct** |
| Thm 3.1, Lemma 3.0 | **Correct** (recovers `03` Cor 6.5 exactly) |
| Thm 3.2 | **Correct** |
| Thm 3.2 table, rows 1, 3, 4 | **Correct** (row 1 = `03` Thm 2.2 exactly; row 3 = `03` Cor 6.2 exactly) |
| Thm 3.2 table, row 2 (`03` Thm 6.4) | **Gap.** Only a weaker variant: clean overlaps of light pieces with heavy pieces are lost, since $Y\supseteq R$ is forced. Restate as a variant, or add a Thm 3.2′ that keeps the exact $2\times2$ blocks on $Q^c$. Nothing downstream uses it. |
| Thm 3.3 | **Correct** |
| Setup, Lemma 2.1, Thm 2.2 | **Correct** (wording: "agreement classes", not "pairwise") |
| Lemma 4.0, Cor 4.1, Cor 4.2 | **Correct** |
| Thm 4.3 | **Correct after wording fixes.** The $\gamma_{12}=0$ slip in the Example 1.1 remark; "triple cover survives only as propagation" rather than "disappears". |
| Prop 5.1 | **Correct after a tiny fix** (use $1-ks/(n-k+1)$) |
| Prop 5.2 | **Correct as a Remark.** First bullet Proved; the rest is interpretive, relabel as Sketch. |
| Examples 1.1, 1.2, Prop 1.3 | **Correct.** Example 1.1 is dimension-trivial: 3 vectors in an effectively 2-dimensional space. |

**Adversary checks.**
- $f(s)\le2^{-6.8s(s-1)}$, which is far below the nested chain ($2^{-t}$ at $s=t+1$) and the Fibonacci plane chain ($2^{-0.53m}$). Consistent.
- The plane chain shows that the truth for general families is between $2^{-O(s)}$ and $2^{-s^{O(s)}}$.

**New observation (Proved, conditional on chain data).** `11`'s common-flat Conjecture (exponential decay of $\lambda_{\min}$ for $\mu$ full-support phases on one flat) follows from the route-40 plane chain if its planes carry the values $(1,1,i,-i)$. That phase is nondegenerate, whereas $(1,1,i,i)$ is degenerate, and $H^{\otimes d}$ then turns the whole chain into full-support phases with the same $\lambda_{\min}$. The coordinator should check which sign route 40 / 47 used.

**For the REPORT.**
- Lemma 1.4 and Thms 3.1–3.3 can be upgraded to Refereed, with the row-2 caveat.
- The REPORT's "contains 03's Thm 2.2, Cor 6.2, Thm 6.4, Cor 6.5" should read "…and a variant of Thm 6.4".
- "The triple-cover case disappears" should read "it survives only as propagation (Q 7.3)".

