# Referee reports

Each section below is one referee's report, moved here unchanged by `scripts/consolidate_round.py` (only the heading levels were shifted).

# 04-referee-s43300

## 04: referee report on S43300 (lift transfer)

Independent referee, 2026-12-02. Read: card S43300, notes 01, 02, 03 of this directory, cards S4545, S2301, S0001.

### Verdict

Correct.

Items 1-3 of the Statement are proved by Lemma 1 (note 01), Lemma 3, Theorem 4 and Corollary 5 (note 03), with
S4545 used exactly as stated. One reading convention is needed in item 3 (see C6): "every $2w$ of the forms are
linearly independent" must mean "every set of at most $2w$ of them", i.e. the dual distance of $\mathcal C$ exceeds
$2w$, as note 03 says. This only matters when $L<2w$. Two sentences of the Description overclaim and must be
softened (Required fixes); they are not part of the Statement.

### Checks

#### C1. Lemma 1 and Corollary 2

- Expansion: $f(y)=\prod_j(\alpha_j+\beta_j(-1)^{y_j})=\sum_{T\subseteq[L]}\prod_T\beta\prod_{T^c}\alpha\,(-1)^{1_T\cdot y}$, and
  $\mathbb E_x(-1)^{1_T\cdot Mx}=[\sum_{j\in T}\ell_j=0]=[1_T\in\mathcal C^\perp]$. Correct for any linear $M$, injective or
  not; a zero form gives the relation $T=\{j\}$, a repeated form the relation $\{j,j'\}$. The $T=\emptyset$ term
  is $\prod\alpha_j=\mathbb E_yf(y)$. Correct.
- Letters: for $f=\bar pq$ one gets $f_j(y)=\rho_j^y$ exactly (no global constant). $\rho=1$: $(\alpha,\beta)=(1,0)$;
  $\rho=-1$: $(0,1)$; $\rho=\pm i$: $\alpha=(1\pm i)/2$, $\beta=(1\mp i)/2$, both of modulus $2^{-1/2}$. Checked.
- So a term survives only if $D_2\subseteq T\subseteq D$, and each surviving term has modulus $2^{-|D_1|/2}$. If $D_2\ne\emptyset$
  the $T=\emptyset$ term vanishes, consistent with $\langle p,q\rangle=0$. The bound of Corollary 2 follows; the set
  counted is $\{T\in K:T_j=1\ \forall j\in D_2\}\setminus\{0\}$, an affine subspace of $K$ minus $0$, so at most
  $2^{\dim K}$, $\dim K=|D|-\mathrm{rk}\{\ell_j\}_{j\in D}$. Correct.
- Exactness: independent forms on $D$ give $K=0$, so only $T=0$ could contribute and it is excluded. Correct. The
  "more generally" clause is a sufficient condition (it ignores possible cancellation), stated as such. Correct.

#### C2. Lemma 3

- $\omega_j^{y_j}$ with $y_j=\ell_j(x)\in\{0,1\}$ gives $Rw(x)=i^{\sum_jc_j\ell_j(x)}$ with $c_j\in\mathbb Z_4$; exponent read mod 4,
  so the integer reading of $\ell_j(x)$ is the right one.
- Bit identity: with $m=|b|$, $m\equiv(m\bmod2)+2\binom m2\pmod4$, since $\binom m2\equiv\lfloor m/2\rfloor\pmod2$ (check
  $m=2k$: $k(2k-1)\equiv k$; $m=2k+1$: $(2k+1)k\equiv k$). Hence $\ell(x)\equiv\sum_{i\in A}x_i-2e_2(x_A)\pmod4$.
- Then $\sum_jc_j\ell_j\equiv a\cdot x+2q(x)\pmod4$ with $a_i=\sum_{j:i\in A_j}c_j$ and $q=\sum_j c_je_2(x_{A_j})\bmod2$ (only
  $c_j\bmod2$ matters in $2c_je_2$). $q$ is an $\mathbb F_2$-quadratic form. Zero and repeated forms are harmless.
- $2^{-n/2}\sum_xi^{a\cdot x}(-1)^{q(x)}|x\rangle=\prod S_i^{a_i}\prod_{\{i,i'\}\in q}CZ_{ii'}\prod_{x_i\in q}Z_i|+\rangle^{\otimes n}$, a unit
  stabilizer state (S0001's description). $Rw(0)=1$, so no stray constant. Correct.
- The converse in note 01, $(-1)^{x_ix_{i'}}=i^{x_i+x_{i'}-(x_i\oplus x_{i'})}$, checked on all four inputs. Correct.

#### C3. Theorem 4(1)

- Use of S4545: its Statement takes a list of $s\ge2$ product phases $\prod_k\omega_k^{x_k}$, $\omega\in\mu_4^n$, on $\mathbb F_2^n$; apply it
  with $n:=L$ to $p_1,\dots,p_s$. It returns $W\supseteq P$ of functions on the same $\mathbb F_2^L$, with a basis of
  "product phases" in the sense defined in that same Statement ($\mu_4$ letters; its Description confirms the
  basis elements are tensor products of $e_0=\ell$, $e_1=\ell(-1)^x$ with $\ell\in\mu_4$, and of leaf strings), Gram
  least eigenvalue $\ge\frac12$, $\dim W\le s(1+N_0)^{\lfloor\log_{4/3}s\rfloor}$ with $N_0=(\lceil2\log_2(2s)\rceil-1)\binom s2$. This is
  exactly $D(s)$ of the card. The Gram of S4545 is in the normalisation $\mathbb E\bar fg$ (diagonal $1$ for phases; its
  "orthonormal pair $e_0,e_1$" and its consequence $\log_2(\xi/\|v\|^2)=O(\log^2s)$ only make sense there), which is
  the normalisation of S43300. Even a unimodular constant on a basis element would be harmless (C2).
- Cauchy-Schwarz: $\|u\|^2=d^*G_Wd\ge\frac12\|d\|_2^2$, so $\sum|d_t|\le\sqrt N\|d\|_2\le\sqrt{2N}\|u\|$. Correct.
- Extent: $R$ is linear, so $Ru=\sum_td_tRw_t$, and as vectors $2^{-n/2}\sum_xRu(x)|x\rangle=\sum_td_t\sigma_t$ with $\sigma_t$
  the unit stabilizer states of Lemma 3. S2301 uses $\xi=\Lambda_S^2$, $\Lambda_S$ the least $\ell_1$ coefficient mass
  over unit stabilizer states, and the Euclidean norm of the vector; with the identification of S43300 that
  norm is $(\mathbb E|v|^2)^{1/2}$. So $\xi(Ru)\le(\sum|d_t|)^2\le2N\|u\|^2\le2D(s)\|u\|^2$. Correct. No hypothesis on
  $M$ is used.

#### C4. Theorem 4(2)

- Norm: for $v=Ru$, $u=\sum_ac_ap_a$, sesquilinearity gives $\|v\|^2=\sum_{a,b}\bar c_ac_b\langle Rp_a,Rp_b\rangle=\sum\bar c_ac_b\langle p_a,p_b\rangle=\|u\|^2$.
  The diagonal entries are automatically equal ($|Rp_a|=|p_a|=1$). Correct; the choice of $u$ among preimages of $v$
  does not matter, since all have the same norm.
- Extent: (1) with $\|u\|=\|v\|$. Correct.
- Peak: $|v(x)|=|u(Mx)|\le\sum_t|d_t||w_t(Mx)|=\sum|d_t|$, so $|v(x)|^2\le2N\|u\|^2=2N\|v\|^2$. Correct.
- $\log_2(2D(s))=1+\log_2s+\lfloor\log_{4/3}s\rfloor\log_2(1+N_0)$ and $N_0=O(s^2\log s)$, so $O(\log^2s)$ for $s\ge2$. Correct.

#### C5. Corollary 5 / card item 3

- (a) If the forms indexed by $D(p_a,p_b)$ are independent then by C1 the pair is exact; for $a=b$, $D=\emptyset$ and
  exactness is trivial. So the hypothesis of (2) holds. Correct.
- (b) $\rho_j\ne1$ forces $\omega_{a,j}\ne1$ or $\omega_{b,j}\ne1$, so $D(p_a,p_b)\subseteq\mathrm{supp}\,p_a\cup\mathrm{supp}\,p_b$, of size $\le2w$;
  a subset of an independent set is independent. Correct, under the reading "every set of at most $2w$ forms is
  independent" (equivalently $d(\mathcal C^\perp)>2w$, which is how note 03 phrases it). See C6.

#### C6. Statement versus proof

- $D(s)$, $N_0$, $s\ge2$, the normalisation, and the definition of product phase match note 03 and S4545.
- Item 1 is Lemma 3 plus Theorem 4(1); item 2 is Theorem 4(2); item 3 is Corollary 5. Nothing in the proofs uses
  injectivity of $M$, distinctness or nonvanishing of the forms, or $L\le n$; the Statement does not assume them
  either. Consistent.
- Reading of "every $2w$ of the forms". If $L\ge2w$ the literal reading (every $2w$-subset independent) implies every
  smaller subset is independent, and the proof applies. If $L<2w$ the literal reading is vacuous, and then item 3
  fails: $n=1$, $L=1$, $\ell_1=0$, $w=1$, $p_1=(-1)^{y_1}$, $p_2=1$; then $\langle p_1,p_2\rangle=0$ but $Rp_1=Rp_2=1$, so
  $\langle Rp_1,Rp_2\rangle=1$. The intended reading (at most $2w$; dual distance above $2w$) is the standard coding
  convention and the one note 03 states, so I accept the Statement under it. It cannot be edited; the
  coordinator should record the reading in History (Required fix 1).

#### C7. Description and remarks

- "Every span of full-support phases is the restriction of a product-phase span (the forms $x_i$, $x_i\oplus x_{i'}$
  suffice)": correct by C2's converse; global constants are absorbed into the span.
- "The class in (3) ... contains spans that are product in no single linear frame": not proved. Note 03's example
  ($i^{\ell_j}$ and pairwise products over $L>n$ four-wise independent forms) shows only that the *forms* are not
  the coordinates of one frame (note 03 says "need not"), not that the *span* has no basis of product phases in
  any frame. Nothing excludes that for small $n$ the span is most or all of the function space (e.g. $n=4$, $L=5$,
  forms $x_1,\dots,x_4$, $x_1\oplus\dots\oplus x_4$: 15 to 20 generators in a 16-dimensional space; I did not compute
  the rank), and the whole space is spanned by characters in any frame.
  Likewise note 03's "strictly contains" is unproved. Required fix 2.
- "Inside it, a point function of $\mathbb F_2^\ell$ needs $2^{\Omega(\sqrt\ell)}$ phases by the peak bound": correct. If
  $\delta_0\in V$ then $2^\ell=|\delta_0(0)|^2/\|\delta_0\|^2\le2D(s)=2^{O(\log^2s)}$, so $\log s=\Omega(\sqrt\ell)$.
- "so the quadratic full-support constructions of the delta (which use the weight-3 relations ...) must leave the
  class": does not follow. Those constructions use $s=2^{\lceil\ell/2\rceil}$ phases, and $2D(2^{\lceil\ell/2\rceil})=2^{\Theta(\ell^2)}\gg2^\ell$
  (numerically $\log_2D(s)\approx4.8\log_2^2s$), so the peak bound puts no constraint on them. Note 03's last remark
  says only that their natural lift is not pairwise exact, citing note 02, and note 02 does not prove even that
  (it proposes the property and defers the test to run 18). Whether that span has some Gram-exact lift is open.
  Required fix 3.
- Note 03, sanity check on characters: the forms $T\cdot x$ are "distinct" and "pairwise independent" only for $T\ne0$;
  the zero form is dependent on its own. The fix is to lift the trivial character as the product phase $1$ (no
  letters) over the $L=2^\ell-1$ nonzero forms; then every $D(p_T,p_{T'})$ is $\{T,T'\}$ or $\{T\}$ with nonzero distinct
  forms, and (2) applies with $s=2^\ell$. The peak check $2^\ell\le2D(2^\ell)$ then holds. Optional remark 1.
- "A weaker form of S4580 ... does not move S41800 or S41810": accurate.

### Required fixes

None of these changes the Statement or the verdict.

1. History of S43300: record that item 3 reads "every set of at most $2w$ of the forms $\ell_1,\dots,\ell_L$ (as an
   indexed family) is linearly independent", i.e. $\mathcal C=M\mathbb F_2^n$ has dual distance above $2w$. Under the
   literal vacuous reading with $L<2w$ item 3 is false (C6).
2. Description: replace "contains spans that are product in no single linear frame" by "contains lifts whose forms
   are not the coordinates of any single frame". Note 03, Remarks: replace "strictly contains" by "contains", or add
   a proof that some span in the class has no basis of frame-product phases.
3. Description: delete "so the quadratic full-support constructions of the delta ... must leave the class", or
   replace it by "the peak bound alone does not exclude the $2^{\lceil\ell/2\rceil}$ delta constructions from the class,
   since $2D(2^{\lceil\ell/2\rceil})\gg2^\ell$; their natural lift uses the weight-3 relations $x_1,x_2,x_1\oplus x_2$ and is not
   covered by (3)". Note 03's last remark should drop "by note 02 ... are not pairwise exact" unless that is
   checked on the actual construction.

### Optional remarks

1. Note 03, sanity check: restrict to nonzero $T$ and lift the constant character as $p=1$ (C7).
2. The peak bound in (2) can be stated without $\|u\|=\|v\|$: $|v(x)|^2\le2D(s)\inf\{\|u\|^2:Ru=v\}$, in parallel with the
   third remark of note 03; this is the form needed for the norm-ratio question in the README's next step.
3. The peak bound does not follow from the extent bound alone (a general stabilizer decomposition may use basis
   states, whose amplitude is $1$, not $2^{-n/2}$); the proof correctly uses the specific full-support decomposition
   $\sum_td_tRw_t$.
4. Item 1's first clause (each $Rp_a$ is $\mathbb Z_4$-quadratic) holds for every product phase on $\mathbb F_2^L$, not only the
   generators; Lemma 3 proves the general form.
