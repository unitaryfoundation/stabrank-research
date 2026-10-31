# Referee N44

Round 36, batch N44. Cards: S0014, S0309, S0346, S0349, S3502, S3703, S3987.

## 1. Table

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S0014 | Correct | yes | Amplitude check of the contraction gives $T^{\otimes(n+4)}$ exactly; rank bound by stabilizer contraction; last clause needs $\chi(T^{\otimes3})\le3$, unlisted, see section 3. |
| S0309 | Correct | yes | Note 6d's sandwich of limsup, $\inf_H$, $\inf_s$, liminf is complete; packing theorem for general $H$ holds (regular auxiliary hypergraph, small codegree). |
| S0346 | Wrong | no | Depth clause false for Note 0's "minimal": the ten point masses of $\delta_{5,2}$ are a minimal decomposition of depth $0$. Proof covers only $r=\chi$. Clauses (1)-(4) and $(7,2)$ stand. |
| S0349 | Wrong | no | Card drops Note 6h's hypothesis $k\le n/2$. Equality also holds at $(2,2)$ and $(5,3)$, unlisted; "the fifteen cells" are infinitely many without it. True with $k\le n/2$. |
| S3502 | Correct | yes | Expansion, top-degree law, valuations, Kravchuk splitting all follow from $\prod_{j\in\mathrm{supp}(x)}(1-2z_j)$; checked also at $k=0$ and for the two divisibility claims. |
| S3703 | Correct | yes | Odd sums of the $x_i$, injectivity of $\tilde\iota$ and S3360(1) give every clause; $p\ge2$ from S3360 forces $k>r$. |
| S3987 | Correct | yes | All five clauses follow from S3761 and S2621(1) at the anchor; the set list, the valuation dichotomy and the degree bound were recomputed. |

## 2. Clauses that stand

**S0346.** The preamble, the digit identity, and items (1), (2), (3), (4) stand as sealed. The clause "at $(7,2)$ every decomposition with at most five terms has depth $\ge2$" stands. The clause "at $(5,2),(6,2),(5,3),(6,3),(7,3)$ every minimal decomposition has depth $\ge2$ and the known minimal decompositions have depth exactly $2$" stands with "minimal" replaced by "optimal ($r=\chi$)", and fails as sealed.

**S0349.** With the hypothesis $1\le k\le n/2$ added, every clause stands. Without it these stand: equality at $k=1$ for $n\le8$ and at the six listed cells; strictness at every cell with $k\ge2$, $5\le n-k\le7$ (the slice to $(7,2)$ needs no $k\le n/2$; for those cells $\chi\ge5>L$). What fails is "exactly" and the count "fifteen".

## 3. `uses` corrections

- S0014: add S0005, for $\chi(T^{\otimes3})\le3$ in $\chi(T^{\otimes(4l+3)})\le3^{l+1}$. All listed are invoked.
- S0309: none.
- S0346: invoked but not listed: Note 8b Lemma 1 and Proposition 3, i.e. S0341 (now only `related`) for $\rho_2(\delta_{n,2})\le n^2/8+O(n\log n)$. S0341's sealed text does not contain that bound, only its Description; add `writeup/series/08b_obstructions_analytic.tex` to `proofs` as well. All listed are invoked.
- S0349: none. S0030 is not needed: $k=1$ with $n-k\le7$ means $n\le8$, covered by S0371.
- S3502: S0047 and S2320 are never invoked: remove. S2323 is used only as the sealed source of $D_B$, $i^{x^TBx}$; its clause (3) is the general identity. Keep.
- S3703: none. The note uses only S3360(1); route 06's S2841, S3120 are not needed.
- S3987: none. S2621(1), S3760, S3761, S3970 are all invoked.

## 4. Notes

**S0014.** Take $T=|0\rangle+\omega|1\rangle$. Write $\mathrm{cat}_6=|0\rangle\sum_{|y|\text{ even}}i^{|y|/2}|y\rangle+|1\rangle\sum_{|y|\text{ odd}}i^{(|y|+1)/2}|y\rangle$, $y\in\mathbb F_2^5$. Contracting with $\langle00|-i\langle11|$ gives the even part unchanged and $-i\omega\,i^{(|y|+1)/2}=\omega^{|y|}$ on odd $y$, so the result is $T^{\otimes(n-1)}\otimes T^{\otimes5}$ exactly. The three terms of `eq:cat6` were checked at weights $0,2,4,6$; $K_6$ is a quadratic phase because $(-1)^{|x|/2}=(-1)^{\binom{|x|}2}$ on even weight. Contraction with a stabilizer bra sends stabilizer states to stabilizer states or $0$. Base $\chi(T^{\otimes3})\le3$: S0005, also found by the script.

**S0309.** Each inequality of the chain in Note 6d checks. Only external input: near-perfect packing for an arbitrary fixed $H$. Rodl 1985 is for cliques, but the general case follows from Frankl-Rodl: the auxiliary hypergraph on $E(K_n^{(k)})$ whose edges are copies of $H$ is regular of degree $\Theta(n^{v-k})$ with codegree $O(n^{v-k-1})$, since two distinct $k$-sets cover at least $k+1$ vertices. Isolated vertices of $H$ pad with $|0\rangle$. $|E(H)|=1$ is trivial. Description only (unsealed): "Lower bound by averaging" is not what the proof does; the lower bound is just that $n$ itself is in the infimum.

**S0346.** Counterexample, repeatable: $n=5$, $k=2$, $T=\{|x\rangle:|x|=2\}$, $\delta_{5,2}=\sum_{|x|=2}|x\rangle$, all $c_i=1$. Each $s_i=|x\rangle$ is primitive and in normal form with $A_i=\{x\}$, $H_i=Q_i=\emptyset$, $D=0$, $\lambda_i=0$. No proper subset spans $\delta_{5,2}$, as the amplitude at the dropped $x$ would vanish: this is "minimal" in Note 0 line 104 and S0371's Description. Depth $0<2$. No clash with (1): $r=10\ge\rho_2=3$. Same at the other four cells. S0341(1) states this decomposition, so it is also "known". The Corollary's proof compares $\rho_2$ with $\chi$, so it proves the clause only for $r=\chi$; S0371 was written to fix this same confusion in S0327. Checked and sound: the digit identity at $(\ell,B)=(1,0),(0,1),(1,1)$; level relations 0, 1, 2 with the carry $\binom{2h}2\equiv h$; the count $2a+\binom a2+b\le r(r+3)/2$; the carry lemma (Lucas, new pairs at level $t+2b+u$, $\lfloor t'/2\rfloor\ge\lfloor t/2\rfloor+b$); item 4's arithmetic; Note 8b Proposition 3's recursion. $c_i\in\mathbb Q(i)$ is implicit in $v_\pi(c_i)$. The final clause rests on S0342 ($\rho_2$ values) as listed; private pointers were not opened and not needed.

**S0349.** Counterexample 1: $(n,k)=(2,2)$, $n-k=0\le7$, $k\ge1$. $D^2_2=|11\rangle$, so $\chi=1=\lceil1/2\rceil$: equality at a cell with $k\ne1$ that is not listed; likewise every $(k,k)$. Counterexample 2: $(5,3)$. $X^{\otimes5}D^5_3=D^5_2$, so $\chi(D^5_3)=2=\lceil3/2\rceil$. Also the set $\{k\ge2,\ 5\le n-k\le7\}$ is infinite, e.g. $(20,15)$; it has fifteen members only under $k\le n-k$ ($4+5+6$). Note 6h Theorem 3 opens "Let $1\le k\le n/2$"; the card dropped it. Under that hypothesis all is proved: the six identities were rechecked at each weight, term counts $2,2,3,2,3,3$ match $L$, the cells with $n-k\le4$ are complete, and every strict cell slices to $(7,2)$ with $\chi\ge5>L\in\{3,4\}$. The extra equality cells with $k>n/2$ and $n-k\le7$ are exactly $(k,k)$, $k\ge2$, and $(5,3)$. Successor: insert $k\le n/2$ in the first clause.

**S3502.** $q_B$ is not defined in the sealed text; the route's "recall from S2320" is wrong (S2320 has no $q_B$). Reading $q_B(x)=x^TBx$ with the $\{0,1\}$ lift, as in S2323 and route 13 Section 1.1, all clauses hold. Clause 3: at $|S|=r$ the perturbation is $(-2)^r\sum_x(i^{q_B(x)}-1)$, each summand in $\varpi\mathbb Z[i]$, and in $\{0,-2\}$ for zero diagonal. $K_k(n;|z|)=F_{0,k}$ uses $e_r(z)=\binom{|z|}r$. $v_\varpi(2)=2$ gives $2k$. The script exists at `scripts/r32_13_walsh_dicke_check.py` (not run).

**S3703.** Direct: $\iota(c)=\sum c_ix_i$ for odd $c$, and affine combinations over $\mathbb F_2$ are odd sums, so the hull is $\iota(\mathrm{Odd}(\mathbb F_2^{I_A}))$. $v_1,\dots,v_p$ have disjoint non-empty supports, so $\tilde\iota$ is injective. Weight $r+(2j+1)(k-r)=k+2j(k-r)$, equal to $k$ only at $j=0$.

**S3987.** Clause 1: multiply by $\overline{\tau_{l_1}}$, use S3761, evaluate at $x_0$ with $g_T^H(x_0)=1$. The list: $\frac12(1-\omega)\eta_0$ at $\omega=1,-1,i,-i$ gives $0,\eta_0,\varpi^{-1}\eta_0,i\varpi^{-1}\eta_0$. Clause 2 second half: if $v(2\Sigma)=0$ then $\eta_0-2\Sigma$ is a difference of units, of valuation $\ge1$; if $v(2\Sigma)<0$ it has that valuation; if $v(2\Sigma)\ge1$ it is a unit. Clause 3: for $P_T^{\in R^\times}$ with non-rational $b$, clause 2 does not apply, but clause 1 suffices, since $g_T^H(x)\in\mathbb Q(i)$ and $\overline{\tau_{l_1}(x)}g_T^H(x)$ depends only on the $\hat q$ vector. Clause 5: $v(\Sigma)=-1$ exactly when $\overline{\tau_{l_1}(x)}=\pm i\eta_0$; with $\tau_{l_1}^2=\kappa_{l_1}^2(-1)^{\lambda_{l_1}}$ and $x_0\in E\cap\Omega_{T,a}^\circ$ this is the $\lambda$ constancy. $m$ here is $|I|$, not S3760's $|T|$: an overloaded symbol, no error.

## 5. Flags outside the batch

- S0342: its sealed last clause "every minimal decomposition of $D^n_k$ at these cells has a coefficient of negative $\pi$-adic valuation" fails on the same point-mass decomposition (the source is Note 8c/8f); true for optimal decompositions.
- `writeup/series/08f_filtration.tex` Corollary `cor:depth2` and its abstract carry the same "minimal" slip.
- No card seals $\rho_2(\delta_{n,2})\le n^2/8+O(n\log n)$: S0341 and S0342 have it only in Descriptions. S0346(4) needs it.
- Route 13 line 80 says $q_B$ is recalled from S2320; no such definition is in S2320's sealed text.
- S0345 line 24 uses "minimal decomposition"; not checked here.
