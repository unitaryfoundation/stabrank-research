# Referee reports

Each section below is one referee's report, moved here unchanged by `scripts/consolidate_round.py` (only the heading levels were shifted).

# 02-referee-s44380

## 02 Referee report on S44380

Card: `ledger/cards/S44380-two-letter-product-lists-are-their-own-polynomial-stabilizer-frames.md`.
Proof: `attacks/auto-S43742-two-letter-lists/README.md#01-two-letter-lists`.
Files read: the card, the proof, S0001, S2301, S40887. Nothing else.

### Verdict

Correct.

### Summary

Both parts of the Statement are proved by `README.md#01-two-letter-lists`. I rechecked every algebraic step:
the block factorisation, the rank-one splitting of the letter Gram matrix with its phase, the
three-term identity, the induction and the $2\times2$ determinant. I also checked the Corollary against
the definitions of extent (S2301) and $\tau_{\rm stab}$ (S40887). I found no gap. I tested two small cases by
hand. For $S=\{0,1\}$, $N=1$, $\lambda_{\min}=1-r\ge\frac14$. For $S=\{00,01,10\}$ with $z_1=z_2=\frac34$, $\lambda_{\min}\approx0.184\ge\frac19$.
For the full subcube with $|z_j|=\frac34$, $\lambda_{\min}=(1/4)^m=k^{-2}$ exactly. So the Theorem's bound is
attained, and the threshold $\frac34$ and the exponent $2$ cannot be improved together. The only
remarks are presentational: the $N=0$ base case and $\theta$ when $z=0$.

### Checks

- **Block factorisation and splitting.** $\langle\psi_x|\psi_y\rangle=\prod_j\langle e_{j,x_j}|e_{j,y_j}\rangle=g(x_1,y_1)G'(x',y')$ with
  $g(0,1)=\langle e_0|e_1\rangle=z$ and $g(1,0)=\bar z$. With $\omega=(1,e^{-i\theta})^T$:
  $(\omega\omega^*)_{01}=\omega_0\bar\omega_1=e^{i\theta}$, $(\omega\omega^*)_{10}=e^{-i\theta}$, and the diagonal is $1$. So
  $(1-r)I+r\omega\omega^*=g$ entrywise. Correct, conjugations included.
- **Three-term identity.** Extend $c$ by $0$ off $S$. The $I$ part gives $(1-r)\sum_b\sum_{x',y'\in S_b}\bar c\,G'c$, which is
  the first bracket. The rank-one part gives $r\sum_{x',y'}\overline{(\sum_b\bar\omega_bc_{b,x'})}\,G'(x',y')\,(\sum_{b'}\bar\omega_{b'}c_{b',y'})$, and
  $\sum_b\bar\omega_bc_{b,x'}=u_{x'}+e^{i\theta}w_{x'}=v_{x'}$ because $\bar\omega_1=e^{i\theta}$. Only $x',y'\in U$ contribute. Correct.
- **Induction.** $S_0,S_1,U\subseteq\{0,1\}^{N-1}$ live on blocks $2,\dots,N$ with the same letters, so the hypothesis
  applies to each nonempty one. $U$ is nonempty because $S$ is. $|U|=k_0+k_1-|I|\le k$ and $k_0+k_1=k$ (the
  map $x\mapsto(x_1,x')$ is a bijection $S\to\{0\}\times S_0\sqcup\{1\}\times S_1$). Since $q,r\ge0$, each Gram term can be
  replaced by its lower bound. Then $\|u\|^2,\|w\|^2,\|v\|^2$ are sums over $U$, which gives the pointwise $R_{x'}$. On
  $S_0\setminus I$ we have $w=0$, $v=u$ and $qk_0^{-2}+rh\ge(q+r)h=h$. The case $S_1\setminus I$ is the same, since
  $|v|=|w|$. On $I$, $|\alpha+\beta|^2$ gives the stated real symmetric $M$. All three cases are correct.
- **$2\times2$ determinant.** The diagonal of $M-hI$ is $qk_b^{-2}+rh-h=q(k_b^{-2}-h)\ge0$. Dividing by $h^2=k^{-4}$ gives
  $(k/k_0)^2-1=(1-s)^{-2}-1$. The product is $\frac{s(2-s)}{(1-s)^2}\cdot\frac{(1-s)(1+s)}{s^2}=\frac{(2-s)(1+s)}{s(1-s)}=\frac{2+s(1-s)}{s(1-s)}=1+\frac2{s(1-s)}\ge9$,
  and $s\in(0,1)$ because $I\ne\emptyset$ forces $k_0,k_1\ge1$. Next, $9(1-r)^2-r^2=(3-3r-r)(3-3r+r)=(3-4r)(3-2r)\ge0$
  for $r\le\frac34$. A $2\times2$ Hermitian matrix with nonnegative diagonal and nonnegative determinant has
  nonnegative trace and nonnegative eigenvalue product, so it is PSD. Summing over $I$ gives $h(|u|^2+|w|^2)$. Correct.
- **Edge cases.** If $S_b=\emptyset$, then $u=0$ or $w=0$, the term is absent and $I=\emptyset$, so only the first two cases
  occur. For $|S|=1$, $h=1$ and $R=(q+r)|u|^2$, which gives $G_S=(1)$. For $r=0$, $\theta$ is undefined but any value
  works (optional fix 1). For $N=0$ the claim is a formal empty-product base: with nonempty blocks, $N=0$
  forces $n=0$. The induction really concerns products of $2\times2$ letter Gram matrices, and the
  qubits play no role (optional fix 2). None of these is a gap.
- **Corollary: second letter.** If $g\in\mathrm{Stab}(e_{j,0})$ and the Pauli $P$ anticommutes with $g$, then $gPe=-Pge=-Pe$.
  So $Pe$ is a unit stabilizer state orthogonal to $e$, and some such $P$ exists because $B_j\ne\emptyset$. Then $z_j=0$.
- **Corollary: overlap (F1).** $|\langle s|t\rangle|^2\in\{0\}\cup\{2^{-d}:d\ge0\}$ for stabilizer states, and $d=0$ means the states are
  proportional. So distinct rays satisfy $|z_j|\le2^{-1/2}<\frac34$. This is standard and correctly cited.
- **Corollary: injectivity and phases.** By hypothesis, $s_i=\omega_i\psi_{x(i)}$ with $|\omega_i|=1$ (both vectors are unit).
  If $x(i)=x(i')$, then $s_i,s_{i'}$ are proportional, so $|S|=k$. The Gram entries are $\bar\omega_i\omega_{i'}G_S(x(i),x(i'))$, that is,
  $DG_SD^*$ with $D=\mathrm{diag}(\bar\omega_i)$, which is unitary. $C$ preserves inner products. Item 1 follows, and
  $\lambda_{\min}>0$ gives linear independence.
- **Corollary: norms and extent.** $\|v\|^2=c^*Gc$ with $G_{ii'}=\langle Cs_i|Cs_{i'}\rangle$, so $\|c\|_2^2\le k^2\|v\|^2$. Each $Cs_i$ is a
  unit stabilizer state, so $\Lambda_S(v)\le\|c\|_1$ and $\xi(v)=\Lambda_S(v)^2\le\|c\|_1^2\le k\|c\|_2^2\le k^3\|v\|^2$. This uses the
  standard $\ell_1$ definition of $\Lambda_S$ over normalized stabilizer states. S2301 writes $\xi=\Lambda_S^2$ but does
  not restate $\Lambda_S$ (optional fix 3).
- **Corollary: $\tau_{\rm stab}$ and Clifford invariance.** In S40887 take $W=V$ and $P=(Cs_i)$. This is a basis of $V$
  made of normalized stabilizer states, with $\dim W=k$. So $\tau_{\rm stab}(V)\le k\cdot k^2=k^3$. The proof handles $C$
  directly, through unitarity and the fact that Clifford images of stabilizer states are stabilizer
  states, so the invariance asserted in S40887 is not needed.
- **Statement versus proof, and sharpness.** The Statement matches the Theorem and Corollary exactly ($k\ge1$
  is implicit). The sharpness remark is correct for stabilizer letters. With $|0\rangle,|{+}\rangle$,
  $G=\bigotimes^m\begin{pmatrix}1&a\\a&1\end{pmatrix}$ with $a=2^{-1/2}$, whose eigenvalues are $\prod(1\pm a)$. So $\lambda_{\min}=(1-a)^m$ and, with
  $1/(1-a)=2+\sqrt2$, $\lambda_{\min}=k^{-\log_2(2+\sqrt2)}$, where $\log_2(2+\sqrt2)\approx1.771$. The claim that the numerical probe never went past this value cannot be
  checked from the files, but it is not part of the Statement. The same holds for the HF ($A=1$, $C=2$) and IN-SPAN claims in the
  Description: I did not read S43742 or S43822. They are consistent with what is proved: $k$ unit
  stabilizer states in $V$ with $\lambda_{\min}\ge k^{-2}$.

### Required fixes

None.

### Optional fixes

1. In "Splitting the letter Gram", say that $\theta$ is arbitrary when $z=0$.
2. State the Theorem, or at least its induction, for abstract letter pairs, with Gram function
   $\prod_jg_j(x_j,y_j)$, so the $N=0$ base case does not depend on a partition of $[n]$ into nonempty blocks.
   Alternatively, start at $N=1$, where $\lambda_{\min}\ge\min(1,1-r)\ge|S|^{-2}$.
3. In the Corollary proof, recall $\Lambda_S(v)=\min\{\|c\|_1:v=\sum c_i\phi_i,\ \phi_i\text{ unit stabilizer}\}$, because S2301 uses
   $\Lambda_S$ without defining it.
4. Sharpness: add that for the Theorem itself, with $|z_j|\le\frac34$, the bound is exact. The subcube with
   $|z_j|=\frac34$ has $\lambda_{\min}=4^{-m}=k^{-2}$. The $\log_2(2+\sqrt2)$ lower limit concerns stabilizer letters only.
5. In the Corollary, state $k\ge1$ explicitly.
