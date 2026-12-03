# Referee reports

Each section below is one referee's report, moved here unchanged by `scripts/consolidate_round.py` (only the heading levels were shifted).

# 02-referee-s44660

## Referee report: S44660

**Verdict:** Correct

Fresh-context referee, 2026-12-03. Read: card S44660 (Statement 1-3, Description), proof `attacks/auto-S44221-word-lists/README.md#01-word-lists`, and the cited cards S44220, S44221, S2301 (with S2300), S40887 (and S4547 for $\tau$). No computation was run; all checks below are by hand.

### Checks

**1. Setup.** Write $w_u=x_1^{u_1}\otimes w'_{u'}$. Then $\langle w_u|w_v\rangle=g_{u_1v_1}\,G'_{u'v'}$ with $g_{ab}=\langle x_1^a|x_1^b\rangle$, so $g=\begin{pmatrix}1&\rho\\ \bar\rho&1\end{pmatrix}$, $\rho=\langle a_1|b_1\rangle$, and $K_W$ is the principal submatrix of $g\otimes G'$ on $W$ (first site as the outer index). Correct.

**2. Decomposition of $g$.** With $\theta=\bar\rho/r$, $z=(1,\theta)^{\mathsf T}$: $zz^*=\begin{pmatrix}1&\bar\theta\\ \theta&1\end{pmatrix}=\begin{pmatrix}1&\rho/r\\ \bar\rho/r&1\end{pmatrix}$, so $(1-r)I+r\,zz^*=g$. For $r=0$, $\theta=1$ and both sides are $I$. Correct.

**3. The quadratic form.** With slices $c_0=x$, $c_1=y$: $c^*(g\otimes G')c=\sum_{a,b}g_{ab}\,c_a^*G'c_b$. The identity part gives $(1-r)(x^*G'x+y^*G'y)$. The rank-one part gives $r\sum_{a,b}z_a\bar z_b\,c_a^*G'c_b=r\,(\sum_a\bar z_ac_a)^*G'(\sum_b\bar z_bc_b)$ with $\sum_a\bar z_ac_a=x+\bar\theta y$. So the merged vector is $x+\bar\theta y$, exactly as written, and $|\bar\theta|=1$ gives $|\beta|=|y_{u'}|$. Phases and conjugations are right.

**4. Induction hypothesis applies.** $x$, $y$, $x+\bar\theta y$ are supported on $W_0$, $W_1$, $U=W_0\cup W_1\subseteq\{0,1\}^{m-1}$; each form equals the form of the principal submatrix $G'_{W_0}$, $G'_{W_1}$, $G'_U$, which are Gram matrices of word lists on sites $2,\dots,m$, whose letters still satisfy $r_j\le\frac12$. $U\neq\emptyset$ since $N\ge1$, and $|U|\le N_0+N_1=N$. The induction is over $m$, universally in the letter data, so the hypothesis is available for every such sublist. Coefficients $1-r\ge\frac12$ and $r\ge0$ are nonnegative, so lower bounds may be inserted termwise. Correct.

**5. Base case.** $m=0$: $\{0,1\}^0$ is the single empty word, $w=1$ (empty tensor product), $K_W=(1)$, $\lambda_{\min}=1=1/|W|$. For $m=1$ the step uses $G'=(1)$ on $\{\emptyset\}$; consistent.

**6. One slice empty** ($N_1=0$): $y=0$, $U=W_0$, $|U|=N$, so $c^*K_Wc\ge(1-r)\|x\|^2/N+r\|x\|^2/N=\|c\|^2/N$. Correct.

**7. Both slices nonempty.** $p=N/N_0$, $q=N/N_1$, both $>1$; $\frac1p+\frac1q=1$ gives $pq=p+q$, so $(p-1)(q-1)=1$. Multiplying by $N$: $Nc^*K_Wc\ge(1-r)p\|x\|^2+(1-r)q\|y\|^2+r\|x+\bar\theta y\|^2$ (uses $1/|U|\ge1/N$ in the right direction). Subtracting $\|c\|^2=(1-r+r)(\|x\|^2+\|y\|^2)$ gives the displayed bound; since $x,y$ vanish off $U$, every norm is a sum over $u'\in U$, so the right side is exactly $\sum_{u'\in U}[\dots]$. The bracket equals $(1-r)(p-1)|\alpha|^2+(1-r)(q-1)|\beta|^2+2r\,\mathrm{Re}(\bar\alpha\beta)=(\bar\alpha,\bar\beta)M(\alpha,\beta)^{\mathsf T}$ with $M$ as stated. Coordinates of $U$ in only one of $W_0,W_1$ have $\beta=0$ or $\alpha=0$ and are covered by the same $M$ (the bracket is then a positive diagonal term). $\det M=(1-r)^2\cdot1-r^2=1-2r\ge0$, diagonal positive, so $M\succeq0$. Correct.

**8. Worked instance of the step.** $W=\{00,10,01\}$, $r=\frac12$: $W_0=\{0,1\}$, $W_1=\{0\}$, $p=\frac32$, $q=3$, $(p-1)(q-1)=1$, $M=\begin{pmatrix}1/4&1/2\\1/2&1\end{pmatrix}$, $\det M=0$. Consistent.

**9. Small cases by hand** (all $r_j=r$ real).
- Star $W=\{00,10,01\}$: $K=\begin{pmatrix}1&r&r\\ r&1&r^2\\ r&r^2&1\end{pmatrix}$. The antisymmetric vector $(0,1,-1)$ has eigenvalue $1-r^2$. On the symmetric part (basis $e_{00}$, $(e_{10}+e_{01})/\sqrt2$) the matrix is $\begin{pmatrix}1&\sqrt2r\\ \sqrt2r&1+r^2\end{pmatrix}$, trace $2+r^2$, determinant $1-r^2$, eigenvalues $\frac12\big(2+r^2\pm r\sqrt{r^2+8}\big)$.
  - $r=\frac12$: $\lambda_{\min}=\frac12(2.25-0.5\sqrt{8.25})\approx0.4069\ge\frac13$; star quotient $\frac{1-r^2}{1+2r^2}=0.5\ge0.4069$.
  - $r=\mu=2^{-3/2}$: $\lambda_{\min}=\frac12(2.125-\mu\sqrt{8.125})\approx0.5586\ge\frac13$; star quotient $\frac7{10}=0.7\ge0.5586$.
- Subcube $W=\{0,1\}^2$: $K=g\otimes g$, eigenvalues $(1\pm r)(1\pm r)$, minimum $(1-r)^2$. At $r=\frac12$ this is $\frac14=1/|W|$, so part 1 is attained with equality on subcubes at $r=\frac12$. At $r=\mu$: $(1-\mu)^2\approx0.4179\ge\frac14$.
- Subcube in general: $\lambda_{\min}(\bigotimes_jg_j)=(1-r)^m=|W|^{-\log_2(1/(1-r))}$, and $\log_2(1/(1-r))>1$ iff $r>\frac12$. So for $r>\frac12$ part 1 fails; the threshold $\frac12$ is sharp for the conclusion, not only for the proof step.

**10. Star Rayleigh quotient** (general $d$). $c_0=1$, $c_{e_i}=-1/(rd)$, $K_{0e_i}=r$, $K_{e_ie_j}=r^2$ ($i\ne j$). Then $c^*Kc=1+\frac1{r^2d}-2+\frac{d-1}{d}=\frac{1-r^2}{r^2d}$ and $\|c\|^2=\frac{1+r^2d}{r^2d}$, quotient $\frac{1-r^2}{1+r^2d}$. Complex overlaps are made real by rephasing each $b_j$, a diagonal unitary conjugation of $K_W$. At $r=\mu$, $\mu^2=\frac18$ gives $\frac7{8+d}$, matching S44220(4).

**11. Part 2.** $\langle0^3|{+}^3\rangle=2^{-3/2}=\mu\approx0.354<\frac12$, real, so part 1 applies; the word Gram matrix is $\mu^{d(u,v)}$ (product of $1$ on agreeing sites and $\mu$ on disagreeing ones), as S44220(4) states. Hence S44221 holds with $A=C=1$ (its $m\ge1$ is covered). Optimality: stars give $\lambda_{\min}\le\frac7{N+7}$ with $N=d+1$; for $C<1$ and any $A$, $A^{-1}N^{-C}>\frac7{N+7}$ for large $N$. Correct.

**12. Part 3.**
- Tensor products of stabilizer states on disjoint qubit blocks are stabilizer states (product of the stabilizer groups), so each $w_u$ is a normalized stabilizer state on $n=\sum_j n_j$ qubits.
- $\xi(v)\le\|c\|_1^2$: immediate from the definition of extent $\xi=\Lambda_S^2$ as the least squared $\ell_1$ norm of a decomposition into normalized stabilizer states. S2301 uses this notation but does not state the inequality; S4547(1)'s proof states it explicitly (see Optional fix 1).
- $\|c\|_1^2\le k\|c\|^2$ (Cauchy-Schwarz) and $\|v\|^2=c^*K_Wc\ge\lambda_{\min}\|c\|^2\ge\|c\|^2/k$. So $\xi(v)\le k^2\|v\|^2$. Correct.
- $\tau_{\rm stab}$ (S40887): minimum of $\dim W/\lambda_{\min}(G(P))$ over $W\supseteq V$ with a normalized stabilizer basis $P$. $\lambda_{\min}(K_W)>0$ makes the $k$ words linearly independent, so they are a basis of $W=V$, $\dim V=k$, and $\tau_{\rm stab}(V)\le k\cdot k$. Correct.

**13. Bookkeeping.** `uses` lists S0001, S2301, S40887, S44220; all are used. Statement and Description agree with the proof file.

### Required fixes

None.

### Optional fixes

1. The extent inequality $\xi(v)\le\|c\|_1^2$ is cited to S2301, whose Statement does not contain it; it is the definition of $\Lambda_S$. Cite it as "by definition of extent" or point to S4547(1), whose proof states it.
2. Add the observation of Check 9: at $r=\frac12$ subcubes attain $\lambda_{\min}=1/|W|$, so part 1 is exactly tight there, and for $r>\frac12$ the conclusion itself (not only the proof) fails on subcubes. The card's "For $r>\frac12$ the full subcube ..." should say "with all $r_j=r$".
3. The README log says "S44221 set to proved", but the card S44221 still has `status: stated` (its History records the answer). Either update the status as the protocol requires for an answered conjecture or correct the log line.
4. The README "Method" paragraph writes $g$ with real $r$ and $\mathbf 1\mathbf 1^{\mathsf T}$; the proof itself handles complex $\rho$ correctly. A one-word "after rephasing" would align the two.
