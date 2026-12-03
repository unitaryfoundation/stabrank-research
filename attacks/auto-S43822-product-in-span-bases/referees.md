# Referee reports

Each section below is one referee's report, moved here unchanged by `scripts/consolidate_round.py` (only the heading levels were shifted).

# 02-referee-s44900

## Referee report on S44900

Referee: fresh-context referee (not the prover), 2026-12-03. Read only; no code run.

### Scope

Statement of S44900 (parts 1-3) against `README.md#01-exponent-barrier`, `verify_witness.py`,
`check_closed.py` (`stabilizer_states`), `witness-k15.txt`, `verify-k15.log`.

### 1. Lemma 1(a)

Correct. $L$ independent and closed, $\dim W=k$. A basis of $W$ of unit stabilizer states
in $W$ has $k$ elements; each is $\omega\phi_i$ by closedness; two cannot be multiples of
the same $\phi_i$ (they would be dependent), so $i\mapsto\pi(i)$ is injective on $k$
elements, hence a bijection. Gram $=D^*P^TGPD$, unitarily similar to $G$.

### 2. Lemma 1(b)

Correct. $G$ Hermitian positive definite, $\|\Phi G^{-1}u\|^2=u^*G^{-1}\Phi^*\Phi G^{-1}u
=u^*G^{-1}u=R(u)$. $\Phi^*\Phi G^{-1}u=u$, so $|\langle\phi_i|v\rangle|^2=|u_i|^2/R(u)=1/R(u)$
for every $i$, and every unit stabilizer state of $W$ is $\omega\phi_i$: the in-span
fidelity of $v$ is exactly $1/R(u)$.

Cauchy-Schwarz: $\langle x,y\rangle_G=x^*Gy$ is an inner product ($G\succ0$).
$\langle G^{-1}u,a\rangle_G=u^*G^{-1}Ga=u^*a=\sum_i\bar u_ia_i=\sum_i|a_i|=\|a\|_1$
(with $u_i=a_i/|a_i|$, and any unimodular $u_i$ where $a_i=0$). Hence
$\|a\|_1^2\le(u^*G^{-1}u)(a^*Ga)$, i.e. $R(u)\ge R(a)$ for this $u$. Since $a\ne0$ and
$G\succ0$, $a^*Ga>0$. Correct.

### 3. Tensor-power argument

Gram: $\langle\phi_I|\phi_J\rangle=\prod_t\langle\phi_{i_t}|\phi_{j_t}\rangle$, so the Gram of
$L^{\otimes m}$ is $G^{\otimes m}$; its eigenvalues are products of eigenvalues of $G$, all
positive, so it is independent with $\lambda_{\min}=\lambda^m$, and
$(G^{\otimes m})^{-1}=(G^{-1})^{\otimes m}$ gives $R(u^{\otimes m})=R(u)^m$. Correct.

Closedness of $L^{\otimes m}$ (S44220(2)). I could not open the S44220 card (see
Limitations), so I checked the fact independently; it holds. Induct with
$W_1=\mathrm{span}\,L^{\otimes(m-1)}$, $W_2=W$, both independent and closed. Let $\psi$ be a
stabilizer state in $W_1\otimes W_2$. The range of its reduced state on the first block
is a stabilizer code space contained in $W_1$. If its dimension were $\ge2$ it would contain
a 2-dimensional stabilizer code, hence three pairwise non-parallel, linearly dependent
stabilizer rays (the encoded $|0\rangle,|1\rangle,|+\rangle$). By closedness they would be
three distinct elements of an independent list, which is impossible. So $\psi=s\otimes t$
with $s\in W_1$, $t\in W_2$ stabilizer states, hence a multiple of a list element.

Passage to the limit. $W_m$ is spanned by $k^m$ stabilizer states on $4m$ qubits, and
IN-SPAN and IN-FID are uniform in $n$, so $k$ is correctly replaced by $k^m$ with the same
$(A,C)$:
- IN-SPAN: every in-span stabilizer basis of $W_m$ has $\lambda_{\min}=\lambda^m$ (Lemma 1(a)),
  so $\lambda^m\ge A^{-1}k^{-Cm}$, i.e. $C\ge\log(1/\lambda)/\log k-\log A/(m\log k)$;
- IN-FID (read as: every unit $v$ in a span of $k$ stabilizer states has a unit stabilizer
  state in the span with $|\langle s|v\rangle|^2\ge A^{-1}k^{-C}$): Lemma 1(b) for
  $u^{\otimes m}$ gives $R(u)^{-m}\ge A^{-1}k^{-Cm}$.
Let $m\to\infty$; $k\ge2$ makes $\log k>0$. Correct.

If IN-FID is instead read in extent form (in-span extent at most $Ak^C\|v\|^2$), the
conclusion is unchanged: on a closed independent list the in-span decomposition of
$v=\Phi a$ is unique, its extent ratio is exactly $R(a)$, and $R(a^{\otimes m})=R(a)^m$.
So part 1 holds under either reading.

### 4. Computation

Witness: 15 lines of 16 symbols; row $i$ is normalised by $\sqrt{|\mathrm{supp}|}$, so each
row is a unit vector. `G = A.conj() @ A.T` is the Gram $\langle\phi_i|\phi_j\rangle$.

All stabilizer states. `stabilizer_states(4)` runs BFS from $|0000\rangle$ under $H_q$, $S_q$
and all CNOTs, which generate the Clifford group; since the group is finite, closure under
the generators is the whole orbit, i.e. all stabilizer rays. Rays are keyed by fixing the
first nonzero entry real positive and rounding to 6 decimals. Normalised entries are
$c\{0,\pm1,\pm i\}$ with $c\in\{1,2^{-1/2},\frac12,2^{-3/2},\frac14\}$, none near a rounding
boundary, so the key is canonical (no split and no merge of rays). The logged count 36720
equals $2^4\cdot3\cdot5\cdot9\cdot17=36720$, the number of 4-qubit stabilizer states.

Check 1 (list states are stabilizer). $|\langle s|\phi_i\rangle|^2=|g|^2/(|S_1||S_2|)$ with $g$
a Gaussian integer and $|S_1||S_2|\le256$, so `isclose(.,1)` forces exact equality, hence
$\phi_i=\omega s$. Rigorous.

Check 2. `eigvalsh` gives $\lambda_{\min}=0.000995250$. Entry errors are $\sim10^{-16}$, so by
Weyl the eigenvalue error is $\lesssim15\cdot10^{-16}$: $0<\lambda_{\min}\le0.0009953$
(margin $5\cdot10^{-8}$). Independence follows.

Check 3 (closedness). $Q$ from QR of the $16\times15$ matrix is an orthonormal basis of $W$;
`res` is each stabilizer state's distance to $W$. Exactly 15 states have residual
$<10^{-8}$ (max $5.8\cdot10^{-16}$), each at overlap 1 with a list element, so they are
the 15 list rays; every other state is at distance $\ge0.006175$, thirteen orders above the
float error. So $W$ holds no other stabilizer ray: closed. Correct.

Check 4. The certificate does not depend on the ascent being optimal: by Lemma 1(b)
any $a$ gives a valid lower bound. Line 8 of the log evaluates $R$ on the rounded vector
`ar`, which is exactly the printed list (shortest float repr of 6-decimal values):
$11773.5735$. Hand check from the printed $a$: $\|a\|_1\approx7.64$, $\|a\|_2^2\approx4.98$,
so $a^*Ga\approx58.4/11773\approx4.96\cdot10^{-3}$, while $\lambda\|a\|_2^2\approx4.95\cdot10^{-3}$:
$a$ is essentially the bottom eigenvector, and $R(a)\le\|a\|_1^2/(\lambda\|a\|_2^2)\approx11790$
is consistent with the logged value (and with $R\le k/\lambda\approx15072$). The float error
of $a^*Ga$ is $\lesssim225\cdot10^{-16}$, relative $\sim10^{-11}$, against the margin
$0.57/11773\approx5\cdot10^{-5}$. So $R(a)\ge11773$ holds.

### 5. Numerical consequences

$\ln15=2.708050$.
- $1/0.0009953=1004.72$, $\ln=6.90776+0.00471=6.91247$, $/\ln15=2.55256\ge2.55$.
  (Logged $\lambda$: $\ln(1004.773)=6.91252$, $2.55258$; $\log_2=9.9727$, matches.)
- $\ln11773=4\ln10+\ln1.1773=9.21034+0.16322=9.37356$, $/\ln15=3.46137\ge3.46$.
Part 3 follows from parts 1 and 2. Correct.

### 6. Description remarks

- "Through S43823, IN-SPAN gives degree $C+1\ge3.55$": matches S43823's Statement
  ($\mathcal S_{\rm opt}(k)\le Ak^{C+1}$). Accurate.
- "Through S44541 part 2, IN-FID gives degree $C\ge3.46$": not checked (card not opened).
- "Neither in-span route can give degree 3 (S43110)": accurate for these reductions. It can
  be strengthened: S43110's Description says degree $C$ reaches $0.07$ through S42121(2)
  exactly when $C\le3.2635$, and $3.46,3.55>3.2635$, so the routes miss S43105 that way too.
- "Improves $C\ge1$ of S44220 part 5": not checked (card not opened).
- "Global extent may use states outside the span": accurate.

### Limitations

Without a directory listing I could not open the files of S44220, S44540 and S44541 (their
slugs are not in the stale `INDEX.md`, which ends at S43981, and no dossier exists). Part 1
needs from them only (i) closedness of tensor powers, proved independently in Section 3,
and (ii) the form of IN-FID, for which both natural readings are covered in Section 3.
The coordinator should confirm that S44540's Statement is one of those two readings.

### Optional fixes

- Id hygiene: `attacks/auto-S41800-error-ladder/README.md` names S44540 as the error-ladder
  bottom rung and S44541 as Conj E$_2$, and this round's README calls IN-FID S44542. If two
  cards share id S44540, `[[S44540]]` in the Statement is ambiguous; check the build.
- Theorem 2 of the proof writes $C\ge\log R(u)/\log k$ for $|u_i|=1$; the card states only
  the $R(a)$ form, which is what part 2 certifies. Fine as is.
- Description, (2): "within $10^{-8}$ of the span" means "at distance $<10^{-8}$"; fine.
- Add the 3.2635 threshold remark of Section 6.

Verdict: Correct
