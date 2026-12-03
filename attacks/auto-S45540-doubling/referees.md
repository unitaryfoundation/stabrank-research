# Referee reports

Each section below is one referee's report, moved here unchanged by `scripts/consolidate_round.py` (only the heading levels were shifted).

# 03-referee-s45780-s45781-s45783

## Referee report: S45780, S45781, S45783

Referee: independent agent (not the prover), 2026-12-03.
Sources checked: ledger cards S45780, S45781, S45783, S45540, S45782, S45543;
attacks/auto-S45540-doubling/README.md sections "# 01-doubling", "# 02-nwk-implies-rcf1";
attacks/auto-S45540-dual-reed-muller-low-weight/README.md section "# 01-reduction".

### S45780

Claim: for even $w$ with $5n+5\le w\le2^{n/2-1}$, $N_{2w}(n)\ge2^{nw-n(n-1)/2-2}/(w!\cdot2w\cdot2^w)$.
Proof: README `# 01-doubling`, Lemmas A, B, C and Theorem 1. Checked line by line.

**Lemma A(i), the Fourier identity.** $D_2=\binom n{\le2}=1+n+\binom n2$ multilinear monomials form a basis of
$\mathrm{RM}(2,n)$, so $c\mapsto c\cdot\mathrm{ev}_2$ is a bijection onto $\mathrm{RM}(2,n)$. Then
$1[\sum_j\mathrm{ev}_2(x_j)=0]=2^{-D_2}\sum_c(-1)^{\sum_jf_c(x_j)}$, and summing over tuples gives
$T_m=2^{-D_2}\sum_fB(f)^m$. Correct.

**Lemma A(ii).** For even $m$ every $B(f)^m\ge0$; $f=0,1$ give $B=\pm2^n$, so $T_m\ge2\cdot2^{nm-D_2}$. Correct.

**Lemma A(iii), Dickson and the counting.**
- $\beta_f(x,y)=f(x+y)+f(x)+f(y)+f(0)$ is alternating bilinear of even rank $2h$. In a symplectic basis
  $f=\sum_{i\le h}y_{2i-1}y_{2i}+L+c$, so $B(f)\in\{0,\pm2^{n-h}\}$. For $h=0$, $f$ is affine and $B(f)=0$ unless $f$ is constant. Correct.
- $\beta_f(e_i,e_j)$ is the coefficient of $x_ix_j$, so $\beta_f$ fixes the quadratic part; the remaining
  linear part and constant give $2^{n+1}$ functions per form. Correct.
- Matrices of rank $r$ factor as $UV^{\mathsf T}$ with $U,V\in\mathbb F_2^{n\times r}$: at most $2^{2nr}=2^{4hn}$
  for $r=2h$. Crude but valid. Hence at most $2^{n+1+4hn}$ functions of rank $2h$.
- Geometric sum: ratio $\rho=2^{4n-m}$. $\rho\le1/2$ needs only $m\ge4n+1$; then $\sum_{h\ge1}\rho^h\le2\rho$, so the
  nonconstant terms total at most $2^{nm}2^{n+1}\cdot2\cdot2^{4n-m}=2^{nm}2^{5n+2-m}$, which is $\le2^{nm-1}$ iff $m\ge5n+3$.
  Recomputed; the threshold $5n+3$ is exactly what this sum needs. Hence $T_m\le\frac52\,2^{nm-D_2}\le3\cdot2^{nm-D_2}$. Correct.

**Lemma B, removing repeated entries.**
- For a fixed pair $i<j$, the balanced tuples with $x_i=x_j$ are exactly: $x_i$ free ($2^n$) times a balanced $(w-2)$-tuple,
  since $\mathrm{ev}_2(x_i)+\mathrm{ev}_2(x_j)=0$. Count $2^nT_{w-2}$, and $w-2\ge5n+3$ gives at most $3\cdot2^{nw-n-D_2}$.
- Union over $\binom w2\le w^2/2$ pairs: at most $\frac32w^2\,2^{nw-n-D_2}$. With $w\le2^{n/2-1}$, $w^2\le2^{n-2}$,
  so this is at most $\frac38\,2^{nw-D_2}$. With (ii) (here $w$ even is used), distinct-entry balanced tuples
  number at least $(2-\frac38)2^{nw-D_2}\ge2^{nw-D_2}$. Recomputed. Correct.
- Each 2-balanced $w$-set comes from exactly $w!$ ordered distinct tuples. Correct.

**Lemma C, doubling.** $0\in S+S$, so $t\ne0$. Disjointness: $x+t=y$ with $x,y\in S$ gives $t\in S+S$. For $\deg f\le3$,
$\sum_{S\cup(S+t)}f=\sum_{x\in S}D_tf(x)$, and for a monomial $x_A$, $\prod_{i\in A}(x_i+t_i)-x_A$ expands into
products over proper subsets of $A$, so $\deg D_tf\le2$ and the sum vanishes since $S$ is 2-balanced. Correct.

**Theorem 1.**
- Choices of $t$: $|S+S|\le w^2\le2^{n-2}$, so at least $2^n-2^{n-2}\ge2^{n-1}$. Correct.
- Fibre: if $S\cup(S+t)=T$ (disjoint), then $T+t=T$, so $t\in G_T$, a subgroup with $T$ a union of its cosets, hence
  $|G_T|\le2w$. Given $t$, $T$ splits into $w$ pairs $\{x,x+t\}$. I checked that $S$ meets each pair exactly once:
  both in $S$ forces $x+t\in S\cap(S+t)$; neither in $S$ forces $x\in S+t$, so $x+t\in S$. So at most $2^w$ sets $S$,
  and the fibre bound $2w\cdot2^w$ holds (generous, since $t\ne0$ and $S$ must also be 2-balanced).
- Arithmetic: $-D_2+n-1=-1-n-\binom n2+n-1=-n(n-1)/2-2$. Recomputed. Correct.
- The hypotheses of the Statement match those of Theorem 1 exactly (even $w$, $5n+5\le w\le2^{n/2-1}$). The range is
  empty for small $n$ (nonempty from about $n=15$), which makes "every $n\ge1$" vacuous there, not false.

**Minor remarks (outside the Statement, no fix to the claim needed).**
- README "Card and method" says the Fourier count works "once $w\ge3n+4$"; the proof needs $w\ge5n+5$. Align the summary.
- Card Description, "Consequence": "the count is $2^{(1/2-1/(2K)-o(1))Wn}$" should read "the count is at least ...";
  Theorem 1 is only a lower bound.

Verdict: Correct.

### S45781

Claim: for every $\gamma<1/2$, integer $K\ge12$ with $K>1/(1-2\gamma)$, and $C\ge1$, there is $n_0$ such that every
$n\ge n_0$ has an even $W\le Kn$ with $N_W(n)>C^W2^{\gamma Wn}$; hence NW (S45540) is false.
Proof: README `# 01-doubling`, Corollary 2, using Theorem 1 (S45780, verified above).

**Choice of $W$.** $w=2\lfloor Kn/4\rfloor$, $W=2w=4\lfloor Kn/4\rfloor$. $Kn$ is an integer, so $Kn-4<W\le Kn$; $w$ is even;
$w\ge Kn/2-2\ge6n-2\ge5n+5$ for $n\ge7$ (uses $K\ge12$); $w\le Kn/2\le2^{n/2-1}$ for large $n$. Theorem 1 applies. Correct.

**Lower bound.** Theorem 1 gives $\log_2N_W\ge nw-\frac{n(n-1)}2-2-\log_2w!-\log_2(2w)-w$. With $nw=\frac12nW$,
$-\frac{n(n-1)}2\ge-\frac{n^2}2$, $\log_2w!\le w\log_2w$, and $w+\log_2(2w)+2\le2w=W$ (true for $w\ge6$), the loss is at most
$w\log_2w+W\le2w\log_2w+2w=W\log_2W$. So $\log_2N_W\ge\frac12nW-\frac12n^2-W\log_2W$. Recomputed. Correct.

**Comparison.** Dividing by $Wn$: $\frac12-\frac n{2W}-\frac{\log_2W}n$, with $\frac n{2W}\le\frac n{2(Kn-4)}\to\frac1{2K}$ and
$\frac{\log_2W}n\le\frac{\log_2(Kn)}n\to0$; the right side gives $\frac{\log_2C}n+\gamma\to\gamma$. The condition
$\frac12-\frac1{2K}>\gamma$ is equivalent to $K>1/(1-2\gamma)$ (note $1-2\gamma>0$). So the inequality holds for all
$n\ge n_0(\gamma,K,C)$, which is the "for every $n\ge n_0$" of the Statement. Correct.

**Quantifiers against NW.** NW: $\exists\gamma<1/2\ \forall K\ge1\ \exists C_K\ \forall n\ge1\ \forall\,1\le w\le Kn$:
$N_w(n)\le C_K^w2^{\gamma wn}$. Given NW's $\gamma$, pick an integer $K\ge12$ with $K>1/(1-2\gamma)$, take NW's $C_K$, and
apply the Statement with $C=\max(C_K,1)$ (if $C_K<1$ the bound with $C=1$ is weaker, so a violation of it also violates
$C_K$). The witness has $1\le W\le Kn$ since $W>Kn-4>0$. So NW fails. The order "$\gamma$ before $K$" is exactly what
is exploited, as stated. Correct.

**Minor remarks (no change to the Statement).**
- README Corollary 2 says "infinitely many $n$"; its proof gives all large $n$, as the card states. Harmonise.
- The consequence "$\gamma_K\ge\frac12-\frac1{2K}$" (README Remarks, S45782 Description) follows by contraposition only
  for integer $K\ge12$; for a non-integer $K$ one gets $\gamma_K\ge\frac12-\frac1{2\lfloor K\rfloor}$. Cosmetic.

Verdict: Correct.

### S45783

Claim: NW_K (S45782) implies RCF1 (S45543). Proof: README `# 02-nwk-implies-rcf1`, Theorem 3, which reruns
`attacks/auto-S45540-dual-reed-muller-low-weight/README.md#01-reduction` (the proof of S45544). I re-checked that
proof in full and located every use of the hypothesis.

**Steps that do not use NW (re-checked).**
- Step 0: adding $q'$ of degree $\le2$ multiplies $u_p$ by the diagonal Clifford $\mathrm{diag}((-1)^{q'})$, so $F(u_p)$
  depends only on the cubic part; this handles a $q$ that depends on the $a_{ijk}$, and $p$ may be taken uniform in $\mathrm{RM}(3,n)$. Correct.
- Step 1: $|\langle s,u_p\rangle|\le2^d2^{-d/2}2^{-n/2}$, so the square is $\le2^{d-n}\le2^{-(1-\epsilon)n}$ for $d\le\epsilon n$. Correct.
- Step 2: $\mathbb E_p(-1)^{\sum_jp(z_j)}=1[\sum_j\mathrm{ev}(z_j)=0]$ for uniform $p\in\mathrm{RM}(3,n)$; with $|g|=1$ the
  triangle inequality gives $\mathbb E|\Sigma_s|^{2t}\le M_t(A)$; an affine bijection $\mathbb F_2^d\to A$ preserves
  degree $\le3$ both ways, so $M_t(A)=M_t(d)$. Correct.
- Step 3 encoding: $O$ (odd-multiplicity values) is 3-balanced of even size $w\le2t$; one recorded position per point of
  $O$ ($\le(2t)^w$); the other $2t-w$ positions have all multiplicities even (extra copies of points of $O$ come in even
  number), so $\le(2t-w-1)!!\le(2t)^{t-w/2}$ pairings and $2^{d(t-w/2)}$ values. Product and sum recomputed:
  $M_t(d)\le(2t)^t2^{dt}\sum_wN_w(d)(2t)^{w/2}2^{-dw/2}$. Correct.

**Use 1 (end of Step 3).** For every even $w$ with $1\le w\le2t$ one needs $N_w(d)\le C_K^w2^{\gamma_Kwd}$. NW_K at
dimension $d$ covers $1\le w\le Kd$, and $w\le2t\le Kd$. The $w=0$ term is $N_0=1$. Then the $w$-th term is $\le q^w$
with $q=C_K\sqrt{2t}\,2^{-(1/2-\gamma_K)d}$, and $q\le1/2$ gives sum $\le1+q/(1-q)\le2$. One $K$, one $(\gamma_K,C_K)$. Correct.

**Use 2 (Step 4).** $\epsilon\in(0,1/4)$, $t=\lceil n/\epsilon\rceil$, $K=3/\epsilon^2$, $d>\epsilon n$ (integer).
- $Kd>3n/\epsilon\ge2n/\epsilon+2\ge2t$ once $n\ge2\epsilon$. Correct.
- $q\le C_K\sqrt{3n/\epsilon}\,2^{-(1/2-\gamma_K)\epsilon n}$, using $2t\le3n/\epsilon$ and $1/2-\gamma_K>0$ with $d>\epsilon n$.
  The bound is uniform in $d$ and tends to $0$, so $q\le1/2$ for $n\ge n_1(\epsilon)$, where $n_1$ depends only on
  $\epsilon$ through $K,\gamma_K,C_K$. This is where $\gamma_K<1/2$ is needed, and only at this $K$. Correct.
- If NW_K is read with integer $K$ only, use $\lceil3/\epsilon^2\rceil$; nothing changes.

**Rest of Step 4 (unchanged, re-checked).**
- Markov: $\Pr[|\Sigma_s|\ge2^{d/2+\epsilon n}]\le2(2t)^t2^{dt}2^{-2t(d/2+\epsilon n)}=2(2t)^t2^{-2t\epsilon n}$, with
  $2t\epsilon n\ge2n^2$ and $(2t)^t=2^{O_\epsilon(n\log n)}$. Correct.
- Stabilizer count: $\log_2\bigl(2^n\prod_{k=1}^n(2^k+1)\bigr)\le n+\frac{n(n+1)}2+\sum_k\frac{2^{-k}}{\ln2}\le\frac{n^2}2+\frac{3n}2+2$. Recomputed. Correct.
- Union bound: failure probability $2^{-3n^2/2+O_\epsilon(n\log n)}\to0$. On success, every $s$ with $d>\epsilon n$ has
  $|\langle s,u_p\rangle|^2=2^{-(n+d)}|\Sigma_s|^2<2^{-(1-2\epsilon)n}$; Step 1 covers $d\le\epsilon n$. So
  $\Pr[F(u_p)>2^{-(1-2\epsilon)n}]\to0$; for a target $\epsilon'$ run with $\epsilon=\min(\epsilon'/2,1/8)$. This is RCF1. Correct.

**Is anything else changed?** No. NW appears nowhere in Steps 0, 1, 2, the encoding of Step 3, Markov, the stabilizer
count or the union bound; the README's Remarks are not part of the proof. Both uses of the hypothesis need it at the
single $K=3/\epsilon^2$ (in every dimension $d$ with $\epsilon n<d\le n$, which NW_K supplies since it holds for all $n\ge1$).
The quantifier order of NW_K ($\forall K\,\exists\gamma_K,C_K$) is therefore sufficient: $\epsilon$ fixes $K$, then
$\gamma_K,C_K$ are constants. The Statement of S45783 matches the Statement of S45543 exactly.

**Minor remark.** The README Remark "forces only $\gamma_K\ge\frac12-\frac{\epsilon^2}6$" assumes $K=3/\epsilon^2$ is an
integer $\ge12$ (see the S45781 remark). Cosmetic, outside the Statement.

Verdict: Correct.
