# Referee reports

Each section below is one referee's report, moved here unchanged by `scripts/consolidate_round.py` (only the heading levels were shifted).

# 01-referee-s43740

## Referee report: S43740

Referee: fresh-context agent, 2026-12-02. Card: `ledger/cards/S43740-connected-ill-conditioned-list-without-heavy-pauli-has-linear-span-extent.md`. Proof: `attacks/auto-S42216-ill-conditioned-cluster/README.md`, sections `# 00-notation` and `# 01-connected-chain`.

### Verdict

**Correct with minor remarks.**

### Summary

Every step of the proof checks: the Gauss-sum lemma (parts 1-3), the Pauli criterion $b=A_Qa$, the span identities, interlacing for item 2, the overlap moduli of item 3, the three-case count of item 4 with the union bound for $F_1$, the five overlap cases of item 5 (exponents, $A_Q$, short-window vanishing, long-window bound via $E$), Gershgorin with $2L$ off-diagonal entries per row, the extent bound, item 1 by dimension count, and the final probability bound. Conditioning on fixed good $\ell$'s and drawing only the $r$'s is legitimate: the proof of S42820 shows that all of its events hold together with positive probability, so one deterministic choice of $\ell$'s exists, and every bound on $F_1,F_2,F_4$ holds for any fixed $\ell$'s with the stated properties. Each item of the card's Statement is exactly what is proved. The remarks below are about presentation only; none changes a statement.

Read: the card, README `# 00-notation` and `# 01-connected-chain`, S0001, S2301, S40641 (card and Theorem 2 of `attacks/round62-dicke-beyond-32-25/07-beyond-sqrt-k-and-tau.md`), S42820 (card and `attacks/auto-S42216-n-aware-conditioning/README.md#05-compressed-chain-span`). I could not open S3505: the Glob tool was not available in this session and shell was forbidden. This does not matter, because the README proves the Gauss-sum facts it uses (part 2 is the explicit computation of S42820 Lemma B(ii)), so S3505 is not load-bearing.

### Step-by-step check

**Notation identities.** $i^f=\beta+\alpha(-1)^f$: $f=0$ gives $\alpha+\beta=1$, $f=1$ gives $\beta-\alpha=i$. $(-i)^f=\alpha+\beta(-1)^f$: $1$ and $\alpha-\beta=-i$. Correct. $2^{-D/2}\le\frac1{4L}$ since $D\ge2\log_2(2L)+2$. Correct.

**Gauss-sum lemma.**
- Part 1. For a 0/1 form, $f(x+h)=f(x)+f(h)-2f(x)f(h)$ in $\mathbb Z$. So $Q(x+h)-Q(x)-Q(h)=-2\sum_fc_ff(x)f(h)\equiv2x^TA_Qh\pmod4$, because $\sum_fc_ff(x)f(h)\equiv x^TA_Qh\pmod2$. Correct; $A_Q$ is additive in the multiset, so merging equal vectors does not change it.
- Part 2. $|\sum_xi^Q|^2=2^n\sum_{h\in\ker A_Q}i^{Q(h)}$, and $Q$ is additive mod 4 on $\ker A_Q$ by part 1, so the sum is $0$ or $|\ker A_Q|$. This gives $|\mathbb E\,i^Q|\le2^{-\mathrm{rk}A_Q/2}$. Correct.
- Part 3. Coefficients are those of distinct vectors (equal vectors merged; the README says so in the parenthesis of (5)). $h$ exists with $g(h)=1$ and $f(h)=0$ on the other forms with $c_f\not\equiv0$, since $g$ is outside their span. Shifting by $h$ fixes those factors, leaves the factors with $c_f\equiv0$ equal to $1$, and turns $i^{c_gg}=(-1)^g$ into its negative. Correct.
- Pauli criterion. With $(X^aZ^bf)(x)=(-1)^{b\cdot(x+a)}f(x+a)$, part 1 gives $X^aZ^bi^Q=(-1)^{a\cdot b}i^{Q(a)}(-1)^{(b+A_Qa)\cdot x}i^Q$, a multiple of $i^Q$ iff $b=A_Qa$; for Hermitian $\theta X^aZ^b$ the multiple is $\pm1$. For $a=0\ne b$ no full-support state is fixed. Correct.
- Independent odd form. If $f\notin\mathrm{span}$ of the other forms with $c\not\equiv0\pmod4$, then $f(x)$ is uniform and independent of their values, and $|\mathbb E\,i^{cf}|=|1+i^c|/2=2^{-1/2}$ for odd $c$. Correct.

**Spans.** $B_k=\alpha\psi_{k-1}+\beta u_k$, $\psi_k=\beta\psi_{k-1}+\alpha u_k$, $Y_k=\beta\psi_{k-1}+\alpha z_k$ (from the identities above). Induction: if $\mathrm{span}(1,B_1,\dots,B_{k-1})=\mathrm{span}(u_0,\dots,u_{k-1})\ni\psi_{k-1}$, then $u_k=\beta^{-1}(B_k-\alpha\psi_{k-1})$ and $B_k$ give equality at step $k$, and $\psi_k$ lies in both. So $\mathrm{span}\,\Phi=\mathrm{span}(u_0,\dots,u_L)$ for every choice of forms (equality, not only inclusion), and $\mathrm{span}\,\Phi^+=\mathrm{span}\,F$ since $\alpha\ne0$ and $\psi_{k-1}\in\mathrm{span}\,\Phi$. Correct.

**Item 2.** S40641(2) is proved deterministically (chain identity), $G(\Phi)$ is a principal submatrix of $G(\Phi^+)$, and Cauchy interlacing gives $\lambda_{\min}(G(\Phi^+))\le\lambda_{\min}(G(\Phi))<2^{-L}$. Correct.

**Item 3.** $\overline{B_k}Y_k=i^{\ell_k+r_k}$, $\overline{Y_k}B_{k+1}=i^{-r_k}\,i^{\ell_k}\,i^{-\ell_{k+1}}$, $\overline1B_1=(-i)^{\ell_1}$. Correct. On $E$: the pair $(0,1)$ has $W_{01}=\emptyset$, so $\ell_1\ne0$; the pair $(k,k+1)$ has window $(\ell_k)$ of length $1<D$, so $\ell_k,\ell_{k+1}$ are independent (and each $\ell_k\ne0$). On $F_2$, $r_k\notin\mathrm{span}\{\ell_k,\ell_{k+1}\}$, so $\{\ell_k,r_k\}$ and $\{\ell_k,r_k,\ell_{k+1}\}$ are independent with odd coefficients $(1,1)$ and $(1,-1,-1)$; peeling one form at a time gives $2^{-1}$ and $2^{-3/2}$. $|\mathbb E(-i)^{\ell_1}|=|1-i|/2=2^{-1/2}$. $\Pr[F_2^c]\le L\cdot4\cdot2^{-n}$. Correct (for $k=L$ the condition is $r_L\notin\mathrm{span}\{\ell_L\}$, which is all that is used).

**Item 4.** Exponents: $1=i^0$ ($A=0=M_0$); $B_k=i^{\ell_1+\dots+\ell_{k-1}-\ell_k}$ ($A=M_k$); $Y_k=i^{\ell_1+\dots+\ell_{k-1}+r_k}$ ($A=M_{k-1}+r_kr_k^T$, also when $r_k$ equals some $\ell_j$, by additivity of $A_Q$). Fix $a\ne0$, $b$ (the case $a=0$ fixes nothing).
- States of $\Phi$: at most $4n+1$ by S40641(3), a deterministic property of the fixed $\ell$'s. Correct.
- $r_k\cdot a=0$: $A_Qa=M_{k-1}a$, so the condition is $M_{k-1}a=b$. The map $k\mapsto j=k-1\in\{0,\dots,L-1\}$ is injective, and $M_ja=b$ says exactly that the state of $\Phi$ with matrix $M_j$ ($1$ for $j=0$, $B_j$ for $j\ge1$) is fixed. So at most $4n+1$. Correct.
- $r_k\cdot a=1$: $A_Qa=M_{k-1}a+r_k$, the condition is $r_k=b+M_{k-1}a$. For fixed $(a,b)$ these are independent events of probability $2^{-n}$ ($M_{k-1}$ is fixed with the $\ell$'s). $F_1$ is defined through the superset events without the side condition $r_k\cdot a=1$, which only helps. $\Pr[F_1^c]\le4^n\binom L32^{-3n}=\binom L32^{-n}\le L^32^{-n}$. Correct.

Total $(4n+1)+(4n+1)+2=8n+4$. Correct. The second bullet reuses the budget of S40641(3) rather than a new event, which is valid.

**Item 5, the cases.** $\psi_{k-1}=i^{\ell_1+\dots+\ell_{k-1}}$, $u_0=1$, $u_j=\psi_{j-1}(-1)^{\ell_j}$, $z_k=\psi_{k-1}(-1)^{r_k}$.
- $u_j,u_k$: S42820 Lemma B on $E$ (zero for short windows since $W_{jk}\cup\{\ell_k\}$ is independent, at most $2^{-D/2}$ for long ones). Correct.
- $u_j,z_k$, $1\le j<k$: $\overline{u_j}z_k=i^{\ell_j+\dots+\ell_{k-1}}(-1)^{\ell_j+r_k}=i^{3\ell_j+\ell_{j+1}+\dots+\ell_{k-1}+2r_k}$, $A_Q=A_{jk}$. For $j=0$: $i^{\ell_1+\dots+\ell_{k-1}+2r_k}$, $A_Q=A_{0k}$. Correct.
- $u_k,z_k$: $(-1)^{\ell_k+r_k}=(-1)^{(\ell_k\oplus r_k)\cdot x}$, mean $0$ iff $r_k\ne\ell_k$, true on $F_2$. Correct.
- $u_j,z_k$, $j>k\ge1$: $\overline{\psi_{j-1}}\psi_{k-1}=i^{-(\ell_k+\dots+\ell_{j-1})}$, so $Q=-(\ell_k+\dots+\ell_{j-1})+2\ell_j+2r_k$, $A_Q=A_{kj}$ with $W_{kj}=(\ell_k,\dots,\ell_{j-1})$, $w=j-k\ge1$. Correct.
- $z_j,z_k$, $1\le j<k$: $Q=\ell_j+\dots+\ell_{k-1}+2r_j+2r_k$, $A_Q=A_{jk}$. Correct.

This covers all pairs of $F$ ($u$-$u$, $u$-$z$ with $j<k$, $j=k$, $j>k$, $z$-$z$).

**Long windows.** $E$ is stated for every pair $0\le j<k\le L$, so it covers $A_{kj}$ with $k<j$ in the fourth case. $\mathrm{rk}A_Q\ge D$ and part 2 give modulus at most $2^{-D/2}\le\frac1{4L}$. Part 2 holds with the coefficient-2 forms present, since they do not enter $A_Q$. Correct.

**Short windows.** In the fourth case $i^{2\ell_j+2r_k}=(-1)^{\ell_j\oplus r_k}=i^{2g}$ pointwise, so $Q$ may be replaced by $-(\text{window})+2g$ with the single form $g=\ell_j\oplus r_k$; likewise $g=r_j\oplus r_k$ in the fifth case. If $g\notin S=\mathrm{span}\,W$, then $g$ is not a window vector, its merged coefficient is exactly $2$, and the other forms with $c\not\equiv0$ lie in $S$; part 3 gives $0$. Given the $\ell$'s (and $r_j$), $g$ is uniform, and $|S|\le2^w\le2^{D-1}$, so $\Pr[g\in S]\le2^{D-n}$. The number of short-window pairs is at most $L^2+\binom L2\le(2L+1)^2$. Length-$0$ window only for $(u_0,z_1)$, $S=\{0\}$, $g=r_1\ne0$ on $F_4$. Correct.

**Gershgorin and extent.** $F$ has $2L+1$ unit vectors, so $2L$ off-diagonal entries per row, each $0$ or at most $\frac1{4L}$: $\lambda_{\min}(G(F))\ge\frac12$. Then $\|v\|^2=c^*G(F)c\ge\frac12\|c\|_2^2$, and since each element of $F$ is a unit stabilizer state, $\xi(v)=\Lambda_S(v)^2\le\|c\|_1^2\le(2L+1)\|c\|_2^2\le2(2L+1)\|v\|^2$ (with $\xi=\Lambda_S^2$ as in S2301 and S42820 Lemma C). Correct.

**Item 1.** $\lambda_{\min}(G(F))>0$ gives $\dim\mathrm{span}\,F=2L+1=|\Phi^+|$ and $\mathrm{span}\,\Phi^+=\mathrm{span}\,F$. Correct.

**Probability.** $D=\lceil2\log_2(2L)+2\rceil<2\log_2(2L)+3$, so $2^D<8(2L)^2=32L^2$. Correct. For $L\ge2$: $L^3+4L\le L^4$ and $(2L+1)^2\le\frac{25}4L^2$, so the sum is at most $L^4+200L^4\le300L^4$. With $2^{-n}\le2^{-14}(2L)^{-9}$ the bound is $300\cdot2^{-23}L^{-5}<1$. Correct.

**Conditioning on the $\ell$'s.** The proof of S42820 bounds the union of the failure events of S40641(3), of S40641(1) and of $E$ by $\frac14+\frac14+\frac18+\frac18<1$, so one fixed $\ell$-tuple has all of them. S43740 uses only deterministic consequences of that tuple: S40641(2) (always true), S40641(3), $E$ (and through it $\ell_k\ne0$ and independence of consecutive pairs). The $r$'s are drawn independently afterwards, and each of the bounds on $F_1,F_2,F_4$ holds for every fixed $\ell$-tuple. Legitimate.

**Statement versus proof.** Items 1-5 of the card match items 1-5 of the README theorem and what the proof establishes. The card's preamble ("$2L+1$ full-support stabilizer states") holds: each element is $i^Q$ with $Q$ an integer combination of 0/1 forms, a $\mathbb Z_4$-quadratic phase (S0001).

### Required fixes

None.

### Optional remarks

1. Close-graph threshold. README item 3 says the close graph is connected "at any threshold $\eta\le2^{-3/2}$". This holds only if an edge means overlap $\ge\eta$; with a strict $>\eta$ the edges $Y_k$-$B_{k+1}$ drop out at $\eta=2^{-3/2}$. State the convention, or write "$\eta<2^{-3/2}$". The card's Statement only gives the overlaps, so it is unaffected; the title's "single close-graph cluster" should read with the same convention.
2. Gauss-sum lemma, part 3. Say once in the lemma, not only in the parenthesis of (5), that the coefficients $c_f$ belong to distinct vectors (equal forms merged, coefficients summed). Part 3 is false for an unmerged multiset: $Q=2g+2g$ has a "coefficient 2" form outside the span of the others, yet $\mathbb E\,i^Q=1$.
3. Fourth and fifth cases of (5). The proof applies part 3 to $g=\ell_j\oplus r_k$ (resp. $r_j\oplus r_k$), while $Q$ contains $2\ell_j+2r_k$. The step $i^{2\ell_j+2r_k}=i^{2(\ell_j\oplus r_k)}$ pointwise is noted in parentheses; it is cleaner to say that $Q$ is replaced by the exponent $Q'=-(\ell_k+\dots+\ell_{j-1})+2g$, with $i^Q=i^{Q'}$ and $A_{Q'}=A_Q$.
4. Spans. As the S42820 referee already noted, the induction gives $\mathrm{span}\,\Phi=\mathrm{span}(u_0,\dots,u_L)$ for every choice of forms; the README uses this correctly, and no condition $\ell_k\ne0$ is needed there.
5. Item 4, second bullet. It might help to say explicitly that the states of $\Phi$ with matrices $M_0,\dots,M_{L-1}$ are $1,B_1,\dots,B_{L-1}$, so the count is bounded by S40641(3) applied to the same $(a,b)$.
6. Constants. The bound $300L^4$ has room: the sum is at most $201L^4$. And $\binom L3\le L^3/6$ would give $\Pr[F_1^c]\le\frac16L^32^{-n}$. Neither matters.
7. Item 1 does not need S40641(1); the proof correctly derives independence of $\Phi^+$ from the frame alone. S40641(1) is used only through the choice of $\ell$'s in S42820 and could be dropped from "the events behind (1) and (3)" without loss.
8. `uses`. S3505 is listed, but the README proves parts 1-3 itself (part 2 via S42820 Lemma B(ii)). Keeping S3505 as a citation is fine.

# 02-referee-s43741

## Referee report: S43741 (partner frames of trees inherit the conditioning of the list)

Referee: fresh-context agent, 2026-12-02. Prover: agent E. Read: card S43741, `README.md` sections `# 00-notation` and `# 02-partner-frames`, cards S0001, S42820 (Statement), S40641 (Statement).

### Verdict

Correct with minor remarks.

### Summary

All four parts of the Statement are proved, and I checked every step. $u=Rh$ with $R$ lower triangular and invertible. The norm bound $\|R\|_2^2\le\|R\|_1\|R\|_\infty\le(1+\sqrt2)(\sqrt2+\Delta)$ holds with the entries as stated. The pull-back through $(R^T)^{-1}$ gives (2) in the stated direction, and interlacing gives (3). The stabilizer argument for (4) is correct: the overlap formula, the sign argument, $\dim C=2$, the fact that $g$ is not a scalar on $C$, and the $-1$ line as the state of $\langle K,-g\rangle$. The phase-state partner $h(-1)^f$ is correct. The two claims in "What it says" are also correct: phase-state paths with steps $i^{\pm f}$, and the shared partner $u_k$ of $\psi_k$ and $B_k$. Nothing needs fixing. The remarks below concern wording and spelling out a few details.

### Step-by-step check

#### (1) The matrix R

From $h_v=\alpha_vh_{p(v)}+\beta_vu_v$: $u_v=\beta_v^{-1}h_v-\alpha_v\beta_v^{-1}h_{p(v)}$. So $R_{vv}=\beta_v^{-1}$ with modulus $\sqrt2$, $R_{v,p(v)}=-\alpha_v/\beta_v$ with modulus $1$, and $R_{\rm root,root}=1$. Order the nodes so that parents come first. Then the only off-diagonal entry of row $v$ is in column $p(v)<v$, so $R$ is lower triangular with diagonal entries $\ne0$, hence invertible. With $R$ invertible, $\mathrm{span}\{u_v\}=\mathrm{span}\{h_v\}$, which is (1).

Row sums: row $v\ne$ root gives $\sqrt2+1$, the root row gives $1$, so $\|R\|_\infty$ (the largest absolute row sum) is at most $1+\sqrt2$. Column sums: column $w$ holds the diagonal entry ($\sqrt2$, or $1$ at the root) plus one entry of modulus $1$ for each child $c$ of $w$ (the entry $R_{c,w}$). So $\|R\|_1$ (the largest absolute column sum) is at most $\sqrt2+\Delta$. The README assigns row and column sums correctly, and the product does not depend on the order. $\|R\|_2^2\le\|R\|_1\|R\|_\infty$ is the standard bound (Riesz-Thorin, or Schur's test). Correct.

#### (2) The eigenvector argument

$u_v=\sum_wR_{vw}h_w$. Column $v$ of $HR^T$ is $\sum_wh_w(R^T)_{wv}=\sum_wR_{vw}h_w=u_v$, so $U=HR^T$ is right: the transpose, not the adjoint, because the coefficients enter unconjugated. With $G_{vw}=\langle u_v|u_w\rangle$ we get $G(u)=U^*U$ and $G(h)=H^*H$. Take $y$ to be a unit bottom eigenvector of $H^*H$ and $x=(R^T)^{-1}y\ne0$. Then $Ux=HR^Tx=Hy$, and $1=\|y\|=\|R^Tx\|\le\|R\|\,\|x\|$. The Rayleigh quotient then gives $\lambda_{\min}(G(u))\le\|Hy\|^2/\|x\|^2\le\|R\|^2\lambda_{\min}(G(h))$. The direction is the stated one: the partner list is at most a constant factor better conditioned than the node list. Correct.

#### (2) The eigenvector argument

#### (3) Interlacing and unimodular factors

Write $\Lambda=(c_ah_{v_a})_a$ with $|c_a|=1$ and the $v_a$ distinct. Then $G(\Lambda)_{ab}=\bar c_ac_b\langle h_{v_a}|h_{v_b}\rangle$, so $G(\Lambda)=D^*G'D$ with $D=\mathrm{diag}(c_a)$ unitary and $G'$ the principal submatrix of $G(h)$ on the rows and columns $\{v_a\}$. Cauchy interlacing gives $\lambda_{\min}(G(h))\le\lambda_{\min}(G')=\lambda_{\min}(G(\Lambda))$, and combined with (2) this is (3). Correct. The hypothesis "distinct nodes" is needed for the submatrix to be principal, and the Statement includes it.

#### (4) Stabilizer partners

*Overlap formula.* With $h$ normalized in $\mathbb C^{2^n}$, $hh^*=2^{-n}\sum_{g\in S}g$, and the same for $h'$. Every $g\in S$ is a Hermitian involution, because $g^2=\pm I$ and $-I\notin S$. For Hermitian signed Paulis, $\mathrm{tr}(gg')\ne0$ only when $gg'\propto I$, that is $g'=\pm g$, and then $\mathrm{tr}(gg')=\pm2^n$. So $|\langle h|h'\rangle|^2=\mathrm{tr}(hh^*h'h'^*)=2^{-2n}\cdot2^n(|S\cap S'|-|\{g\in S:-g\in S'\}|)$. Correct. (The README normalizes the inner product by $\mathbb E$, but the formula uses the standard one. Both sides are scale-invariant for unit vectors, so this is harmless.)

*Sign argument.* If $g\in S$ and $-g\in S'$, then $\langle h|h'\rangle=\langle gh|h'\rangle=\langle h|gh'\rangle=-\langle h|h'\rangle$, using $g=g^*$. So a nonzero overlap forces $\{g\in S:-g\in S'\}=\emptyset$ and $|\langle h|h'\rangle|^2=|K|/2^n$ with $K=S\cap S'$. Overlap $2^{-1/2}$ gives $|K|=2^{n-1}$. Correct.

*The code of $K$.* $K$ is abelian, $-I\notin K$, and $|K|=2^{n-1}$, so its joint $+1$ space $C$ has dimension $2^n/|K|=2$. Both $h$ and $h'$ lie in $C$, and they are independent since $|\langle h|h'\rangle|<1$, so $C=\mathrm{span}\{h,h'\}$. Correct.

*$g\in S\setminus K$ is not a scalar on $C$.* $g$ commutes with $K\subset S$, so it preserves $C$. Suppose $g$ acted as $+1$ on $C$. Every Pauli that acts as the identity on a nonzero stabilizer code commutes with the stabilizer group (an anticommuting $k$ would give $c=Pkc=-kPc=-c$) and lies in it (standard: a nontrivial logical operator is not the identity on the code). So $g\in K$, which is excluded. If $g$ acted as $-1$, then $-g\in K\subset S$, and $g\in S$ would put $-I\in S$. Both cases are excluded, so the argument is correct. A shorter route: $gh=h$ with $h\in C$, so the only possible scalar is $+1$, and then $gh'=h'$ puts $g\in S'$, so $g\in K$. See Optional remark 1.

*The $-1$ line.* $g$ is a Hermitian involution on the 2-dimensional space $C$ and is not a scalar, so its eigenvalues are $+1$ and $-1$, each on a line. The $+1$ line is $\mathbb Ch$, and the $-1$ line is orthogonal to it. A vector on the $-1$ line is fixed by $K$ and by $-g$. The group $\langle K,-g\rangle=K\cup(-g)K$ is abelian of order $2^n$. It does not contain $-I$: $-I\notin K$, and $(-g)k=-I$ would give $g=k\in K$. So it is a maximal stabilizer group with a unique state, and that state spans the line. Since $C$ is 2-dimensional, the unit vector of $C$ orthogonal to $h$ is unique up to phase, and it equals this state. Correct.

*Partner tree.* Let the edge be $p(v)\to v$ with $|\langle h_{p(v)}|h_v\rangle|=2^{-1/2}$. Put $\alpha_v=\langle h_{p(v)}|h_v\rangle$. The remainder $h_v-\alpha_vh_{p(v)}$ is orthogonal to $h_{p(v)}$ and has norm $(1-\frac12)^{1/2}=2^{-1/2}$, so $|\beta_v|=2^{-1/2}$. Here $u_v$ is the partner of $h_{p(v)}$ in the code; it is orthogonal to the parent, not to the child, and is a stabilizer state by the above. Correct (left implicit in the README).

*Phase states.* $i^f=\beta+\alpha(-1)^f$: at $f=0$ this is $\beta+\alpha=1$, at $f=1$ it is $\beta-\alpha=i$. And $(-i)^f=\alpha+\beta(-1)^f$: at $f=1$, $\alpha-\beta=-i$. So $c\,h\,i^{\pm f}=c\beta h+c\alpha h(-1)^f$ (or with $\alpha,\beta$ swapped). For a unimodular $h$ and a form $f\ne0$, $\langle h|h(-1)^f\rangle=\mathbb E(-1)^{f(x)}=0$, and $h(-1)^f$ is unimodular, hence a unit vector. If $h=i^Q$, then $h(-1)^f=i^{Q+2f}$ is a phase state. Correct.

#### "What it says"

*Phase-state paths.* As integers, $x_a\oplus x_b=x_a+x_b-2x_ax_b$, so $2x_ax_b=x_a+x_b-(e_a+e_b)\cdot x$ exactly, not only mod 4. Every $\mathbb Z_4$-quadratic $Q'-Q=c_0+\sum_ac_ax_a+2\sum_{a<b}d_{ab}x_ax_b$ is therefore $c_0$ plus an integer combination of the forms $e_a$ and $e_a+e_b$ ($a\ne b$). All of these forms are nonzero. Since $i^{4f}=1$, each coefficient can be reduced to $\{0,\pm1,2\}$, so the path from $i^Q$ to $i^{Q'}$ has at most $2(n+\binom n2)$ steps. Each step multiplies by $i^{\pm f}$ with $f\ne0$, which gives overlap $|\mathbb Ei^{\pm f}|=|\beta|=2^{-1/2}$. Each intermediate state is a phase state, since $i^{f(x)}$ is a $\mathbb Z_4$-quadratic phase. The constant $i^{c_0}$ is a unimodular factor, which (3) allows. Correct.

*Existence of a tree through the list.* Fix a root and attach one such path from the root to each list state, with the paths disjoint except at the root. This gives a tree, where repeated vectors are allowed as distinct nodes; the definition permits this. Its size is polynomial and every edge has overlap $2^{-1/2}$. Applying (3) with $\Delta\le N$ and $\lambda_{\min}(G(\Lambda))<2^{-L}$ (S40641(2) for $\Phi$, S43740(2) for $\Phi^+$) gives $(1+\sqrt2)(\sqrt2+N)2^{-L}$ as claimed. Correct. The README's "(they exist: ...)" leaves this construction to the reader (Optional remark 2).

*The S42820 tree.* $\psi_k=\psi_{k-1}i^{\ell_k}=\beta\psi_{k-1}+\alpha u_k$ and $B_k=\psi_{k-1}(-i)^{\ell_k}=\alpha\psi_{k-1}+\beta u_k$, with $u_k=\psi_{k-1}(-1)^{\ell_k}$. So both children of $\psi_{k-1}$ have partner $u_k$, provided $\ell_k\ne0$. This holds on the chosen forms: on $E$, $\ell_1\ne0$ and consecutive forms are independent. The tree has nodes $\psi_0,\dots,\psi_L,B_1,\dots,B_L$ and $\Delta=2$. It contains $\Phi=(\psi_0,B_1,\dots,B_L)$, and its partner list is $(u_0,u_1,u_1,\dots,u_L,u_L)$. That list is singular, and its de-duplication is the frame $(u_0,\dots,u_L)$ of S42820. Correct.

*Card Description.* It matches the README, including "row sums at most $1+\sqrt2$, column sums at most $\sqrt2+\Delta$". "Agree in sign on their intersection" correctly paraphrases the emptiness of $\{g\in S:-g\in S'\}$.

### Required fixes

None.

### Optional remarks

1. (4), scalar action. The two-case argument is correct. The shorter version is: $g$ fixes $h\in C$, so a scalar action would be $+1$, so $g$ fixes $h'$, so $g\in S'$, so $g\in K$, a contradiction. This uses only the fact that the stabilizer group of a stabilizer state contains every Pauli that fixes it, and it avoids the general fact about logical identities.
2. "What it says", existence. Write out the spider tree (disjoint paths from one root) and the bound $\le2(n+\binom n2)$ on the steps per path. Then the claim "polynomial-size tree" is visible on the page. Also say that the constant $i^{c_0}$ is absorbed as a unimodular factor in (3).
3. "The partner list has $\lambda_{\min}=0$, as (3) requires." Repeated partners make the list singular directly; (3) only gives an upper bound, which $0$ satisfies. Suggest "consistent with (3)".
4. The partner-tree reading of (4) (orient each edge parent to child, take $\alpha_v=\langle h_{p(v)}|h_v\rangle$, take the partner orthogonal to the parent) is one line and could be stated in the proof.
5. "A tree through the list whose partners are pairwise distinct rays can never certify it" holds for the partner list itself: by (3) it is ill-conditioned with or without repeats. The point is that de-duplication then changes nothing. The sentence could say "its partner list, which is then its own de-duplication, ...".
6. Normalization: (4) is computed with the standard inner product on $\mathbb C^{2^n}$, while the README's notation uses $\mathbb E$. This only rescales; one clause would make it explicit.

# 03-referee-s43743

## Referee report: S43743 (HF implies polynomial rank-extent)

Referee: fresh-context agent, 2026-12-02, not the prover. Read: the card S43743; the Statements of S43742, S42120, S0001, S2301, S2300, S39565, S42216, S42820; the proof in `attacks/auto-S42216-ill-conditioned-cluster/README.md`, section "# 03-frame-conjecture" (up to "# 04-numerics").

### Verdict

Correct with minor remarks.

### Summary

The reduction is a four-line norm argument and every step holds: a vector of rank at most $k$ lies in the span of $t\le k$ stabilizer states, HF gives a frame $U$, the Gram bound gives $\|c\|_2^2\le\|v\|^2/\lambda_{\min}$, the frame expansion is a stabilizer decomposition with normalised atoms so $\xi(v)\le\|c\|_1^2$, and Cauchy-Schwarz gives $\xi(v)\le|U|\|v\|^2/\lambda_{\min}\le A^2t^{2C}\|v\|^2\le A^2k^{2C}\|v\|^2$. With $A'=A^2\ge1$ and $C'=2C>0$ this is exactly a positive answer to S42120 as stated. The side claims (HF also gives S39565 and S42216) are true. Two remarks in the README and in the Description of S43742 are loosely worded (parallel pairs; the form of a counterexample); neither touches the card S43743.

### Step-by-step check

1. **Rank to span (S0001).** $v\ne0$ and $\chi(v)\le k$ give $v=\sum_{i=1}^tc_is_i$ with $t=\chi(v)$, $1\le t\le k$, $s_i$ stabilizer states on the same $n$ qubits. So $v\in\mathrm{span}\{s_1,\dots,s_t\}$. S0001 allows unnormalised stabilizer states, which does not change the span. HF is stated for every $n\ge1$ and $t\ge1$, so it applies. Correct.

2. **Frame from HF (S43742).** HF gives a list $U$ of unit stabilizer states on $n$ qubits with $|U|\le At^C$, $\lambda_{\min}(G(U))\ge A^{-1}t^{-C}>0$ and the span inclusion. Since $\lambda_{\min}>0$, $U$ is linearly independent (in particular has no repeated or parallel entries) and the coefficients $c$ in $v=\sum_uc_uu$ exist (span inclusion) and are unique. Correct.

3. **Gram bound.** With $G_{uw}=\langle u|w\rangle$, $\|v\|^2=\sum_{u,w}\overline{c_u}c_w\langle u|w\rangle=c^*G(U)c\ge\lambda_{\min}(G(U))\|c\|_2^2$ (Rayleigh quotient, $G$ Hermitian PSD). Correct.

4. **Extent bound (S2301, S2300).** S2301 writes $\xi(v)=\Lambda_S(v)^2$, with $\Lambda_S$ the stabilizer atomic norm: the least $\sum_i|a_i|$ over decompositions $v=\sum_ia_i\phi_i$ into normalised stabilizer states. This is the definition behind S2300(1), whose proof expands in an orthonormal stabilizer basis and applies Cauchy-Schwarz, and it is the Bravyi et al. extent extended homogeneously (degree 2) to unnormalised $v$. The entries of $U$ are unit stabilizer states, so $v=\sum_uc_uu$ is an admissible decomposition and $\Lambda_S(v)\le\|c\|_1$, i.e. $\xi(v)\le\|c\|_1^2$. The normalisation matters and is supplied by HF ("unit stabilizer states"). Correct.

5. **Cauchy-Schwarz.** $\|c\|_1^2\le|U|\,\|c\|_2^2$ for $c\in\mathbb C^{U}$. Correct.

6. **Constants.** $\xi(v)\le|U|\,\|c\|_2^2\le\frac{|U|}{\lambda_{\min}(G(U))}\|v\|^2\le At^C\cdot At^C\|v\|^2=A^2t^{2C}\|v\|^2$, and $t\le k$, $C>0$ give $A^2t^{2C}\le A^2k^{2C}$. Correct.

7. **Conclusion matches S42120.** S42120 defines $\mathcal S_{\rm opt}(k)$ as the supremum of $\xi(v)/\|v\|^2$ over all $n\ge1$ and all nonzero $n$-qubit $v$ with $\chi(v)\le k$, and asks for $A\ge1$, $C>0$ with $\mathcal S_{\rm opt}(k)\le Ak^C$ for all $k\ge1$. Step 6 holds for every such $v$ with constants independent of $n$, so $\mathcal S_{\rm opt}(k)\le A^2k^{2C}$; $A^2\ge1$ and $2C>0$ are admissible constants. The quantifiers ($\forall n$, $\forall v$, uniform constants) and the normalisation ($\xi/\|v\|^2$, unit frame vectors) agree. This is exactly a positive answer. The card's Statement says the same and nothing more. Correct.

8. **Frontmatter.** `assumes: [S43742]`, `concludes: [S42120]`, `uses: [S0001, S2301]` match what the proof uses; the `proofs` anchor points at an existing section. Nothing from S2301 beyond the definition of $\xi$ is used (in particular not the subexponential bound), which is fine for a `uses` entry.

9. **Side claim: HF settles S39565.** S39565 asks for $\gamma<\frac12$ and $C'$ with $\log_2\mathcal S_{\rm opt}(k)\le C'k^\gamma$ for all $k\ge1$. From step 7, $\log_2\mathcal S_{\rm opt}(k)\le2\log_2A+2C\log_2k$. Fix any $\gamma\in(0,\frac12)$; $m_\gamma=\sup_{k\ge1}\log_2k/k^\gamma=1/(e\gamma\ln2)<\infty$, so $C'=2\log_2A+2Cm_\gamma$ works (at $k=1$ the left side is at most $2\log_2A\le C'$). True, for every $\gamma>0$, as the Description of S42120 already says.

10. **Side claim: HF settles S42216.** S42216 asks for $\epsilon>0$, $\theta'<\theta=\log_2(1/\cos^2\frac\pi8)\approx0.228$ such that for all large $n$, every nonzero $n$-qubit $v$ with $\chi(v)\le n^{2+\epsilon}$ has $\xi(v)\le2^{\theta'n}\|v\|^2$. Take $\epsilon=1$, $\theta'=\theta/2$. Since $\chi(v)$ is an integer, $\chi(v)\le K:=\lfloor n^3\rfloor$, and $\mathcal S_{\rm opt}$ is monotone in $k$ (the supremum is over a growing set), so $\xi(v)/\|v\|^2\le A^2K^{2C}\le A^2n^{6C}\le2^{\theta n/2}$ for $n$ large. True. (It also follows through the refereed S42218 from step 9.)

11. **Side claim: with S42121 the goal S41800 follows.** S42121 is listed as refereed in the dossier of S42120, with hypothesis a positive answer to S42120 and conclusion S41800. The chain HF $\Rightarrow$ S42120 $\Rightarrow$ S41800 is valid conditional on HF.

12. **Evidence remarks.** S42820 states $\lambda_{\min}\ge\frac34$ for $L+1$ frame vectors and S43740(5) states $\lambda_{\min}\ge\frac12$ for $2L+1$; both are frames of the same size as the list, so instances of HF with $A=2$, $C=1$ for those particular (randomly chosen) lists. Correct as evidence, not as a proof of HF on any class. See the optional remarks for the two-state and orthonormal-code claims.

### Required fixes

None for the card S43743.

### Optional remarks

1. **Two-state spans (README Remarks, Description of S43742).** "Spans of two states are their own frames ($\lambda_{\min}\ge1-2^{-1/2}$)": the Gram matrix of two unit vectors has eigenvalues $1\pm|\langle s_1|s_2\rangle|$, and two stabilizer states that are not parallel have overlap at most $2^{-1/2}$, so the bound holds for distinct rays. If $s_1,s_2$ are parallel the pair has $\lambda_{\min}=0$ and the frame is $\{s_1\}$. Suggest "two non-parallel states" or "after removing repeated rays".
2. **Orthonormal code bases as evidence.** True (S2300(1)), but the smallest stabilizer code containing $t$ stabilizer states can have dimension exponential in $n$ even for $t=2$ ($|0^n\rangle$ and $|{+}^n\rangle$ share only the trivial stabilizer, so the code is the whole space). So this is evidence only for spans whose code is small; worth saying so.
3. **Form of a counterexample (README Remarks, Description of S43742).** "A counterexample needs a span of $t$ stabilizer states such that every list of size $t^{O(1)}$ ... has $\lambda_{\min}$ below every inverse polynomial" reads as a single span, for which polynomial bounds are vacuous. The negation of HF is a family: for every $A,C$ some $n$ and some list of $t$ states admit no frame with $|U|\le At^C$ and $\lambda_{\min}\ge A^{-1}t^{-C}$. Suggest rewording as a sequence of spans with $t\to\infty$.
4. **"Every certificate of polynomial span extent in the ledger is a frame" (Description of S43742).** Plausible for the polynomial certificates I know of (S2300(1), the clustering branch of S2300(3), S42820, S43740), but it is an informal survey claim, not checked here; S2301's elimination certificate is not a single frame, though it is also not polynomial. Consider softening to "every polynomial certificate cited here".
5. The converse remark (S42120 does not obviously imply HF) is accurately hedged.
