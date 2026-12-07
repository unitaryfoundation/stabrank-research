# Referee reports

Each section below is one referee's report, moved here unchanged by `scripts/consolidate_round.py` (only the heading levels were shifted).

# 04-referee-s46260

## Referee report: S46260

Card: `ledger/cards/S46260-LOWCAP-holds-for-near-symmetric-stabilizer-lists-of-any-length-and-CAP-poly-for-permutation-invariant-spans.md`
Proof: `attacks/auto-S44260-lowcap/README.md#03-agent-enumerators`, section 3.4.
Uses: S43700, S43701, Lemmas 2 and 3 of `attacks/auto-S42940-symmetric-capture/README.md`.

### 1. Statement as written

$F=\cos^2(\pi/8)=(2+\sqrt2)/4$, $\beta=\log_2(1/F)$, $t_n=|T\rangle^{\otimes n}$, $\mathrm{cap}_V=\|P_Vt_n\|^2$.
1. $n\ge300$, $0\le J\le n/80$, $r=8J$, stabilizer states $s_1,\dots,s_d$ in $\bigoplus_{j\le J}E_j$, $d$ arbitrary:
   $\mathrm{cap}_V\le9(r+1)\binom nrF^n$; and for $J\le n/240$,
   $\mathrm{cap}_V\le9(\frac n{30}+1)2^{-(\beta-H(1/30))n}$ with $\beta-H(1/30)>0.0175$.
2. Every $n\ge1$, every $S_n$-invariant $W$ spanned by stabilizer states, $D=\dim W$: $\mathrm{cap}_W\le2^{70}D^9F^n$.

The proof file (section 3.4) states Theorem 3.5 in the form $6(r+1)\binom nrF^n/(1-\epsilon)$ with $\epsilon\le0.3$,
and Corollary 3.6 with the constant $15$; the card's constants are $9$ in both places. I check that the card's
constants follow (they do, see 2.5 and 2.7).

Sources read: the card; S43700; S43701; Lemmas 2, 3 (and 6, Theorem 7) of
`attacks/auto-S42940-symmetric-capture/README.md`; section 3.4 of `README.md#03-agent-enumerators`.

### 2. Step-by-step check

#### 2.1 Lemma 3.4 (symmetrisation). Correct.
$\mathrm{cap}_V=\sup_{0\ne w\in V}|\langle w|t_n\rangle|^2/\|w\|^2$. Since $\Pi t_n=t_n$ and $\Pi$ is self-adjoint,
$\langle w|t_n\rangle=\langle\Pi w|t_n\rangle$. If $\Pi w=0$ the ratio is $0$; otherwise $\|\Pi w\|\le\|w\|$ gives
ratio $\le|\langle\Pi w|t_n\rangle|^2/\|\Pi w\|^2\le\mathrm{cap}_{\Pi V}$. Only this inequality and monotonicity
($\Pi V\subseteq U\Rightarrow\mathrm{cap}_{\Pi V}\le\mathrm{cap}_U$) are used later. The equality
$\mathrm{cap}_{\Pi V}=\mathrm{cap}_{\bar V}$ is also right: $\bar V$ is invariant, README Lemma 2 gives
$\mathrm{cap}_{\bar V}=\mathrm{cap}_{\bar V\cap\mathrm{Sym}}$; $\Pi\in\mathbb C[S_n]$ maps $\bar V$ into $\bar V\cap\mathrm{Sym}$
and fixes $\bar V\cap\mathrm{Sym}$, so $\bar V\cap\mathrm{Sym}=\Pi\bar V=\mathrm{span}\{\Pi\pi w\}=\Pi V$. Not needed for the card.

#### 2.2 S43700(3) applies and gives $|R|\le8J$. Correct.
S43700(3) needs $n\ge6$ and $16J(n+1)/n\le n/2$, and its last sentence gives $|R|\le8J$ when $J\le n/64$, $n\ge6$.
With $n\ge300$, $J\le n/80$: $16J(n+1)/n\le(n+1)/5\le n/2$ and $n/80\le n/64$. Each $s_i\in\bigoplus_{j\le J}E_j$
is exactly the hypothesis of S43700 with this $J$. So each $s_i=|0_\sigma\rangle^{\otimes B}\phi_0+|1_\sigma\rangle^{\otimes B}\phi_1$
with $\sigma=\sigma_i$ and $|R_i|\le8J=r$. (Independent check of the $8J$: from the README proof,
$|B|\ge n-(n+1)/5$ here and $|R||B|\le2N\le4J(n+1)$, so $|R|\le20J(n+1)/(4n-1)\le8J$ for $n\ge2$.)
For $J=0$, $R=\emptyset$. $B\ne\emptyset$ since $|B|\ge n-(n+1)/5>0$.

#### 2.3 Symmetrised states lie in the stated Dicke spans. Correct.
In the $\sigma$-basis every support string of $s_i$ is constant on $B$, so its weight lies in
$[0,|R_i|]\cup[|B|,n]\subseteq K=[0,r]\cup[n-r,n]$. A qubit permutation maps $\sigma$-basis strings to
$\sigma$-basis strings of the same weight, and $\Pi|x_\sigma\rangle=\binom n{|x|}^{-1/2}D^\sigma_{|x|}$. Hence
$\Pi s_i\in U_{\sigma_i}=\mathrm{span}\{D^\sigma_k:k\in K\}$ and $\Pi V\subseteq U=U_X+U_Y+U_Z$. (The remark that
$\Pi$ commutes with $U^{\otimes n}$ is true but unnecessary.) Since $r\le n/10<n/2$, the two intervals of $K$ are
disjoint and $|K|=2(r+1)$, so $U$ has a spanning set of $m=6(r+1)$ unit vectors.

#### 2.4 Cross-basis overlaps and Gershgorin. Correct.
The $\pm1$ eigenbases of $X,Y,Z$ on one qubit are mutually unbiased, so for $\sigma\ne\tau$ every pair of
$n$-qubit basis strings has $|\langle x_\sigma|y_\tau\rangle|=2^{-n/2}$. Expanding
$D^\sigma_k=\binom nk^{-1/2}\sum_{|x|=k}|x_\sigma\rangle$ gives
$|\langle D^\sigma_k|D^\tau_l\rangle|\le\binom nk^{-1/2}\binom nl^{-1/2}\cdot\binom nk\binom nl2^{-n/2}=\sqrt{\binom nk\binom nl}\,2^{-n/2}$.
For $k\in K$, $\binom nk=\binom n{\min(k,n-k)}\le\binom nr$ because $\min(k,n-k)\le r\le n/2$. So every
off-diagonal entry of the Gram matrix $\Gamma$ is $0$ (same basis: disjoint supports) or $\le\binom nr2^{-n/2}$
(different bases). Each row has at most $4(r+1)$ nonzero off-diagonal entries, so Gershgorin gives
$\lambda_{\min}(\Gamma)\ge1-4(r+1)\binom nr2^{-n/2}\ge1-\epsilon$ with the proof's $\epsilon=6(r+1)\binom nr2^{-n/2}$
(valid, slightly loose). For $u=\sum c_\alpha e_\alpha$: Cauchy-Schwarz gives
$|\langle u|t_n\rangle|^2\le\|c\|^2\sum_\alpha|\langle e_\alpha|t_n\rangle|^2$ and $\|u\|^2=c^*\Gamma c\ge(1-\epsilon)\|c\|^2$,
so $\mathrm{cap}_U\le(1-\epsilon)^{-1}\sum_\alpha|\langle e_\alpha|t_n\rangle|^2$.

#### 2.5 Numerics for $\epsilon$. Correct.
$r=8J\le n/10$, so $\binom nr\le2^{H(r/n)n}\le2^{H(0.1)n}$ with $H(0.1)=0.46900$ ($\le0.469$). Hence
$\epsilon\le g(n):=6(\frac n{10}+1)2^{-0.031n}$. $\frac d{dn}\ln g=\frac1{n+10}-0.031\ln2=\frac1{n+10}-0.02149<0$
for $n>37$, so $g$ is decreasing on $n\ge300$. $g(300)=186\cdot2^{-9.3}=186/630.3=0.2951\le0.3$.
Thus $6/(1-\epsilon)\le6/0.7=8.571\le9$, and with 2.6 the constant $9(r+1)$ of the card follows.

#### 2.6 Overlaps with $t_n$, including $k\in[n-r,n]$. Correct.
With $a_0=\langle0_\sigma|T\rangle$, $a_1=\langle1_\sigma|T\rangle$:
$\langle D^\sigma_k|t_n\rangle=\binom nk^{-1/2}\sum_{|x|=k}a_0^{n-k}a_1^k=\binom nk^{1/2}a_0^{n-k}a_1^k$, so
$|\langle D^\sigma_k|t_n\rangle|^2=\binom nkp^{n-k}(1-p)^k$, $p=|a_0|^2$. Direct computation: $Z$: $p=\frac12$;
$X$: $|\langle+|T\rangle|^2=|1+e^{i\pi/4}|^2/4=F$; $Y$: $|\langle+i|T\rangle|^2=|1+e^{-i\pi/4}|^2/4=F$ (and $1-F$ if the
eigenvectors are labelled the other way). In all cases $\max(p,1-p)\le F$, so the term is $\le\binom nkF^n$,
and $\binom nk\le\binom nr$ for every $k\in K$ including $k\in[n-r,n]$ (symmetry $\binom nk=\binom n{n-k}$, as in 2.4).
With $m=6(r+1)$ terms: $\sum_\alpha|\langle e_\alpha|t_n\rangle|^2\le6(r+1)\binom nrF^n$. Combined with 2.4, 2.5:
$\mathrm{cap}_V\le\mathrm{cap}_{\Pi V}\le\mathrm{cap}_U\le\frac{6}{1-\epsilon}(r+1)\binom nrF^n\le9(r+1)\binom nrF^n$.
Part 1, first claim: proved.

#### 2.7 The $J\le n/240$ consequence and entropy numerics. Correct.
$J\le n/240\le n/80$, so part 1 applies; $r=8J\le n/30\le n/2$, so $r+1\le\frac n{30}+1$ and
$\binom nr\le2^{H(r/n)n}\le2^{H(1/30)n}$ ($H$ increasing on $[0,\frac12]$). Hence
$\mathrm{cap}_V\le9(\frac n{30}+1)2^{H(1/30)n}F^n=9(\frac n{30}+1)2^{-(\beta-H(1/30))n}$.
Numerics (by hand, to 7 digits): $\ln F=\ln0.85+\ln1.0041805=-0.1625189+0.0041717=-0.1583472$, so
$\beta=0.1583472/0.6931472=0.2284467$. $H(1/30)=\frac{\log_230}{30}+\frac{29}{30}\log_2\frac{30}{29}
=0.1635630+0.9666667\cdot0.0489096=0.2108423$. So $\beta-H(1/30)=0.017604>0.0175$ (margin $10^{-4}$,
enough). The proof file's Corollary 3.6 writes the constant $15$; the card's $9$ is the sharper one and is
what Theorem 3.5 (with 2.5) gives. Part 1, second claim: proved.

#### 2.8 Schur-Weyl dimension bound (README Lemma 3). Correct.
$(\mathbb C^2)^{\otimes n}=\bigoplus_jS_j\otimes V_j$ with $f_j=\binom nj-\binom n{j-1}$. Using
$\binom n{j-1}=\binom nj\frac j{n-j+1}$, $f_j=\binom nj\frac{n-2j+1}{n-j+1}$. For $j\le n/2$: $n-2j+1\ge1$ and
$n-j+1\le n+1$, so $f_j\ge\binom nj/(n+1)$; and $\frac{n-2j+1}{n-j+1}\ge\frac12\iff n+1\ge3j$, true for $j\le n/80$,
so $f_j\ge\frac12\binom nj$ there. In Cor. 3.7: the isotypic projector $P_{E_J}$ is a central idempotent of
$\mathbb C[S_n]$, so $0\ne P_{E_J}s_1\in W\cap E_J$; this is a nonzero invariant subspace of $E_J\cong S_J\otimes V_J$,
of the form $S_J\otimes M$ with $M\ne0$, so $D\ge f_J$. Here $J$ is the largest $j$ with $P_{E_j}s_i\ne0$ over the
list, so every $s_i\in\bigoplus_{j\le J}E_j$, which is the hypothesis of part 1.

#### 2.9 Part 2, all cases. Correct.
*$W=0$:* trivial ($0\le0$). Otherwise $D\ge1$. A spanning list of stabilizer states exists and lies in $W$.
*$n<300$:* $\mathrm{cap}\le1$ and $F^{-n}\le F^{-299}=2^{68.31}<2^{70}$, so $1\le2^{70}F^n\le2^{70}D^9F^n$.
(The proof file writes $F^{-300}=2^{68.6}$; the true value is $2^{68.53}$. Harmless.)
*$n\ge300$, $J>n/80$:* $j_0=\lceil n/80\rceil\le J\le\lfloor n/2\rfloor$ and $\binom nj$ is increasing on $[0,n/2]$, so
$\binom nJ\ge\binom n{j_0}\ge(n/j_0)^{j_0}$. The function $j\mapsto j\ln(n/j)$ has derivative $\ln(n/j)-1>0$ for $j<n/e$,
and $n/80\le j_0<n/80+1<n/e$, so $(n/j_0)^{j_0}\ge80^{n/80}=2^{0.07902n}\ge2^{0.079n}$. Then
$D^9F^n\ge2^{(0.711-0.22845)n}(n+1)^{-9}\ge2^{0.482n}(n+1)^{-9}$; at $n=300$ the exponent is
$144.6-9\log_2301=144.6-74.1>0$, and $0.482n-9\log_2(n+1)$ is increasing for $n\ge27$. So $\mathrm{cap}\le1<D^9F^n$.
*$n\ge300$, $J=0$:* part 1 with $r=0$ gives $\mathrm{cap}\le9F^n\le2^{70}D^9F^n$.
*$n\ge300$, $1\le J\le n/80$:* $\binom n{8J}\le(en/8J)^{8J}\le(n/J)^{8J}\le\binom nJ^8$ (using $e<8$ and
$\binom nJ\ge(n/J)^J$); $\binom nJ\le2f_J\le2D$ by 2.8; and $D\ge\frac12\binom nJ\ge\frac n2\ge\frac n{10}+1\ge r+1$
for $n\ge3$. So $\mathrm{cap}\le9\cdot2^8D^9F^n=2304\,D^9F^n\le2^{70}D^9F^n$. Part 2: proved.

### 3. Required fixes

All are wording only; none affects the Statement.

- **R1 (wording).** Theorem 3.5 in the proof file should end with the explicit consequence
  $\mathrm{cap}_V\le9(r+1)\binom nrF^n$ (from $6/(1-\epsilon)\le6/0.7<9$), since that is the form the card states
  and Cor. 3.7 uses. Cor. 3.6 should use the constant $9$ (it writes $15$, which is valid but not the card's).
- **R2 (wording).** $J$ should be declared an integer (defects are integers), or $r=8\lfloor J\rfloor$; otherwise
  $\binom nr$ with $r=8J$ is undefined. The card's Statement already reads naturally with integer $J$; a note in
  the proof file suffices.
- **R3 (wording).** Cor. 3.7, $n<300$: $F^{-300}=2^{68.53}$, not $2^{68.6}$ (and $F^{-299}$ is what is needed).
- **R4 (wording, optional).** In Thm 3.5(2) each Gram row has at most $4(r+1)$ nonzero off-diagonal entries, so
  $\epsilon=4(r+1)\binom nr2^{-n/2}$ would do; the stated $6(r+1)$ is a valid upper bound. In (3), $p$ may also be
  $1-F$ depending on the labelling of $|0_\sigma\rangle$; the text's $\max(p,1-p)\le F$ already covers it.
- **R5 (wording, optional).** The card's `uses` lists S43700, S43701 but the proof also relies on README Lemma 3
  (Schur-Weyl dimensions $f_j\ge\binom nj/(n+1)$, $f_j\ge\frac12\binom nj$ for $j\le n/80$), which is not a card.
  It is standard and verified in 2.8; mentioning it in the Description would make the dependency visible.
  README Lemma 2 is used only for the equality in Lemma 3.4, which the card does not need.

No gaps. Every constant in the Statement ($n\ge300$, $J\le n/80$, $9(r+1)$, $J\le n/240$ with $9(\frac n{30}+1)$,
$\beta-H(1/30)=0.01760>0.0175$, $2^{70}D^9F^n$ for all $n\ge1$ including $J=0$ and $n<300$) is justified.

### 4. Verdict

Verdict: Correct
