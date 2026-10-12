# Round 30 route 20: independent referee of route 16 (layer multiplicity)

Status: DONE (2026-10-10). All nine cards refereed; fixes made in `cards-16/`; verdict table Section 9, hand-back Section 10. Laptop only, no box use.

## 0. Sources read

Brief (wave 2 row 16), route file `16-layer-multiplicity.md` in full, cards S1920 to S1928, context cards S1722, S1723, S1724, S0821, S0820, S0060, S0620, S1620, S0442, S0144, S0100, S0041, S0622, S0623 (others as cited below), `scripts/r30_16_mu.py` and logs.

## 1. S1920 (2-adic step, multiplicity <= 2 gives valuations >= -2)

**Re-derivation.** $R=\mathbb Z[i]_{(\varpi)}$, entries of $s_l$ are units. (i) $t_W=t-\sum_{l\notin W}b_ls_l\in R^{2^n}$ since non-deep $b_l\in R$. (ii) Let $x\in\bigcup_CA_l$; by hypothesis exactly two deep pieces $l,l'$ contain $x$, both in $C$, so $t_W(x)=b_l\tau_l(x)+b_{l'}\tau_{l'}(x)$; if $v(b_l)\ne v(b_{l'})$ then $v(t_W(x))=\min<0$, impossible. So meeting pieces of $C$ have equal valuation, constant $-e$ on each component $C'$ of the cover graph of $C$; and the two deep pieces through a point of $\bigcup_{C'}A_l$ meet there, so both lie in $C'$. (iii) Suppose $e\ge3$, $u_l=\varpi^eb_l\in R^*$. $(R/\varpi^3)^*$ has $8-4=4$ elements and $\mu_4$ represents it ($v(1-i)=v(1+i)=1$, $v(2)=2$). For $x\in A_l\cap A_{l'}$, $u_l\tau_l(x)+u_{l'}\tau_{l'}(x)=\varpi^et_W(x)\equiv0\pmod{\varpi^3}$. Choosing $\omega$ along a spanning tree as in the card gives $u_l\equiv u_r\omega_l\pmod{\varpi^3}$ for all $l\in C'$ (multiplying congruences by units), hence $u_r(\omega_l\tau_l(x)+\omega_{l'}\tau_{l'}(x))\equiv0$ on every edge, not only tree edges. For $\alpha,\beta\in\mu_4$, $\alpha+\beta\in\{0\}\cup\{v=1\}\cup\{v=2\}$ (as $1+\beta/\alpha\in\{2,1\pm i,0\}$), so $\omega_l\tau_l=-\omega_{l'}\tau_{l'}$ on $A_l\cap A_{l'}$. Then $\sum_{l\in C'}\omega_ls_l$ vanishes on $\bigcup_{C'}A_l$ (two cancelling terms at each point) and off it: a nontrivial relation among deep pieces, contradicting independence. So $e\le2$. (iv) "In particular": take $C=W$; a point in exactly one deep piece would give $v(t_W(x))<0$, so every point of $\bigcup_WA_l$ is in exactly two, and the hypothesis holds. Non-deep pieces have $v\ge0$.

Only independence of the deep pieces is used; the shallow pieces are arbitrary. The ring is the localisation $R$ (not $\mathbb Z[i]$); integrality of $t$ means $t\in R^{2^n}$, as in S0100. Consistent with S0442(5) (same hypotheses: independent $W$, $\mu_W\le2$). Numerical consistency check re-run in Section 6.

**Frontmatter.** `uses: [S0001, S0041, S0100, S0144]`: S0144 is the parity step (ii) in general form; acceptable. S0442 is in `related`, correct since the proof is self-contained. Kind lemma, priority high, ASCII title, no `lean:`. **Verdict: Correct.**

## 2. S1922 (truncated inclusion-exclusion, both sides of chi_R)

**Upper bound, re-derived.** $t=\mathbf 1_{\Lambda_k}\in R^{2^n}$. The shallow part is an $R$-combination of at most $M$ states, so $t_W=\sum_{l\in W}b_ls_l$ is integral; this is all S1723(b) uses, and integrality of the target is essential (for non-integral $t$, $t_W$ need not be integral). So yes: S1723(b) counts multiplicity on the deep web only, for integral targets. $t_W$ is constant on each nonempty atom $a(T,\zeta)$ of $W$, value $\sum_{l\in T}b_l\zeta_l\in R$; it is $0$ on atoms with $T=\emptyset$. For $x$ with $T(x)=\{l\in W:x\in A_l\}$, $|T(x)|\le\mu$: $\mathbf 1_{A_{T'}}(x)=[T'\subseteq T(x)]$, so
$f_{T,\zeta}(x)=[T\subseteq T(x),\ \tau_l(x)=\zeta_l\ (l\in T)]\sum_{T\subseteq T'\subseteq T(x)}(-1)^{|T'\setminus T|}=\mathbf 1_{a(T,\zeta)}(x)$,
because every $T'\subseteq T(x)$ already has $|T'|\le\mu$, so the truncation removes nothing at $x$. Hence $g=t_W-\sum_{1\le|T|\le\mu,\zeta}t_W(a(T,\zeta))f_{T,\zeta}$ vanishes off $H_\mu$ and is $R$-valued (atom values in $R$, $f$ integer-valued): at most $|H_\mu|$ point states. The functions in the $f$'s are $\mathbf 1_{A_{T'}}\prod_{l\in T}\mathbf 1_{A_l\cap\{\tau_l=\zeta_l\}}$, $\emptyset\ne T\subseteq T'$, $|T'|\le\mu$, $A_{T'}\ne\emptyset$; each factor is a quadric level set on a flat ($\chi_R\le\lfloor n/2\rfloor+1$, S0822), products by S0821(iv), and the count per $T'$ is $\sum_{\emptyset\ne T\subseteq T'}(4(\lfloor n/2\rfloor+1))^{|T|}=(4\lfloor n/2\rfloor+5)^{|T'|}-1$, exactly S1722's (refereed) count. Number of $T'$: $\le\sum_{j=1}^\mu\binom{|W|}j\le\sum_{j=1}^\mu\binom Mj$. $\mu=0$: $\chi_R\le M+|H_0|$, correct. **Upper bound correct.**

**Lower bound, re-derived.** $\chi_R(t)\ge\rho_2(t\bmod\varpi)$ (S0821(ii)) with $t\bmod\varpi=\mathbf 1_{\Lambda_k}$ over $\mathbb F_2$, and $\rho_2(\mathbf 1_{\Lambda_k})\ge N/D_k(a_N+k)$ (S0060; its $\rho_2$ is the $\mathbb F_2$ flat rank of S0820, as both S0821's and S1724's referees recorded). Then $D_k(T)\le\binom{T+k}k\le(T+k)^k/k!$ (Vandermonde), $N\ge(n-k+1)^k/k!$, and $a_N<\log_2N+1\le k\log_2n-\log_2k!+1\le k\log_2n$ for $k\ge2$, so $a_N+2k\le k(\log_2n+2)$ and $N/D_k(a_N+k)\ge((n-k+1)/(k(\log_2n+2)))^k$. Constants correct. S0060 + S0821(ii) is the right lower bound (no depth hypothesis is available, so S0620 cannot be used; S0831 would need S0828).

**The Consequence clause is false as stated (Statement fix).** It claims: $k\ge3$, $M\le n^{2+\epsilon}$, $|H_\mu|\le L/2$ imply $\mu\ge\frac k{3+\epsilon}-o(1)$, where $L=((n-k+1)/(k(\log_2n+2)))^k$. Counterexample: $k=3$, $\epsilon=1$, the decomposition of $\mathbf 1_{\Lambda_3}$ into its $\binom n3\le n^3$ point states: no deep pieces, $H_0=\emptyset$, so $\mu=0$ is admissible, while the clause demands $\mu\ge3/4-o(1)$, i.e. $\mu\ge1$. The derivation is valid for $\mu\ge1$ ($L/2\le M+((2n+5)(M+1))^\mu\le2((2n+5)(M+1))^\mu$); at $\mu=0$ it gives only $L/2\le M$, which excludes $\mu=0$ iff $k>2+\epsilon$ (for large $n$). The route file's Cor 1.4 notices the $\mu=0$ case but does not restrict $\epsilon$. **Fix made:** "if $k\ge3$, $0<\epsilon<k-2$, $M\le n^{2+\epsilon}$ and ...". The same restriction is added in the Description reading. With it, $\mu=0$ is excluded for large $n$, and for $\mu\ge1$, $(8n^{3+\epsilon})^\mu\ge L/4$ gives $\mu\ge k/(3+\epsilon)-o(1)$.

**Frontmatter.** `uses: [S0041, S0060, S0820, S0821, S0822, S1722, S1723]` complete. **Verdict: Correct after fix** (Statement fix in the Consequence clause; the main inequality is correct as stated).

## 3. S1927 (reduction S1926 => S0622)

Take S1926's decomposition, $M=\chi(D^n_k)$ (independent pieces, so $b\in\mathbb Q(i)$ and $v_\varpi$ makes sense), and S1922 with $\mu=\mu_0\ge1$, $|H_{\mu_0}|\le L/2$. The main inequality of S1922 (not its Consequence clause, so the fix of Section 2 is irrelevant here) gives $L/2\le M+(4\lfloor n/2\rfloor+5)^{\mu_0}\sum_{j=1}^{\mu_0}\binom Mj$. Checks: $4\lfloor n/2\rfloor+5\le2n+5$; $\sum_{j=1}^{\mu}\binom Mj\le\sum_{j=1}^\mu\binom\mu jM^j=(M+1)^\mu-1$; $M\le(2n+5)(M+1)\le((2n+5)(M+1))^{\mu_0}$. So $L/4\le((2n+5)(M+1))^{\mu_0}$ and $M\ge(L/4)^{1/\mu_0}/(2n+5)-1$: the first displayed inequality, exactly. Exponent: $L^{1/\mu_0}=n^{k/\mu_0}(\log n)^{-k/\mu_0}(1-o(1))$, $k\ge3\mu_0+1$ gives $k/\mu_0-1\ge2+1/\mu_0$, and the gap $1/\mu_0-1/(2\mu_0)=1/(2\mu_0)$ absorbs the polylog and constants, so $M\ge n^{2+1/(2\mu_0)}$ for $n\ge n_0(k,\mu_0)$ (the threshold is astronomical, e.g. far beyond $10^{6}$ at $k=4$, $\mu_0=1$, but the card says "large $n$"). $k>3\mu_0\ge3$ gives $k\ge4\ge3$ as S0622 requires, $\epsilon=1/(2\mu_0)>0$. S0023 then follows by S0623 (in `uses`); listing S0023 in `concludes` with S0623 in `uses` is the convention of S1621. No independence or rank attainment is used beyond $M=\chi$.

**Frontmatter.** `assumes: [S1926]`, `concludes: [S0622, S0023]`, `uses: [S0004, S0623, S1922]`, kind theorem, priority goal. **Verdict: Correct.**

## 4. S1921 (near-dimension size, no triple points)

By S1920 (all $l$: $v(b_l)\ge-2$), the basis $B=\{s_l\}$ of $V=\mathrm{span}(s_l)$, $\dim V=M$, has $e(B,\mathbf 1_{\Lambda_k})\le2$, so $e^{\min}(V,\mathbf 1_{\Lambda_k})\le2$ (S0100). S0620: $M\,D_k(a_N-1+\lceil\frac k2(e+3)\rceil)\ge N$ at $e=e^{\min}\le2$, and $D_k$ is nondecreasing, so $M\ge N/D_k(a_N-1+\lceil5k/2\rceil)$. Clean form: S1620 at $e=2$ ($T_2+k\le a_N+\frac{7k}2-\frac12<k(\log_2n+\frac72)$), giving $((n-k+1)/(k(\log_2n+\frac72)))^k$. The "in particular": rank-attaining pieces are independent; at fixed $k\ge3$ the bound is $n^{k-o(1)}$. Correct.

**Description fix.** The reading "every cheap decomposition with independent pieces ($M\le n^{2+\epsilon}$, $k\ge3$, large $n$) has a point in at least three deep pieces" again fails for $\epsilon\ge k-2$ (point states: independent, $\mu_W=0$, $M=\binom n3\le n^3$). Fixed to "$0<\epsilon<k-2$". Statement unchanged. **Verdict: Correct** (Description fix only).

## 5. S1923 (multiplicity 1 is a tiling)

Flat bound: for $x_0+U\subseteq\Lambda_k$ and $0\ne u\in U$, $|x_0+u|=|x_0|+|u|-2|u\cap\mathrm{supp}\,x_0|$, so $|u\cap\mathrm{supp}\,x_0|=|u|/2\ge1$; restriction $U\to\mathbb F_2^{\mathrm{supp}\,x_0}$ is linear and injective, $\dim U\le k$. Correct. $k=2$: four distinct weight-2 points form a 2-flat iff they sum to $0$, i.e. the four edges have all degrees even, i.e. a 4-cycle (a triangle has 3 edges, and 4 distinct edges with even degrees on fewer than 4 vertices do not exist). Correct.

**Statement gap (fixed).** "If the $A_l$ are pairwise disjoint then each $A_l\subseteq\Lambda_k$" is false when some $b_l=0$ (a zero-coefficient piece can lie anywhere). With $b_l\ne0$: on $A_l$, $t=b_l\tau_l\ne0$, so $A_l\subseteq\Lambda_k$ and $b_l\tau_l\equiv1$; the pieces cover $\Lambda_k$, so $N=\sum|A_l|\le M2^k$, equality iff all are $k$-flats. Zero pieces only increase $M$, so the bound $M\ge N/2^k$ holds regardless, but "equality iff tiling" also needs $b_l\ne0$. **Fix made:** "with all $b_l\ne0$ and the $A_l$ pairwise disjoint". Evidence re-checked by my script (Section 6): the $\mu=1$ optima of $D^4_2$ (3), $W_5$ (15), $W_6$ (15) have every piece inside the target. **Verdict: Correct after fix.**

## 6. S1924 (computed table, recomputation)

**Re-run of route 16's script** (all under 30 s, laptop): `r30_16_mu.py pkl ... base4.pkl 4 layers`, `M_5.pkl 5 layers`, `M_6.pkl 6 layers`, `M_7.pkl 7 layers`, `M_N.pkl N all` for $N=5,6,7$, `M_6.pkl 6 S=0,1,3,4,5`, `wit`. Every number of Tables 2.1 to 2.3 reproduced: complete totals 2732, 7795, 8843 (= 19 370), witnesses 12 + 72 + 201 = 285; per level $(3,3,3)^{16}$, $(4,3,3)^{8}$, the four targets listed, $m_W=3$ on 16, 32, 64 points at $n=5,6,7$. Cosmetic bug: in `S=` mode the script sets `mode="layers"` after the match and then also prints the later single layers; numbers unaffected.

**Independent recomputation** (`scripts/r30_20_mu.py`, own code; pickles and witness files used as data only, witnesses parsed by `r29_06_layer.parse_*`/`term_vector`): own stabilizer test (affine support; $\mathbb Z_4$ Moebius transform of the phase exponent, degree $\le2$ with even quadratic part), exact Gaussian-integer identity $\sum Lc_ls_l=Lt$, rank of the pieces, $v_\varpi(a+bi)=v_2(a^2+b^2)$, $m$ and $m_W$.
- `pkl ... M_5.pkl 5 1` ($W_5$): 197 decompositions, all independent; $(e,\mu,\mu_W,\mu_L,\mu_{WL})$: $(0,1,0,1,0)^{15}$, $(0,2,0,1,0)^{100}$, $(2,2,2,2,2)^{30}$, $(2,3,2,2,2)^{52}$. Agrees.
- `pkl ... M_6.pkl 6 2` ($D^6_2$): 1 decomposition, $(2,3,2,2,2)$. `... 6 1` ($W_6$): $(0,1,0)^{15},(0,2,0)^{400},(2,2,2)^{60},(2,3,2)^{352}$. `base4.pkl 4 2` ($D^4_2$): $(0,1,0)^3,(0,2,0)^2,(2,2,2)^1$. Agree.
- `pkl ... M_6.pkl 6 0,1,3,4,5`: 15 decompositions, union of all their pieces has rank $3$ (one span, confirmed), $\mu_W=2$ in $5+4=9$, $\mu_W=3$ in $4+2=6$ with $e=3,4$ and $m_W=3$ on 32 points. Agrees.
- `wit D92 D102 D72 D82 D83 D82r7 D52 D62`: identities exact, pieces independent. $(9,2)$: $\mu_W=4$ at exactly 2 points, weights $0,2$; deep dims $4,4,5,5$; $\mu=\mu_L=5$. $(10,2)$: $\mu_W=4$ at exactly 10 points, weights $0,2,2,6^5,8^2$ (2 layer points); $\mu=4$. The others $\mu_W=2$, $\mu_{WL}=2$. **The witness claim of deep multiplicity 4 at 2 and 10 points is confirmed.**

Completeness of the lists is route 08's (S1761, S1764, S1766; referee route 13 in progress, its own lifts agree with route 08 at $n=5$ line by line and its own 4-qubit base is identical). S1924 depends on those cards but cites only "route 08". **Frontmatter fix:** S1761, S1764, S1766 added to `uses` (they are ledger ids once merged; the coordinator must merge route 08 first or keep S1924 waiting). Status `proved` for a computation; set to `refereed`. **Verdict: Correct** (frontmatter fix).

## 7. S1925 (packings, Pascal, Fourier/tensor)

Proof re-derived: copy $i$ lives in $\{x_j=0,\ j\notin V_i\}$ and represents $\mathbf 1$ on $\{|x|=k,\ \mathrm{supp}\,x\subseteq V_i\}$; these sets are disjoint (a $k$-set in two blocks is excluded), point states fill the rest; count $bM_D+N-b\binom sk$. For $|x|\ge k$, two blocks containing $\mathrm{supp}\,x$ would share a $k$-set; point states have coefficient $1$ (not deep), so $m_W(x)\le\mu_W(D)$ and $m(x)\le\max(\mu(D),1)=\mu(D)$. Low-weight formula immediate. $D^5_2=\frac12(\mathbf 1_E-(-1)^{e_2}\mathbf 1_E)$ checked by hand ($|x|=0,2,4$: $0,1,0$). With a $2$-$(n,5,1)$ design no point states occur, $M=2\binom n2/10=\binom n2/5$, $m_W(0)=M$, $m_W(e_j)=0$ (odd), $m_W\le2$ elsewhere.
**Computed:** `scripts/r30_20_pack.py` builds $PG(2,4)$ over $GF(4)$, checks it is a $2$-$(21,5,1)$ design, sums the 42 pieces exactly: identity holds, all 210 layer points hit, $m_W(0)=42$, $\max_{x\ne0}m_W=2$ (on 315 points). Existence for infinitely many $n$: Hanani, $S(2,5,n)$ exists for all $n\equiv1,5\pmod{20}$. The Description items (Pascal, Fourier, tensor, the $k=3,4$ cells) are not in the Statement; spot-checked as plausible, not refereed. **Verdict: Correct.**

## 8. S1926 (conjecture) and S1928 (question)

**S1926.** Well-posed: "deep" is relative to a decomposition, and the conjecture quantifies existentially over decompositions with $M=\chi(D^n_k)$, so the basis dependence (S1924(3)) is handled honestly and the Description says so. At $M=\chi$ the pieces are independent and $b_l\in\mathbb Q(i)$, so $v_\varpi(b_l)$ is defined; I added this parenthetically to the Statement (allowed, unbuilt). Title made accurate (exceptional set $L/2$, $L$ the shadow bound, instead of "$(n/\log n)^k/2$"). Description: the S1142 gadget multiplicity $\le3$ is route 16's Sketch; marked "(Sketch)". Status stays stated. **Verdict: Correct after fix (wording).**

**S1928.** (a) left $\epsilon$ unquantified, and for $\epsilon\ge k-2$ the answer is trivially no (point states, no deep pieces). Fixed to "Fix $k\ge3$ and $0<\epsilon<k-2$". (b) "the maximal number of deep pieces through a point outside a set of $X$ points" was ambiguous; now "the least $\mu$ such that all but at most $X$ points lie in at most $\mu$ deep pieces", minimised over bases. Description: "implied vacuously by S0622" holds only for $\epsilon$ below S0622's exponent; reworded. **Verdict: Correct after fix (wording).**

## 9. Verdict table

| card | kind | verdict | change made in `cards-16/` | status now |
|---|---|---|---|---|
| S1920 | lemma | Correct | none | refereed |
| S1921 | theorem | Correct | Description: cheap reading needs $0<\epsilon<k-2$ | refereed |
| S1922 | theorem | Correct after fix | **Statement**: Consequence clause assumes $0<\epsilon<k-2$ (else false at $\mu=0$) | refereed |
| S1923 | proposition | Correct after fix | **Statement**: "all $b_l\ne0$" added | refereed |
| S1924 | computation | Correct | `uses` += S1761, S1764, S1766 | refereed |
| S1925 | proposition | Correct | none | refereed |
| S1926 | conjecture | Correct after fix | Statement parenthesis ($b_l\in\mathbb Q(i)$), exact title, Sketch label | stated |
| S1927 | theorem (reduction) | Correct | none | refereed |
| S1928 | question | Correct after fix | (a) quantifies $\epsilon$, (b) defines $\mu^{\min}_W$ unambiguously | stated |

## 10. Hand-back

**Done.** Independent referee of route 16. Cards edited in place (unbuilt, so the Statement fixes are allowed). Scripts: `scripts/r30_20_mu.py` (own multiplicity and identity check) and `scripts/r30_20_pack.py` (PG(2,4) packing).

- **S1920 Correct.** The 2-adic step was re-derived in full. $\mu_4$ represents $(R/\varpi^3)^*$, the spanning-tree units hold on every edge, and two fourth roots summing to $0$ mod $\varpi^3$ cancel exactly. Only independence of the deep pieces is used, and the re-proof is self-contained. S0442 correctly sits in `related`.
- **S1922 Correct after a Statement fix.**
  - The main inequality is right: the truncated inclusion-exclusion off $H_\mu$, the S1722 count, and the lower bound S0821(ii) + S0060 with $a_N+2k\le k(\log_2n+2)$.
  - S1723(b) does count the deep web only, and only for integral targets.
  - The Consequence clause was false: for $\epsilon\ge k-2$ the point-state decomposition ($\mu=0$) refutes it. It now assumes $0<\epsilon<k-2$.
- **S1927 Correct.** Every constant re-derived. The exponent margin $1/(2\mu_0)$ absorbs the polylog; $k\ge4$ as S0622 needs. It uses only the main inequality of S1922, so the fix does not touch it.
- **S1921 Correct** (Description fix only).
- **S1923 Correct after a Statement fix** (nonzero coefficients). The flat-dimension bound $\le k$ and the $C_4$ description were re-proved.
- **S1924 Correct.** All of route 16's commands were re-run with identical output. My own code independently recomputed $W_5$, $W_6$, $D^6_2$, $D^4_2$, the 15-basis span (rank of the union is $3$) and eight witnesses. Deep multiplicity $4$ at exactly $2$ resp. $10$ points at $(9,2)$, $(10,2)$ is confirmed. `uses` now includes route 08's S1761, S1764, S1766.
- **S1925 Correct.** The $K_5$ packing on $PG(2,4)$ was computed exactly: $M=42$, $m_W(0)=42$, $\max_{x\ne0}m_W=2$.
- **S1926, S1928:** well-posed after wording fixes. Basis dependence is handled by quantifying over decompositions.
- **Same flaw outside cards-16 (not edited, other routes' files):** route 16's Cor 1.4 has the $\epsilon<k-2$ gap. S1724's corollary is fine because full multiplicity is always $\ge1$. Cosmetic bug in `r30_16_mu.py` `S=` mode: it prints the later layers too; numbers unaffected.
