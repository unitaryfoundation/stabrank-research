# Referee reports

Each section below is one referee's report, moved here unchanged by `scripts/consolidate_round.py` (only the heading levels were shifted).

# referee-s42820

### 06-referee-S42820

Referee of [[S42820]] (card `ledger/cards/S42820-compressed-chain-span-has-linear-extent.md`), proof
`attacks/auto-S42216-n-aware-conditioning/README.md#05-compressed-chain-span`. Fresh referee, not the author. Date 2026-12-02.

**Verdict: Correct** (with optional minor fixes, listed at the end; none affects the Statement).

#### 1. Lemma A
Checked. With $e_k=[\ell_k=0]$, $o_k=[\ell_k=1]$: $u_k=\psi_{k-1}(e_k-o_k)$ and $\psi_{k-1}=\psi_{k-1}(e_k+o_k)$, so
$\psi_{k-1}e_k=\frac12(\psi_{k-1}+u_k)$, $\psi_{k-1}o_k=\frac12(\psi_{k-1}-u_k)$. Hence, explicitly,
$\psi_k=\beta\psi_{k-1}+\alpha u_k$ and $B_k=\alpha\psi_{k-1}+\beta u_k$ with $\alpha=\frac{1-i}2$, $\beta=\frac{1+i}2$.
Induction from $\psi_0=u_0$ gives the inclusion. The hypothesis "every $\ell_k\ne0$" is not needed for the inclusion.
Stabilizer: for 0/1 lifts, $a\oplus b=a+b-2ab$, so $\ell(x)\equiv\sum_iv_ix_i-2\sum_{i<i'}v_iv_{i'}x_ix_{i'}\pmod4$, and
$Q=\sum_{r<k}\ell_r+2\ell_k$ has the form (integer linear) $+\,2\,$(quadratic over $\mathbb F_2$). So $u_k=i^{c\cdot x}(-1)^{q(x)}$,
a full-support stabilizer state in the form recorded in [[S0001]] (Description). Unit norm in $\langle f|g\rangle=\mathbb E\overline fg$.

Remark (not needed). The change of basis $\Phi\to(u_0,\dots,u_L)$ is triangular with diagonal $(1,\beta,\dots,\beta)$, so
in fact $\mathrm{span}\,\Phi=\mathrm{span}\{u_k\}$ whenever the $u_k$ are independent; on $E$ this already gives (1) of [[S40641]].

#### 2. Lemma B
Formula for $Q$. For $j\ge1$: $\overline{u_j}u_k=\overline{\psi_{j-1}}\psi_{k-1}(-1)^{\ell_j+\ell_k}=i^{\ell_j+\dots+\ell_{k-1}}(-1)^{\ell_j}(-1)^{\ell_k}$,
so $Q=\sum_{W_{jk}}\ell+2\ell_j+2\ell_k$ with $W_{jk}=(\ell_j,\dots,\ell_{k-1})$ (note $\ell_j\in W_{jk}$). For $j=0$: $Q=\sum_{r=1}^{k-1}\ell_r+2\ell_k$,
$W_{0k}=(\ell_1,\dots,\ell_{k-1})$. Both match the proof.

(i) Checked. $\mathrm{span}W=(W^\perp)^\perp$ over $\mathbb F_2$, so $\ell_k\notin\mathrm{span}W$ gives $h\in W^\perp$ with $\ell_k\cdot h=1$.
Then $\ell(x+h)=\ell(x)$ exactly (as 0/1 values) for $\ell\in W$, and the factor $(-1)^{2\ell_j[j\ge1]}$ is a function of
$\ell_j\in W$, so $g$ is fixed and $(-1)^{\ell_k}$ flips. $j=0$, $k=1$: $W=\emptyset$, span $\{0\}$, condition $\ell_1\ne0$,
overlap $\mathbb E(-1)^{\ell_1}=0$. Correct.

(ii) Checked. $\ell(x+h)=\ell(x)+\ell(h)-2\ell(x)\ell(h)\equiv\ell(x)+\ell(h)+2\ell(x)\ell(h)\pmod4$; $2\ell$ is additive mod 4
since $2(a\oplus b)=2a+2b-4ab$. Summing, $Q(x+h)\equiv Q(x)+Q(h)+2\sum_{W}\ell(x)\ell(h)$, and $2m\bmod4$ depends on $m\bmod2$,
which is $x^TA_{jk}h$. The coefficient $3$ of $\ell_j$ is handled ($\ell_j$ once in the sum, $2\ell_j$ additive).
Then $|\sum_xi^Q|^2=\sum_hi^{Q(h)}\sum_x(-1)^{x^TAh}=2^n\sum_{h\in\ker A}i^{Q(h)}$; on $\ker A$ the cross term
$2h^TAh'=0$, so $i^Q$ is a $\mu_4$-character and the sum is $0$ or $|\ker A|=2^{n-\mathrm{rk}A}$. Hence
$|\mathbb Ei^Q|^2\le2^{-\mathrm{rk}A}$. Self-contained; agrees with the Gauss-sum modulus in [[S3505]](3).

#### 3. Lemma C
Checked. The Gram matrix is $(L+1)\times(L+1)$ Hermitian with unit diagonal and at most $L$ off-diagonal entries per row,
each of modulus $\le\frac1{4L}$; Gershgorin gives $\lambda_{\min}\ge1-\frac14=\frac34$. So the $u_k$ are independent and
$v=\sum c_ku_k$ is unique with $\|v\|^2=c^*Gc\ge\frac34\|c\|_2^2$. Under the isometry $f\mapsto2^{-n/2}\sum_xf(x)|x\rangle$ each
$u_k$ is a normalized stabilizer state, so $\Lambda(v)\le\|c\|_1\le\sqrt{L+1}\,\|c\|_2$ and
$\xi(v)=\Lambda(v)^2\le(L+1)\|c\|_2^2\le\frac43(L+1)\|v\|^2$. The bound holds on all of $\mathrm{span}\{u_k\}\supseteq\mathrm{span}\,\Phi$.

#### 4. Theorem
Event $E$. For $j\ge1$, $|W_{jk}|=k-j$; for $j=0$, $|W_{0k}|=k-1$ (and $W_{01}=\emptyset$). Every pair $0\le j<k\le L$ falls in
exactly one case. On $E$: case $w<D$ gives $\ell_k\notin\mathrm{span}W_{jk}$, overlap $0$ by B(i); case $w\ge D$ gives overlap
$\le2^{-D/2}$ by B(ii), and $D\ge2\log_2(2L)+2$ gives $2^{-D/2}\le2^{-\log_2(4L)}=\frac1{4L}$. Lemma C applies.

$\ell_k\ne0$ on $E$: for $k\ge2$, the pair $(k-1,k)$ has $w=1<D$ ($D\ge6$), so $\ell_{k-1},\ell_k$ are independent; for $k=1$
the pair $(0,1)$ has $w=0$ and the condition is $\ell_1\ne0$. Correct (and, as noted, Lemma A does not need it).

Short windows. The $w+1\le D$ vectors $W_{jk}\cup\{\ell_k\}$ have distinct indices ($j,\dots,k$ or $1,\dots,k$), hence are
i.i.d. uniform; the chance that some one lies in the span of the earlier ones is $\le\sum_{t\le D}2^{t-1-n}\le2^{D-n}\le D2^{D-n}$.

Long windows ($w\ge D$). I re-ran the [[S40641]] argument on $A=\sum_{r\in W}\ell_r\ell_r^T$. Split off $D$ of the window's
vectors (say the first $D$) and let $A_0$ be the sum over the rest; $A_0$ is independent of the split-off vectors.
If $\mathrm{rk}A_0\ge2D$, subadditivity gives $\mathrm{rk}A\ge2D-D=D$. Otherwise each intermediate $A_{t-1}$ has rank
$<2D+t-1<3D$; if the next vector $\ell\notin\mathrm{col}A_{t-1}=(\ker A_{t-1})^\perp$ (symmetry), pick $v\in\ker A_{t-1}$ with
$\ell\cdot v=1$; then $A_tv=\ell$, and $\mathrm{col}A_{t-1}\subseteq\mathrm{col}A_t\subseteq\mathrm{col}A_{t-1}+\langle\ell\rangle$, so the rank grows by
exactly 1. Each step fails with probability $\le2^{3D-n}$ given the past, so $\Pr[\mathrm{rk}A<D]\le D2^{3D-n}$. The argument
uses only that $D$ of the window's vectors are i.i.d. uniform and independent of the others; it applies verbatim to
$W_{jk}$ ($j\ge1$) and to $W_{0k}$. Correct.

Union and arithmetic. Pairs: $\binom{L+1}2=\frac{L(L+1)}2\le L^2$. Per pair failure $\le D2^{3D-n}$ in both cases.
With $x=\log_2(2L)\ge2$: $3D<6x+9$, $2\log_2L=2x-2$, $\log_2D<\log_2(2x+3)\le\frac x2+2$ (from $(2x+3)^2\le16\cdot2^x$ for
$x\ge2$: $49\le64$ at $x=2$, and $(2x+3)^22^{-x}$ is decreasing since $(2x+3)\ln2\ge7\ln2>4$). Sum $+3<8.5x+12<9x+14\le n$,
so $L^2D2^{3D-n}<2^{-3}=\frac18$. I rechecked this display in the S40641 proof; it is correct.

Total. The S40641 events: plateau length ($\le\frac14$), triple hits ($\le\frac14$), its pair event for (1) ($\le\frac18$);
(2) is deterministic. Adding $\Pr[E^c]<\frac18$: total $<\frac34<1$. On the complement of the union, (1)-(3) of [[S40641]]
hold by its proof and the extent bound holds by Lemmas A-C. Correct.

#### 5. Statement versus proof
The Statement's hypotheses ($L\ge2$, $n\ge9\log_2(2L)+14$), objects ($\psi_k$, $B_k$, $\Phi$, $u_0=1$, $u_k=\psi_{k-1}(-1)^{\ell_k}$),
quantifiers (there exist $\ell_1,\dots,\ell_L$ with (1)-(3) of [[S40641]] and the bound for every $v\in\mathrm{span}\,\Phi$), the
constant $\frac43(L+1)$, the inclusion $\mathrm{span}\,\Phi\subseteq\mathrm{span}\{u_k\}$, "full-support stabilizer states", and
$\lambda_{\min}(G(u))\ge\frac34$ are exactly what the Theorem and Lemmas A-C prove. The bound is homogeneous of degree 2,
consistent with $\xi(v)\ge\|v\|^2$ and with the normalization $\langle f|g\rangle=\mathbb E\overline fg$ of [[S40641]].
The Description's claims ("$s=L+1>n^2$ at $n=\lceil s^\alpha\rceil$", "no heavy Pauli", "$\lambda_{\min}<2^{-(s-1)}$") are
those of [[S40641]] for large $s$; no claim about general spans or [[S41800]]/[[S41810]] is made.

#### Minor fixes (optional)
1. `uses`: the extent $\xi=\Lambda^2$ is defined in [[S2301]] (as [[S42216]] cites it); consider adding S2301 to `uses`.
2. Lemma C: say once that phase functions are identified with states by $f\mapsto2^{-n/2}\sum_xf(x)|x\rangle$, so $\|u_k\|=1$
   means $\Lambda(u_k)\le1$.
3. Lemma A: the hypothesis "every $\ell_k\ne0$" is unnecessary; one may also record the equality
   $\mathrm{span}\,\Phi=\mathrm{span}\{u_k\}$ on $E$ (triangular change of basis $B_k=\alpha\psi_{k-1}+\beta u_k$, $\beta\ne0$),
   which makes the pair event of [[S40641]] redundant for (1).
4. Short windows: the bound $D2^{D-n}$ can be $2^{D-n}$; immaterial.

None of these changes the Statement or the verdict: **Correct**.
