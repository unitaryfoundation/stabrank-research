# Referee report: S46822

Referee: independent agent, 2026-12-07. Proof read: `attacks/auto-S43021-rank-three-fidelity/01-agent-triples.md`, Section 0 (F1, F2, F4) and Sections 3.1-3.2.

## Summary

**Access note.** This session had no Glob tool and no shell, and the card file `ledger/cards/S46822-*.md`
is not yet in the generated `INDEX.md`. So I could not open the card itself. I checked the
statement as given in the proof file's candidate card (Section 4, item S46822) and as the brief
quotes it, including the near-orthogonality formula. The coordinator must check that the card
text matches. See the required fix about the hypothesis of part 2.

Theorem PS is correct, and I re-derived every inequality. Corollaries NO and TR and both
unconditional instances follow, with the stated constants. One hypothesis is missing in the
proof file: Corollary NO needs $k^22^{-D/2}<1$ (that is, $\epsilon<h$ with $h=1/k$). Without it the
displayed inequality is false, since the right side can exceed $1$. If the card states part 2
with this hypothesis (or with $\epsilon<h$), the card is proved.

## Checks

Notation: $S_a=\sum_{t\in T_a}|a_t|$, $K'=\sum_a|T_a|$, $K=k2^R$, $\epsilon=K2^{-D/2}$.

1. **Frame expansion.** $B_{\Lambda_a}$ is an orthonormal basis (F2). For $i\in C_a$, $d_i=d(\Lambda_a,L_i)\le R$. By (F1)
   every basis state $t$ has $|\langle t|s_i\rangle|\in\{0,2^{-d_i/2}\}$, and Parseval forces exactly $2^{d_i}$ nonzero
   coefficients. This is (F4), which is therefore a consequence of F1 and F2. So $|T_a|\le\sum_{i\in C_a}2^{d_i}\le|C_a|2^R$.
   Since $f_a\in\mathrm{span}\,T_a\subseteq\mathrm{span}\,B_{\Lambda_a}$, we get $f_a=\sum_{t\in T_a}a_tt$ with $\sum|a_t|^2=\|f_a\|^2$. Correct.
   Cross overlaps: $t\in T_a$ has Lagrangian $\Lambda_a$ and $t'\in T_b$ has $\Lambda_b$, so by (F1) $|\langle t|t'\rangle|\le2^{-d(\Lambda_a,\Lambda_b)/2}\le2^{-D/2}$.
   (Strictly, F1 gives $|\langle t|t'\rangle|$ as $0$ or exactly $2^{-d/2}$; the inequality is all that is used.)
2. **$K$ dominates.** The clusters partition $\{1,\dots,k\}$, so $K'\le\sum_a|C_a|2^R\le k2^R=K$. Dropping zero
   clusters only lowers $K'$. Correct.
3. **Norm.** $1=\|f\|^2=m^2+\sum_{a\ne b}\langle f_a|f_b\rangle$, so $|1-m^2|\le\sum_{a\ne b}|\langle f_a|f_b\rangle|\le2^{-D/2}\sum_{a\ne b}S_aS_b\le2^{-D/2}(\sum_aS_a)^2$.
   First Cauchy-Schwarz: $S_a\le\sqrt{|T_a|}\|f_a\|$. Second: $\sum_a\sqrt{|T_a|}\|f_a\|\le\sqrt{K'}\,m\le\sqrt K\,m$. So $|1-m^2|\le\epsilon m^2$,
   hence $1\le m^2(1+\epsilon)$. Correct.
4. **Witness localisation.** $\phi_a$ exists because the set of stabilizer states is finite. Each $t\in T_a$ has
   Lagrangian $\Lambda_a$, so $|\langle\phi_a|t\rangle|\le2^{-e_a/2}$ by (F1). Then $\sqrt{F_a}\|f_a\|=|\langle\phi_a|f_a\rangle|\le2^{-e_a/2}S_a\le2^{-e_a/2}\sqrt{|T_a|}\|f_a\|$.
   Divide by $\|f_a\|>0$ (zero clusters are dropped): $2^{e_a/2}\le\sqrt{|T_a|/F_a}$. Correct. Also $F_a\ge1/|T_a|>0$.
5. **Cross terms.** The triangle inequality for $d$ (S44620(1)) gives $d(L(\phi_a),\Lambda_b)\ge d(\Lambda_a,\Lambda_b)-e_a\ge D-e_a$.
   When $D-e_a<0$ the bound $2^{-(D-e_a)/2}>1$ is trivially true. So $|\langle\phi_a|f_b\rangle|\le2^{-(D-e_a)/2}S_b$, and
   $\sum_{b\ne a}|\langle\phi_a|f_b\rangle|\le2^{-D/2}2^{e_a/2}\sum_bS_b\le2^{-D/2}\sqrt{|T_a|/F_a}\sqrt{K'}\,m$. The last step to $\epsilon m/\sqrt{F_a}$
   uses $\sqrt{|T_a|K'}\le K$, which holds since $|T_a|\le K'\le K$. The proof file writes only "$\sqrt K\,m$" in the middle
   and leaves $|T_a|\le K$ implicit. Correct.
6. **Choice of cluster and final bound.** $m^2=\sum_a(F_a\|f_a\|^2)F_a^{-1}\le\max_a(F_a\|f_a\|^2)/h$. Take $a$ attaining the
   maximum: $\sqrt{F_a}\|f_a\|\ge m\sqrt h$. Also $F_a^{-1}\le\sum_bF_b^{-1}=h^{-1}$, so $F_a\ge h$ and $\epsilon m/\sqrt{F_a}\le\epsilon m/\sqrt h$.
   Hence $|\langle\phi_a|f\rangle|\ge m\sqrt h(1-\epsilon/h)>0$ when $\epsilon<h$. Squaring and using $m^2\ge(1+\epsilon)^{-1}$ gives
   $F(f)\ge|\langle\phi_a|f\rangle|^2\ge h(1-\epsilon/h)^2/(1+\epsilon)$ ($f$ is a unit vector). Correct.
7. **Degenerate cases.** If $p=1$ the separation condition is vacuous and $D$ can be taken as large as
   we like; the bound tends to $F_1=F(f)$, which is consistent. If $k\ge1$ and $p\ge2$, then $\epsilon<h\le1$ forces
   $2^{D/2}>k2^R\ge1$, so $D\ge1$ and the centres are distinct, which the frame step needs. Consistent.
8. **Sharpness ($p=2$).** In Proposition U take clusters $g\otimes|0^D\rangle$ and $h\otimes|{+}^D\rangle$ with centres
   $\Lambda_g\oplus Z_D$ and $\Lambda_h\oplus X_D$. Their distance is at least $D$, the radius is at most $n$ (fixed), and the cluster
   fidelities are $F(g)$ and $F(h)$ by (P0). With $q=F(g)/(F(g)+F(h))$, U gives $F(f_D)\to h$. So the leading term $h$
   cannot be improved. Correct. I did not re-referee U itself (card S46821).

9. **Part 2 (near-orthogonality).** Use singletons $C_i=\{i\}$ with centres $\Lambda_i=L_i$, so $R=0$, $K=k$ and
   $\epsilon=k2^{-D/2}$. The hypothesis "pairwise $d(L_i,L_j)\ge D$" is exactly the centre separation. Each nonzero
   cluster vector is $c_is_i$, with $F_i=1$, so $h=1/p'$, where $p'\le k$ is the number of nonzero $c_i$. The PS bound
   is $(h-\epsilon)^2/(h(1+\epsilon))$. Its derivative in $h$ is $(h-\epsilon)(h+\epsilon)/(h^2(1+\epsilon))>0$ for $h>\epsilon$, so we may
   replace $h$ by $1/k\le h$ provided $\epsilon<1/k$. With $h=1/k$: $\frac1k(1-k\epsilon)^2/(1+\epsilon)=\frac1k(1-k^22^{-D/2})^2/(1+k2^{-D/2})$.
   This matches the formula. The **hypothesis needed is $k^22^{-D/2}<1$**. The proof file's Corollary NO does not
   state it, and it does not state the monotonicity step (which appears only in the proof of R3D(2)).
   Without the hypothesis the inequality is false. Take the 9 product states on 3 qubits with letters
   $|0\rangle,|{+}\rangle,|{+i}\rangle$ indexed by the ternary code $\{(x,y,x+y\bmod3)\}$, so the Lagrangians are pairwise at
   distance $\ge2$. With $k=9$ and $D=2$ the right side is $\frac19(40.5-1)^2/5.5\approx31.5>1\ge F(f)$ for every
   $f$ in the span.
   The $\|c\|_\infty$ form: $|\langle s_i|f\rangle|\ge|c_i|-2^{-D/2}\|c\|_1$; $\|c\|_1\le\sqrt k\|c\|_2$; $1=c^*Gc\ge\lambda_{\min}\|c\|_2^2$, and
   Gershgorin gives $\lambda_{\min}\ge1-(k-1)2^{-D/2}$. This is correct whenever $k2^{-D/2}<1$, which the expression
   itself presupposes. The constant $1/k$ is sharp: iterating U with singletons keeps all pairwise
   distances $\ge D$ and makes $1/F$ additive.
10. **Part 3 (transfer).** For nonzero clusters, $1/F_a\le A|C_a|^C$. Since $C\ge1$, $x\mapsto x^C$ is superadditive on
    $\mathbb N$, so $\sum_a|C_a|^C\le(\sum_a|C_a|)^C\le k^C$ and $h\ge(Ak^C)^{-1}$. Then $2^{D/2}\ge2Ak^{C+1}2^R$ gives
    $\epsilon\le(2Ak^C)^{-1}\le h/2<h$. Also $h\le F_a\le1$, so $\epsilon\le\frac12$. PS gives
    $F\ge h(1-\frac12)^2/(1+\frac12)=h/6\ge(6Ak^C)^{-1}$. Correct. ($A\ge1$ is not needed.)
11. **Part 4 (instances).**
    - Two terms: rank $\le2$ gives $F_a\ge\frac38$ (S43190; rank one gives $1$). So $h\ge\frac3{8p}\ge\frac3{8k}$, and
      $\epsilon\le\frac h2$ is implied by $\epsilon\le\frac3{16k}$, which is $2^{D/2}\ge\frac{16}3k^22^R$. Then $F\ge\frac h6\ge\frac3{48k}=\frac1{16k}$. Correct.
    - Three terms: $F_a>0.0466>\frac1{22}$ (S46502). So $h>\frac1{22k}$, and $\epsilon\le\frac1{44k}$ is $2^{D/2}\ge44k^22^R$.
      Then $F\ge\frac1{132k}$. Correct.
    - Both are also exactly part 3 with $C=1$: $A=\frac83$ gives the condition $2^{D/2}\ge\frac{16}3k^22^R$ and $6A=16$, and
      $A=22$ gives $2^{D/2}\ge44k^22^R$ and $6A=132$, since $F_a\ge A^{-1}\ge A^{-1}|C_a|^{-1}$. The constants agree.
12. **Vanishing cluster vectors.** If $f_a=0$ for some $a$ (cancellation inside a cluster), $F_a$ is undefined.
    The proof drops such clusters: $h$ runs over nonzero clusters only, while $\epsilon$ keeps the total $k$,
    which is still an upper bound for $K'/2^R$. Every step above survives. Not all clusters can vanish, since
    $f$ is a unit vector. The card should say this explicitly (the candidate card text does not).

## Problems

1. Corollary NO (part 2) is stated in the proof file without the hypothesis $k^22^{-D/2}<1$, and is false
   without it (check 9). It also uses the monotonicity of the PS bound in $h$ silently, because
   $h=1/p'$ with $p'$ the number of nonzero coefficients, not $1/k$.
2. The treatment of zero cluster vectors (check 12) is a parenthesis in the proof and absent from the
   candidate card text.
3. Minor: the middle expression of the cross-term display drops the factor that becomes $\sqrt{|T_a|}\le\sqrt K$.

## Required fixes

1. **Card, part 2.** The near-orthogonality bound must carry the hypothesis $k^22^{-D/2}<1$ (equivalently
   $\epsilon<1/k$). I could not open the card file. If its part 2 already states this hypothesis, or states
   the bound "under $\epsilon<h$", nothing changes. If it does not, part 2 is false as written (check 9), and
   the card must be deprecated with `superseded_by` and rewritten with the hypothesis. Everything else
   stands.
2. **Proof file, Corollary NO.** Add "$k^22^{-D/2}<1$" and one line: PS gives $h=1/p'\ge1/k$ ($p'$ = number of
   nonzero $c_i$), and the bound $(h-\epsilon)^2/(h(1+\epsilon))$ increases in $h$ on $h>\epsilon$.
3. **Card (or History, if the Statement is already fixed): zero clusters.** Say that clusters with $f_a=0$
   are dropped from $h$, while $\epsilon$ keeps the total $k$.

## Optional fixes

- In the cross-term display, write $\sqrt{|T_a|K'}\le K$ explicitly.
- Note that (F4) follows from (F1), (F2) and Parseval, so it needs no separate citation.
- Corollary TR does not need $A\ge1$. The two instances are exactly TR with $C=1$ and $A=\frac83$, $A=22$;
  saying so makes the constants $16$ and $132$ self-evident.
- "Sharp as $D\to\infty$" is proved for $p=2$ through S46821, and for singletons with any $p$ by iterating it;
  general $p$ with arbitrary cluster fidelities follows the same way, but the proof file does not say so.

## Novelty

S46501 uses the same frame (the supports of the terms in the eigenbases of their centres) and the
same far-pair estimate. It gets the cluster-blind bound $F\ge1/(2k2^R)$ under $2^{D/2}\ge2k2^R$, which
decays with the radius. PS adds one new step, the witness localisation: the optimal witness of
a cluster lies within $\log_2(|T_a|/F_a)$ of its centre, so it sees the other clusters only at overlap
$2^{-D/2}\sqrt{|T_a|/F_a}$. That replaces $1/(k2^R)$ by the harmonic combination $h$ of the true cluster
fidelities, with the sharp leading constant ($1/k$ instead of $1/(2k)$ at $R=0$, and $1/(16k)$, $1/(132k)$
independent of $R$ for small clusters). This is a modest but genuine strengthening, and the citation
of S46501 is appropriate. I know of no published parallel-sum statement for stabilizer fidelity. The
mechanism (a dominant witness for nearly orthogonal pieces) is standard in spirit.

## Verdict

Theorem PS (part 1), Corollary TR (part 3) and the instances with constants $16$ and $132$ (part 4)
are proved, with the constants and separation conditions exactly as stated. Part 2 is proved under
$k^22^{-D/2}<1$, which the brief's reading of the card presupposes ("check that the hypothesis is right").
That hypothesis is necessary. The verdict below is for a card whose part 2 includes it (required
fix 1). If the card's part 2 lacks it, read this verdict as Wrong for part 2 and supersede the card.

Verdict: Correct
