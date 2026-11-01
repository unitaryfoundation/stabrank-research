# Referee U01 (round 40), line M01: S4540, S4541, S4542, S4543

Independent referee of `attacks/round40-conditioning/M01-note.md`, Sections 0-4, by hand. I did not write these proofs. No History, report or other referee file was read before the verdicts.

| id | verdict | holds as sealed? | decisive reason, at most 40 words |
|---|---|---|---|
| S4540 | Correct | yes | Circle intersection, Lemma 0.1 (derivative law), the rank-one case via S3505, and both expansions of $\lvert f\rvert^2$ rechecked. Every clause proved, including equality at $(-1)^{x_1x_2}$ and the real case with $\pm i$ ratio. |
| S4541 | Correct | yes | Lemma 2.1, the $\mu_4$ case split of Prop 2.2, square argument, flat argument, and the test vector $n$ all recomputed. All eigenvalues and $\lVert n\rVert^2=2^{1-L}(1-2^{-L})$ hold; $L=1$ checked apart. |
| S4542 | Correct | yes | All five $f_j$ rederived from the sealed $q_j$, all 63 table entries recomputed, $n_P$ recounted, three cubics recomputed, Lemma 3.2 graph and every support size rechecked. |
| S4543 | Correct | yes | Triangular inversions, Frobenius bounds, Schur complement step and restriction counts rechecked. $\lvert m\rvert^2\le\frac12$ follows from S3505 at $J=[n]$; the last step of (1) is S4464(2) as sealed. |

## Notes

**Conventions.** Phase, stabilizer state, (P1)-(P3) and (W) rechecked. (P2) comes from $Q(x+h)-Q(x)\equiv Q(h)-2\sum a_jx_jh_j+2\sum b_{jl}(x_jh_l+x_lh_j)$. (W): one linear and one quadratic equation, so degree sum $3$, and Warning's second theorem needs $n>3$, which holds at $n=6$ and on the $4$-flat $D_a$. The law $\lvert\mathbb Ep\rvert\in\{0,2^{-\mathrm{rk}/2}\}$ is S3505(3) at $J=[n]$ applied to $(-1)^{\lvert x\rvert}p$, which has the same $M$.

**S4540.** (1) A rank zero $p$ is a nonconstant character, so it lies in the first case; the note skips this and it is immediate. Rank one: $c_h$ is a character on $u^\perp$, so $p=\chi_v\,g(u\cdot x)$, and $\mathbb Ep\ne0$ forces $v\in\{0,u\}$. Checked $i^{x_1x_2}$ is not a phase, as the clause needs. (3) The ratio $(1+ir)/(1-ir)$ is never $\pm1$ for real $r\ne0$, so it is $\pm i$ and Lemma 0.1 applies to $f\bar\phi_1$. Ranges: $s=1$ is trivial, and $s=2$ agrees with (1).

**S4541.** Recomputed: $\alpha i^x+\beta(-i)^x=1$; $\mathbb EB_k=\beta^{k-1}\alpha$; $(-1)^x=(i^x-\beta)/\alpha$; $\lvert\langle e_m,\chi\rangle\rvert=2^{-(m-1)/2}$. Prop 2.2: for $p,q\ne0$, $p=c(1+i)/(1-\omega)$ gives $h=c\frac{i-1}2,\ c(i-1),\ 0$ for $\omega=-1,i,-i$, and $t\in\{\sqrt2\lvert c\rvert,\lvert c\rvert/\sqrt2,\lvert c\rvert\}$ are distinct. Every fibre has a nonzero value, so $t$ is one number. (2): from $\{\pm\nu\pm\nu'\}=c\mu_4$, put $w_1=\nu+\nu'$, $w_2=\nu-\nu'$, then $w_2=\pm iw_1$ and $\nu'=\pm i\nu$. (3): the only linear relation among the $2L+1$ rays is $\sigma=B_1(x)-B_1(y)$, so there are three bases up to choice. At $L=2$: $\lVert n\rVert^2=\frac38$, coefficient norm $1$ in the replaced basis, and Rayleigh $\frac14$ in $F_L$, which is $2^{-L}$ as it must be. (4) uses unit stabilizer states, consistent with $\Lambda_S$ of S2300, S2301. The final sentence is asymptotic in even $s$, which is enough.

**S4542.** $f_1,f_2,f_3,f_4,f_5,f_7$ of the note match $q_j+q_6$ term by term. I recomputed $P(x)$ at all 63 points by restricting to the four slices $(a,c)$, and every entry agrees. Row counts: row $00$ gives $3$ each for $15,57,35,25,45$; rows $10,01,11$ give $3$ each for $34,37,47$ and $1$ each for $12,13,14,17,23,24,27$. Totals: $n_P=9$ on $Y$, $3$ elsewhere, sum $36+27=63$. $z_j=16,28$. Cubic: trace $26$, minors $48+45+63=156$, determinant $576-72-72-36-288=108$; least root $t\approx0.7942$. $V^{(j)}$ blocks: $j=6$: $t^2-18t+63$, roots $9\pm3\sqrt2$. $j\in X$: trace $24$, minors $48+45+54=147$, determinant $480-48-48-30-192=162$, least root $\approx1.406$. $j\in Y$: trace $27$, minors $48+54+78=180$, determinant $672-48-48-24-336=216$, least root $\approx1.532$. Each trace of $G$ sums to the dimension. Flats: $1+f_5=(1+a)(1+c)$, $1+f_2=(1+c+e)(1+g)$, $1+f_1=(1+a+b)(1+a+d+e)$.

Lemma 3.2: pair list rechecked over the $\binom82$ distinct pairs of class $1$, plus $aa$ and $bb$; degree $3$ in the class $0$ graph; class $1+i$ has only four values. Theorem 3.3: $v=c(\chi_a+i\chi_d)$ with $c=\frac{i-1}2$ reproduces $1,i,-i,-1$ on the four cases, and $v^2=\chi_a\chi_d$ off $0$. Supports: (B) $15,27$; (C) $24,36,36$; (D) $p=5$: $48,36$; $p=4$: $39,27,27$; $p=3$: $36,24,24,36$. So $\sigma$ and $\sigma+1$ are powers of $2$ only at $\sigma=15$, $\sigma+1=16$, $a\in X$. Rays: $6+0$ for $j=6$, $6+2$ on $X$, $6+3$ on $Y$. Checks of the note also hold: $Gc=\mathbf 1$ with sum $64$; $e_2(\chi)-2e_1(\chi)-3=0$ at both kinds of point; the spread on row $00$.

**S4543.** (1): $c=Md$ with $M_{T,U}=\sigma^{-U}(-m)^{U\setminus T}$, and the step is $\lVert M\rVert_{\mathrm{op}}^2\le\lVert M\rVert_F^2$. (2): $\lambda_0\le1$ holds automatically, as the Gram matrix has unit diagonal, so $\lambda_0^{\lvert T\rvert}\ge\lambda_0^{\log_2s}$. Independence is sealed in (2) but not in Prop 4.2 of the note: it follows at once, since the final inequality $\lVert c\rVert^2\le C\lVert f\rVert^2$ is derived for every $c$ through the unitriangular change of basis. Schur: $S^{-1}$ is a principal block of $G^{-1}$, so $\lambda_{\min}(S)\ge\lambda_0$. An empty $\Delta$ ($s=0$) is vacuous. (3): if $v'$ is not an ancestor of $v$ then $v'$ is not the root, and the edge above $v'$ is not on the path to $v$. For $r=1$ a nonempty down-set contains the root, giving $1+3(s-1)$.

**`uses` corrections.**
- S4541: S3505 is listed and never invoked in Section 2. Remove. S4461 and S2301 are for notation and normalisation only; harmless.
- S4542: S0120 is invoked by the Statement ("rigid in the sense of S0120") and sits only in `related`. Add to `uses`. S4460 is used only in a sanity check, not in the proof. Remove or move to `related`.
- S4540, S4543: exact.

**Cited cards rechecked.** S3505(3) `refereed`; S4460(c) `refereed`; S4461(1) `refereed`, same $B_k$; S4464(2) `refereed`, the inequality $\sum3^{\lvert T\rvert}\le s^2$; S2301 `refereed`, normalisation of $\xi$; S4532 `proved`, identity used. S0001, S0120 are definitions. New card cited: S4540.

**Unsealed text.** S4541, Tests: optimality among two orthonormal arms is argued tersely at the end of the note. It holds: if $\sum_{j\le t}2^{-r_j}<1$ with $r_j\ge1$ then $1-\sum\ge2^{-t}$, by merging two equal least terms, or, if the least term $2^{-r}$ is unique, by induction when $r\ge t$ and by $1-\sum\ge2^{-r}$ when $r<t$. Benchmarks in S4540's Description ($s^2$ phases, $3s-2$, $s^{(\log_2s-1)/2}$) and the star and path remarks in S4543 rechecked.

## Flags

- S4540 is a new card cited by S4541 and S4542. It is refereed here, not taken on trust.
- S4532 (`proved`): the recomputed table is a hand check of its identity at all 64 points, from its sealed $q_j$. Not a referee of its other clauses.
- S0137(a): S4542(4) answers the rigidity half (only $V^{(6)}$ is rigid). The $a_{\max}$ half stays open.
- Lemma 0.1 and (W) are clauses of no card. S4541 and S4542 reach Lemma 0.1 through `uses: S4540`, and (W) only through the note. Sound, but a later user cannot cite them by id.
- Not refereed here: note Sections 5-7 (S4544-S4547, Prop 6.1, which has no card).
