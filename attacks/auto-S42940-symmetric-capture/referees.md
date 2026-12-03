# 01-referee-s43700-s43702

Referee report on S43700, S43701, S43702 (statements only). In progress.

## S43700

Verdict: Correct

Checked against README section 02 (Lemma 6), every step re-derived.

- Part 1. $\vec S_a\cdot\vec S_b=\frac14(XX+YY+ZZ)$ is $\frac14$ on the triplet and $-\frac34$ on the singlet, so it equals $\frac14-P_{ab}$. Then $S^2=\frac{3n}4+2\sum_{a<b}(\frac14-P_{ab})=\frac{n(n+2)}4-2\sum P_{ab}$. On $E_j$, $S^2=(\frac n2-j)(\frac n2-j+1)$, which gives $\sum P_{ab}=j(n+1-j)/2$. This is increasing for $j\le(n+1)/2$, and $s$ splits orthogonally over the $E_j$, so the bound holds. It also holds for non-integer $J\le n/2$.
- Part 2. If $\varepsilon_1XX,\varepsilon_2YY\in G$, then $(XX)(YY)=-ZZ$ gives $-\varepsilon_1\varepsilon_2ZZ\in G$. So the number of nonzero correlators is 0, 1 or 3, and with 3 the signs multiply to $-1$. The sign patterns $(+,+,-)$ (in any order) give sum $1$ and $(-,-,-)$ gives $-3$. The set is therefore exactly $\{0,\pm1,-3\}$. Note that the sum $1$ also arises from three nonzero correlators (a Bell pair: $\langle XX\rangle=1$, $\langle YY\rangle=-1$, $\langle ZZ\rangle=1$), not only from one $+1$. The statement is unaffected: in both cases some $\langle\sigma\sigma\rangle=+1$. Then $\langle P_{ab}\rangle=(1-\text{sum})/4\in\{0,\frac14,\frac12,1\}$, so $N/4\le J(n+1-J)/2$.
- Part 3, colours. $\sigma_b\sigma_c$ and $\tau_b\tau_{c'}$ with $c\ne c'$ overlap only at $b$, so they commute iff $\sigma=\tau$. A qubit with $\ge2$ triplet partners therefore has one colour. A qubit with a single triplet partner can have $|C_{ab}|=2$ (the Bell case), but such qubits are never used as coloured: points of $H$ have $\ge\frac34n-1\ge2$ partners for $n\ge4$, and the middle point $c$ has the two partners $b,b'$.
- $|[n]\setminus H|<8N/n\le16J(n+1)/n$, so $|H|\ge n/2\ge3$ under the hypothesis. Common partners of $b,b'\in H$ outside $\{b,b'\}$: $\ge2(\frac34n-2)-(n-2)=\frac n2-2\ge1$ for $n\ge6$. $C_{bc}=C_{cb}$, so $\kappa_b=\kappa_c=\kappa_{b'}$ and the product of the two $+$ elements is $+\sigma_b\sigma_{b'}$.
- Chaining in $B$: for $a,a'\in B\setminus H$ with anchors $h,h'$, $\sigma_a\sigma_{a'}=(\sigma_a\sigma_h)(\sigma_h\sigma_{h'})(\sigma_{h'}\sigma_{a'})$ (the middle factor is $I$ if $h=h'$), with sign $+$.
- The rest. For $b\notin B$, $a\in B$, $+\tau_a\tau_b\in G$: pick $a'\in B\setminus\{a\}$ (exists, $|B|\ge3$), $a'\ne b$; commutation at $a$ gives $\tau=\sigma$. The README says only "then $b\in B$". The missing line: if $a\in H$ this is the definition of $B$; if $a\notin H$, then $\sigma_b\sigma_h=(\sigma_b\sigma_a)(\sigma_a\sigma_h)$ with anchor $h\ne b$. So every $R$-$B$ pair is non-triplet. This gives $|R||B|\le N$, which is stronger than the stated $2N$.
- The form: $+\sigma_a\sigma_{a'}$ acts as $(-1)^{x_a+x_{a'}}$ in the $\sigma$-basis, so all bits on $B$ agree.
- Last sentence: $J\le n/64$ gives $16J(n+1)/n\le(n+1)/4\le n/2$, so $|B|\ge(3n-1)/4$. Then $|R|\le16J(n+1-J)/(3n-1)\le8J$ iff $2n+2-2J\le3n-1$, which holds for $n\ge3$.
- Edge cases: $J=0$ gives $N=0$, $H=B=[n]$, $R=\emptyset$. $|B|=1$ and $H=\emptyset$ cannot occur under the hypotheses ($|H|\ge n/2\ge3$).

Optional improvement, not needed for correctness: $|R|\,|B|\le N$ (each $R$-$B$ pair is counted once).

## S43701

Verdict: Correct

Checked against README section 03 (Theorem 7) with Lemmas 2, 3, 5.

- Group algebra. $P_{E_j}=\frac{f_j}{n!}\sum_\pi\chi_j(\pi)\pi$ is the central idempotent, so $P_{E_J}s\in W$. $W\cap E_J$ is a nonzero invariant subspace of $E_J$, and every irreducible subrepresentation of $E_J$ is $\cong S_J$, so $d\ge f_J$. Also $f_j=\binom nj\frac{n-2j+1}{n-j+1}\ge\binom nj/(n+1)$ for $j\le n/2$.
- Reduction to one line. $t_n$ is $S_n$-fixed, so Lemma 2 gives $P_Wt_n\in W\cap\mathrm{Sym}^n$. Lemma 5 gives $W\cap\mathrm{Im}\,\Pi\subseteq\Pi W=\mathbb C\Pi s$. If $\Pi s=0$ the capture is $0$.
- Small $n$. $\theta=\log_2(1/F)=0.228447$, $64\theta=14.62<15$, and $F^{n-64}\ge1$ for $n<64$.
- Case A. $J$ is an integer $>n/64$, so $J\ge j_0=\lceil n/64\rceil$. Also $j_0\le n/64+1\le n/32$ for $n\ge64$, and binomials increase up to $n/2$, so $d\ge\binom n{j_0}/(n+1)$. $\binom n{j_0}\ge(n/j_0)^{j_0}\ge32^{j_0}\ge2^{5n/64}$. Then $\log_2(F^nd^9)\ge(45/64-\theta)n-9\log_2(n+1)$, with $45/64-\theta=0.474678$. At $n=64$ this is $30.3794-9(6.022368)=30.3794-54.2013=-23.822>-24$. The margin is $0.18$, thin but correct. The derivative is $0.4747-9/((n+1)\ln2)\ge0.4747-0.1998>0$ for $n\ge64$.
- Case B, hypotheses of Lemma 6. $n\ge64\ge6$. $16J(n+1)/n\le(n+1)/4\le n/2$. $s\in\bigoplus_{j\le J}E_j$ by the choice of $J$ as the largest type. $J\le n/2$. All hold. Then $|B|\ge(3n-1)/4$ and $N\le2J(n+1)$ give $r\le16J(n+1)/(3n-1)\le8J\le n/8$, which holds for $n\ge3$.
- Dicke step. In the $\sigma$-basis the support weights are $\le r$ or $\ge|B|=n-r$. Qubit permutations commute with the product basis change, so $\Pi s\in\mathrm{span}\{D^\sigma_w:w\in S\}$. The capture equals $|\langle u|t_n\rangle|^2$ for a unit $u$ in that span, which is $\le\|P_{\mathrm{span}}t_n\|^2$ (Cauchy-Schwarz). $|\langle D^\sigma_w|t_n\rangle|^2=\binom nwp^{n-w}(1-p)^w$ is correct. $p$: $Z$ gives $\frac12$; $X$ gives $|1+e^{i\pi/4}|^2/4=F$; $Y$ gives $|1+e^{-i\pi/4}|^2/4=F$ for $|{+i}\rangle$ and $1-F$ for $|{-i}\rangle$. Since $\max(p,1-p)\le F$ and $\binom nw\le\binom nr$ on $S$ ($r\le n/2$), we get $\mathrm{cap}\le2(r+1)\binom nrF^n$.
- $J\ge1$. $\binom nr\le\binom n{8J}$ ($8J\le n/8$). $\binom n{8J}\le(en/8J)^{8J}\le(n/J)^{8J}\le\binom nJ^8$. $\binom nJ\le2f_J$ iff $n+1\ge3J$, which holds. $d\ge\binom nJ/2\ge n/2$, so $n+1\le3d$. Hence $2(r+1)\binom nr\le2(n+1)2^8d^8\le1536d^9\le2^{24}d^9$.
- $J=0$: $r=0$, $\mathrm{cap}\le2F^n$.

I found no hypothesis of Lemma 6 that is used unchecked, no off-by-one error, and no gap in the constants. Remarks only: the Case A margin ($-23.82$ against $-24$) is tight, and the ceiling at $J=n/64$ integer is handled correctly by "$J>n/64$".

## S43702

Verdict: Correct with minor fixes

Audit of `orbit_weight.py` by reading; I did not run it.

- Enumeration, once per ray.
  - `rref_bases` yields every $k\times n$ RREF matrix once (increasing pivots, free entries right of each pivot and off pivot columns), so every $k$-dimensional subspace appears once.
  - The coset representative $v$ is supported off the pivot columns, which gives one representative per coset. So every affine subspace appears exactly once.
  - `phase_blocks` gives $i^{\sum l_iy_i}(-1)^{m\cdot y+Q(y)}$ with an integer dot product for $l$. This differs from the mod-2 convention only by a quadratic form, so it gives the same set. The functions are pairwise distinct: $f(e_i)$ fixes $(l_i,m_i)$ and $f(e_i+e_j)$ fixes $Q_{ij}$.
  - Phases are normalised to $1$ at $y=0$, the point $v$, so global phase is quotiented out.
  - The count $\sum_k\#\mathrm{aff}_k\cdot4^k2^{\binom k2}$ reproduces 6, 60, 1080 by hand (for example $n=3$: $8+112+448+512$); these match the known stabilizer counts. The $k=0$ and $k=1$ branches are handled correctly.
- Quantities.
  - `perm_indices` gives `O[b,pi,:]` $=x\mapsto s(\pi x)$, a permuted copy of $s$; the set over $S_n$ is the orbit.
  - `sym` is the mean, i.e. $\Pi_{\rm sym}s$, so `w` $=w_s$.
  - `d` is the numerical rank of the $n!\times2^n$ orbit matrix, with stacked `matrix_rank` and absolute tolerance $10^{-7}$ against rows of norm 1. This is fine, since the nonzero singular values are $\sqrt{n!\lambda}$ with $\lambda$ eigenvalues of an algebraic Gram matrix.
  - `cap` $=|\langle t_n|s\rangle|^2/w$, which is the Lemma 5 formula (Lemma 5 is sound: $\Pi t_n=t_n$).
  - The ratio is $\mathrm{cap}/(F^nd)$. States with $w=0$ have capture $0$ and are rightly skipped for part 1.
- Fixes.
  1. Part 3 must say "with $w_s>0$" in its first sentence too. The script counts violators only among `ok` ($w>10^{-10}$) states. Every state with $w_s=0$ has $d_sw_s=0<1$, and such 4-qubit states exist, for example $|\Psi^-\rangle\otimes|00\rangle$. As worded, "exactly 864 stabilizer states have $d_sw_s<1$" is false.
  2. "Exactly", "$7/8$" and "$w_s=1/8$" are identifications of floating values. The script prints `min d*w` to 6 decimals (0.875000), and the threshold is $1-10^{-9}$. The card should say the census is numerical, or the $n=4$ minimiser should be exhibited and checked exactly. The README table's "864, all with $d=7$" is not printed by the script, which keeps only the first 5 examples (value, $d$). Only "attained with $d_s=7$" is supported, and only if one of the printed examples equals the minimum.
  3. Part 1 is checked through `max cap/(F^n d)` printed as 1.000000. The value $1$ is attained exactly (by $|+\rangle^{\otimes n}$), and no explicit tolerance test is made. This is acceptable, and [[S41819]] covers it independently, but the census is numerical evidence.

## Summary

- S43700: Correct. Every step re-derived. Small notes: the sum $1$ also arises from three nonzero correlators, and $|R||B|\le N$ in fact holds.
- S43701: Correct. All constants checked; the Case A margin is $-23.82>-24$.
- S43702: Correct with minor fixes. Add "$w_s>0$" to the count in part 3, and mark the $7/8$, $1/8$ and 864 figures as numerical (or verify the minimiser exactly).
