# Route 12: referee of route 03 (S_n action on valuation classes)

Status: DONE 2026-10-10. Referee of `03-symmetry-classes.md` and cards S1660 to S1671 in `cards-03/`. No ids from S1840 to S1859 used. One new script, `scripts/r30_12_junta_exact.py` (exact form of `r30_03_junta.py`). No box use, nothing uploaded; `r30_03_orb.py` run on the laptop only.

## Verdict table

| card | kind | verdict | status set |
|---|---|---|---|
| S1660 | lemma | Correct (index-$<n$ step re-proved elementarily, no literature needed) | refereed |
| S1661 | computation | Correct after fixes: Statement (c) overclaimed "all cells with $n\le8$" (the $(4,2)$ witness has no negative piece; the $W_n$ witnesses of S0726 were not run) | refereed |
| S1662 | question | well-posed; parked | stated, parked |
| S1663 | definition | sound | stated |
| S1664 | lemma | Correct (proof re-derived for all $m\ge3$; agrees with round 15 Prop 1 and Cor 2) | refereed |
| S1665 | lemma | Correct given the literature theorem; (b) rests on Dixon-Mortimer, which I checked only against a published quotation, and the card misquoted the exceptions ($n\le9$, not $n\le8$; the hypotheses exclude the $n=9$ one) | stays proved, `literature:` entry added |
| S1666 | theorem | Correct; sharpness re-run exactly, all float results confirmed | refereed |
| S1667 | lemma | Correct after fix: the layer clause needs $k\ge2$ (S0620) | refereed |
| S1668 | theorem | Correct after fix: $k\ge2$ in the first display; "Y-invariant" means invariant as a function | refereed |
| S1669 | computation | Correct after fix: $k\ge2$ in the consequence; re-run at $n=5,\dots,11$ | refereed |
| S1670 | proposition | Correct after fix: $k\ge2$ (S1120) | refereed |
| S1671 | reduction | Correct; assumes S1662, concludes S0622, uses right | refereed |

## 1. S1660 (equivariance, orbit bound, unique optima)

(a) $P_\pi$ is a product of SWAPs: a Clifford map, an $R$-linear isometry of $R^{2^n}$ that permutes $\mu_4$-normalised stabilizer states and keeps every coefficient. So $\pi D$ decomposes $P_\pi t=t$ with the same $b_l$, the same number of terms, the same $J_j$ and carries $P_\pi c_j$. It maps $V$, $L_V$, $L_S(V)$ to $P_\pi V$, $L_{P_\pi V}$, $L_S(P_\pi V)$, so the elementary divisors are equal and $e^{\min}(P_\pi V,t)=e^{\min}(V,t)$. Correct.

(b) A summand $b_ls_l$ determines $v(b_l)$, because the entries of $s_l$ are units. So $G_D$ maps $J_j$ to itself, $\mathrm{Stab}_{G_D}(l)$ has index at most $|J_j|$ in $G_D$, and it fixes the ray $[s_l]$. Then $|S_n\cdot[s_l]|\le|S_n:G_D|\,|J_j|$, and $|S_n:G_D|$ is the size of the orbit of $D$. Correct.

(c) Uniqueness gives $\pi D=D$ for every $\pi$, so the $S_n$-orbit of a summand has at most $\chi(t)<n$ elements, and its stabilizer $H$ has index $m<n$. **Elementary proof** that $H\supseteq A_n$ for $n\ge5$, replacing the citation of Dixon-Mortimer 5.2A. The action on the cosets of $H$ is a homomorphism $S_n\to S_m$. Its kernel $K\le H$ is normal with $|S_n:K|\le m!<n!$, so $K\ne1$, and hence $K\in\{A_n,S_n\}$. So $A_n$ fixes the summand itself (no character argument is needed), and $A_n$ is transitive on each weight class for $n\ge3$. Hence $s_l=F(|x|)$.

The four cells and their values $\chi=2,3,3,3<n$ are those of S0371. Correct.

## 2. S1661 (dictionary and witness orbits)

(a) and (b) re-run exactly (commands in Section 9). The output agrees with the card term by term: $(5,2)$ $\tfrac12E_+-\tfrac12E_-$; $(6,2)$ adds $-\delta_{1^6}$; $(6,3)$ $\tfrac12O_+-\tfrac12O_-$; $(7,3)$ adds $-\delta_{1^7}$; $(8,4)$ $\tfrac12E_++\tfrac12E_--\mathrm{GHZ}_+$. Each is unique. All coefficients $\pm\frac12$ have valuation $-2$. At $(7,2)$ there is nothing with $\le6$ terms. On $E$ and $O$, $(-1)^{\sigma_2}$ equals the script's $(-1)^{\lfloor w/2\rfloor}$, so the closed forms in (b) match.

The script tests only independent subsets, which is enough: a shortest decomposition has independent pieces.

Logic of the claim. By S1660(c) a unique optimum is symmetric, and the shortest symmetric decomposition has $\chi$ terms, so at the four cells of S0371 that symmetric decomposition is the optimum. At $(6,3)$ S0371 asserts no uniqueness, so (b) there says only that the symmetric decomposition is unique. The card's Statement is correct on this; its Description wording ("agrees with the uniqueness of S0371") is tightened.

(c) `r30_03_orb.py` re-run on the laptop for all 12 cells (log `attacks/round30-structure/logs/r30_03_orb.log`, peak 0.61 GiB). Every entry of the route's table 6.3 is reproduced:
- the orbits $1,105,840,105,420,15120,15120$;
- the top-class defects $(1,1),(1,1),(0,0),(2,2),(5,4,4,5)$ and $(5,5,5,5,5,5,3,5)$;
- the joint blocks $[6,1],[7,1],[8],[6,2],[4,3,2],[5,2,1,1,1]$, and the joint blocks of all pieces;
- the largest top-class ray orbit, $2520$.

The decomposition-orbit BFS cap of 20000 was not reached. Defects and blocks are computed at the ray level, which is the S1663 definition.

**Fix.** The Statement says "all cells with $n\le8$: a sieve pair". The $(4,2)$ witness has an empty top class, and the eighteen witnesses of S0726 include $W_n$, which route 03 did not run. The new Statement names the Dicke cells run and excepts $(4,2)$ (old and new text in Section 10).

## 3. S1663, S1664 (defect; symmetric states are 4-periodic)

S1663 is sound as a definition. Transpositions fixing a ray are closed under conjugation, so they are exactly the transpositions inside the blocks of $Y(s)$. For $|\Omega|\ge3$, invariance as a ray and as a function agree. The only possible character is the sign, and with it $s(x)=0$ whenever $x$ has two equal coordinates in $\Omega$, which every $x$ does. $\dim V_m=\min(m+1,6)$ was checked at $m\le7$. The constraints first appear at $m=6$, with $F(5)=F(1)$.

S1664(a), re-derived.
- Supports. An invariant flat has an invariant direction space. A vector other than $0,\mathbf 1$ together with its transposition images gives every $e_i+e_j$. So the directions are $0,\langle\mathbf 1\rangle,E,\mathbb F_2^m$. For direction $\langle\mathbf 1\rangle$ the base point has orbit size $\le2$, which forces weight $0$ or $m$ when $m\ge3$. This gives the six supports.
- Full support. The form $\lambda i^{\ell(x)}(-1)^{q(x)}$ is unique: $\lambda=u(0)$, $c_j$ from $u(e_j)$, $d_{jl}$ from $u(e_j+e_l)$. Invariance makes it $\lambda i^{cw}(-1)^{d\binom w2}$, which has period 4 since $\binom{w+4}2-\binom w2=4w+6$.
- Support $E$. Pull back along $y\mapsto(y,|y|\bmod2)$, a Sym$(m-1)$-equivariant affine bijection. Then $G(2j)/G(2j-1)=i^c(-1)^{d(2j-1)}=i^c(-1)^d=1$. So $(c,d)\in\{(0,0),(2,1)\}$ and $F(2j)=\lambda(-1)^{j(c+d)}$.
- Support $O$. The same with $y\mapsto(y,1+|y|\bmod2)$: $G(2j+1)/G(2j)=i^c$, so $c=0$ and $F(2j+1)=\lambda(-1)^{dj}$.
- Count: $8+2+2+4+1+1=18$, which is round 15's Proposition 1. Every symmetric state is 4-periodic on the interior and free at $w=0,m$, which is round 15's Corollary 2 ("symmetric rays see only $|x|\bmod4$" plus the two endpoints).

Round 15 had a sketch for this and brute force for $m\le8$; the route's proof is complete for every $m\ge3$. Re-run of the brute force at $m=6,7$: exactly 18 normalised symmetric stabilizer functions.

(b) Fixing the coordinates outside a block gives $0$ or a Sym$(B_j)$-invariant stabilizer state (S0373(1)). For $|B_j|\le5$, $V_{|B_j|}$ is everything. A function on the grid all of whose $j$-lines lie in $V_j$, for every $j$, lies in $\bigcap_j(\cdots\otimes V_j\otimes\cdots)=\bigotimes_jV_j$. So $\dim\le\sigma(Y)$. Round 15 computed that the stabilizer span reaches $\prod\min(a_j+1,6)$ in its Young models, which is consistent.

(c) The nonempty slices of a flat over a coordinate projection are translates of one subspace, so they all have the same size. The six sizes are $1,1,2,2^{m-1},2^{m-1},2^m$, and $2^{m-1}>2$ for $m\ge3$. This gives the dimension bounds $\ge m-1$ (global) and $\le c+1$ (local). A point with $x_\Omega=\mathbf 1$ has weight $\ge m>k$. On a cell $\{x_\Delta=a\}\cap\Lambda_k$ every piece is constant, since $|x_\Omega|=k-|a|$ is fixed there. Correct. The card's $m\ge3$ is right; the route file's $m\ge5$ is only more than needed.

## 4. S1665 (orbit versus defect) and the literature theorem

(a) $\mathrm{Sym}(\Omega(s))\le Y(s)$ fixes the ray, so the orbit has at most $n!/(n-\delta)!\le n^\delta$ elements. Correct.

(b) **The theorem.** I could not read Dixon-Mortimer itself. The statement used is the one quoted as Dixon-Mortimer Theorem **5.2A** in Baumeister, Kielak and Pierro, "On the smallest non-abelian quotient of Aut($F_n$)", Proc. LMS 118 (2019), arXiv:1705.02885, Theorem 3.8:

> Let $n\ge5$, $r\le n/2$, and $H<A_n$ of index $<\binom nr$. Then one of the following holds:
> (1) $H$ contains the subgroup $A_{n-r+1}$ fixing $r-1$ points;
> (2) $n=2m$, $|A_n:H|=\frac12\binom nm$ and $H\ge A_m\times A_m$;
> (3) $(n,|A_n:H|)\in\{(5,6),(6,6),(6,15),(7,15),(8,15),(9,120)\}$.

A search summary, not read by me at the source, says Babai's GI paper (arXiv:1512.03547) uses a version with $n\ge9$, $1\le r<n/2$, and that another paper states it for $n\ge10$ with $A_{(\Delta)}\le K\le A_{\{\Delta\}}$, $|\Delta|<r$. Both are consistent with the quotation above.

**Check of the hypotheses.** Take $H=G_{[s]}\cap A_n$. Then $|A_n:H|\le|S_n:G_{[s]}|<\binom n{c+1}$, and set $r=c+1\le n/2$.
- Case (2): it would need $\frac12\binom nm<\binom n{c+1}\le\frac12\binom n{\lfloor n/2\rfloor}$, a contradiction.
- Case (3) at $n\le8$: excluded by $n\ge9$.
- Case (3) at $(9,120)$: it needs $\binom 9{c+1}>120$, i.e. $c+1=4$. But then $\binom94=126>\frac12\binom94=63$ violates the hypothesis. (At $n=9$ the hypothesis allows only $c+1\le2$.)

So case (1) holds: $\mathrm{Alt}(\Omega)\le H$ with $|\Omega|\ge n-c\ge n/2+1\ge5.5$. $\mathrm{Alt}(\Omega)$ is perfect, so it fixes $s$ as a function, and it is transitive on the weight classes of $\Omega$. So every slice is Sym$(\Omega)$-invariant and $\delta(s)\le c$. The derivation is correct.

**Two errors in the card's Description:**
- The exceptions are six cases with $n\le9$, not $n\le8$; the lemma's binomial hypothesis is what excludes $(9,120)$.
- Baumeister, Kielak and Pierro cite the binomial theorem as **5.2A**; the card says 5.2B. I cannot settle the book's numbering.

**Status.** It stays `proved`, with a `literature:` entry in `proofs`, per the brief's instruction for a literature theorem the referee cannot verify at the source.

S1666's orbit clause and S1670's reading inherit this. Nothing else in route 03 does: S1660(c) now has the elementary proof.

## 5. S1666 (junta exclusion)

Re-derivation. Every piece has $\delta\le c$, so $m=n-d\ge n-c\ge6$, and S1664(a) gives $s=g(x_\Delta,|x_\Omega|)$ with $g(a,\cdot)\in V_m$. Averaging over $S_n$ keeps $t$ fixed and turns each piece into
$$\bar s(w)=\sum_a\frac{\binom{n-d}{w-|a|}}{\binom nw}\,g(a,w-|a|).$$
The ratio of binomials equals $w^{\underline j}(n-w)^{\underline{d-j}}/n^{\underline d}$ with $j=|a|$ (expand the factorials), a polynomial of degree $d$ in $w$.

For $w\in[c+1,n-c-1]$ and $0\le j\le d\le c$ the argument $w-j$ lies in $[1,m-1]$. There $g(a,\cdot)$ is constant on each residue class mod 4 (a class is joined by interior steps of 4). So on each class of $w$ mod 4 in the window, $\sum b_s\bar s$ is a polynomial of degree $\le c$.

Thresholds:
- $k\ge c+1$ holds by $c\le k-1$;
- $k+4(c+1)\le n-c-1$ holds iff $n\ge k+5c+5$, which also gives $k\le n-c-1$.

At the points $k,k+4,\dots,k+4(c+1)$ the target takes the values $1,0,\dots,0$. A polynomial of degree $\le c$ with these $c+1$ zeros is $0$, which contradicts the value 1 at $k$. Correct.

The corollary at $c=k-1$ needs $n\ge6k$. Its orbit clause is S1665(b) with $r=k\le n/2$, which is literature-dependent, as the card says.

The proof uses only "every piece lies in $\mathcal S_{\Delta_s}$". So it proves the stronger function-space form: $\mathbf 1_{\Lambda_k}\notin\sum_{|\Delta|\le c}\mathcal S_\Delta$.

**Sharpness: the float computation needed an exact re-run, and I did it.** `r30_03_junta.py` decides membership by numpy SVD rank on matrices of size $2^n\times$(up to $\sim1700$). Its "NOT in" answers follow from the theorem. Its "IN" answers, which are the sharpness claims, would not be safe in floating point.

Exact reduction. The span $\sum_{|\Delta|\le c}\mathcal S_\Delta$ is $S_n$-invariant. So $t$ lies in it iff $t$ lies in the span of the $S_n$-averages of the generators, which are weight functions on $\{0,\dots,n\}$; averaging maps the span into itself. `scripts/r30_12_junta_exact.py N K C` runs rational elimination on these averages.

All six route cases are reproduced exactly: $(7,2,0)$ NOT, $(11,2,1)$ IN, $(12,2,1)$ NOT, $(12,3,1)$ IN, $(13,3,1)$ NOT, $(12,2,2)$ IN. In addition, $(17,3,2)$ IN, $(18,3,2)$ NOT, $(23,4,3)$ IN, $(24,4,3)$ NOT. So $n\ge k+5c+5$ is exactly sharp for the function space at $c=1,2,3$. Whether stabilizer states alone reach the layer at $n=k+5c+4$ is open, as the route says.

## 6. S1667 (top-span exchange)

- $h=\sum_{l\notin W}b_ls_l$ has $v(b_l)\ge0$, so $h\in L_S(V)$.
- $c=t-h=\sum_Wb_ls_l$ is integral (it is the top carry $c_{e-1}$ of S0164) and lies in $V_W$, so $c\in L_{V_W}$.
- $L_{V_W}/L_S(V_W)$ is killed by $\varpi^{a_{\max}(V_W)}$, and $L_S(V_W)\subseteq L_S(V)$ because $\Sigma(V_W)\subseteq\Sigma(V)$.
- So $\varpi^at\in L_S(V)$, and S0101 gives $e^{\min}(V,t)\le a$.

The second inequality is S0103 applied to $V_W$, which is stabilizer-spanned. The layer display is S0620 with $e\le a_{\max}(V_W)$ and $D_k$ nondecreasing, and S0620 needs $k\ge2$. **Fix:** add $k\ge2$ to the Statement. No rank-attainment is used. Correct.

## 7. S1668 (jointly symmetric top class)

The pieces in $W\setminus W'_Y$ are $Y$-invariant as functions. S1664(b) puts them in a stabilizer-spanned space of dimension $\le\sigma(Y)$, so $\dim V_W\le\sigma(Y)+|W'_Y|=d$. Then S1667 and S0103 give $a_{\max}(V_W)\le d\log_2d$ ($x\log_2x$ is increasing on $x\ge1$), and S0620 with $\dim V\le M$ gives the display.

The consequence holds because $e_*(n,\cdot)$ is decreasing, $e_*(n,M)\le e^{\min}\le d\log_2d$, and $d\ge d_*$. Asymptotics: $e_*\sim\frac2{k^2}n^{1-(2+\epsilon)/k}$, so $d_*\ge e_*/\log_2e_*$. With $\sigma=6\cdot2^{|\Delta|}$, this gives the stated threshold $(1-\frac{2+\epsilon}k)\log_2n-\log_2\log_2n-C_k$. Correct.

**Fixes:** add $k\ge2$ in the Statement, and say in the Description that "$Y$-invariant" means invariant as a function. For blocks of size 2, ray invariance allows a sign; such pieces count in $W'_Y$. The joint blocks of S1661 are ray-level, but every block used in its reading has size $\ge3$.

## 8. S1669, S1670, S1671

**S1669.**
- A space of symmetric functions contains only symmetric stabilizer states, and by S1664(a) these are among the 18 rays.
- The map $V\to$ weight functions is injective and preserves integrality both ways. The same holds for the reduction to the six atoms $w=0$, $w=n$ and the four interior residues ($n\ge5$, by 4-periodicity). So $L_V/L_S(V)$ is unchanged.
- The atom tables depend only on $n\bmod4$: $i^{cn}(-1)^{d\binom n2}$, $(-1)^{\lfloor n/2\rfloor}$, and the parity at $w=n$.
- The BFS reaches every closed span, since a closed set is built from a basis one ray at a time.

Re-run at $n=5,6,7,8,9,10,11$: 511 spans every time, the identical histogram, and maximum $a_{\max}=2$ at $\mathrm{span}(\mathbf 1,(-1)^{\sigma_2})$. By hand, $(\mathbf 1+(-1)^{\sigma_2})/2=[w\equiv0,1\bmod4]$ is integral and not a stabilizer state, which gives $R/\varpi^2$. **Fix:** $k\ge2$ in the consequence. Correct.

**S1670.** S1120 gives $N\le\sum_XD_k(d_l)$. By S1664(c) with $m\ge n-c\ge3$:
- a piece with $\delta\le c$ is local, with $d_l\le c+1$, or global, with $d_l\ge n-c-1$;
- a global piece has $d_l+\frac k2v(b_l)\ge n-c-1-\frac k2e\ge a_N+\frac{3k}2$ exactly when $e\le\frac2k(n-c-1-a_N)-3$, so it is not exempt.

**Fix:** $k\ge2$ (S1120). Correct. The reading "orbit $\ge\binom n{c+1}$" uses S1665(b), the literature step.

**S1671.** Take $\epsilon>0$ with $\theta<1-\frac{2+\epsilon}k$. If $\chi(D^n_k)\le n^{2+\epsilon}$, then S1668 with $Y=\mathrm{Sym}(\Omega)$, $W'=\emptyset$ and $d=6\cdot2^{|\Delta|}\le6n^\theta$ gives $\frac2{k^2}n^{1-(2+\epsilon)/k}-O(\log n)\le e_*\le6n^\theta\log_2(6n^\theta)$, which is false for large $n$. So $\chi(D^n_k)>n^{2+\epsilon}$ for large $n$, with the same $k\ge3$. That is S0622's Statement.

The frontmatter is right: `assumes: [S1662]`, `concludes: [S0622]`, the hypothesis is not listed in `uses`, and S1662 is parked. Correct.

## 9. Commands and outputs

All commands ran from the repo root on the laptop, with exact arithmetic except the watchdog's memory reading.

- `uv run --with numpy python scripts/r30_03_sym.py check 6`, and the same with `check 7`. Output: "18 rays stabilizer; normalised symmetric stabilizer functions found=18" both times.
- `... r30_03_sym.py dec 5 2 3`, `dec 6 2 3`, `dec 6 3 2`, `dec 7 3 3`, `dec 8 4 3`. Each gives one decomposition at $r=2,3,2,3,3$: `[E+ 1/2, E- -1/2]`; `[E+ 1/2, E- -1/2, ptn -1]`; `[O+ 1/2, O- -1/2]`; `[O+ 1/2, O- -1/2, ptn -1]`; `[E+ 1/2, E- 1/2, GHZ l0 -1]`. All halves have valuation $-2$.
- `... r30_03_sym.py dec 7 2 6`. Output: 0 decompositions for every $r=1,\dots,6$.
- `... r30_03_sym.py emax N` for $N=5,\dots,11$. Each run reports 511 spans and the histogram $\{(1,0):18,(2,0):93,(2,1):8,(2,2):10,(3,0):132,(3,1):48,(3,2):72,(4,0):20,(4,1):8,(4,2):83,(5,2):18,(6,2):1\}$, with max $a_{\max}=2$ at `[full c0 d0, full c0 d1]`.
- `uv run --with numpy python -u scripts/run_capped.py --gib 4 --floor 6 scripts/r30_03_orb.py D42 D52 D62 D63 D73 D84 D72 D82 D83 D82r7 D92 D102 > attacks/round30-structure/logs/r30_03_orb.log 2>&1 &`. Exit 0, peak 0.61 GiB, all numbers as in Section 2.
- `uv run --with numpy python scripts/r30_12_junta_exact.py N K C`. Output (generators, rank, rank with the target):

| $(N,K,C)$ | generators | rank | rank + target | layer in the span? |
|---|---|---|---|---|
| $(7,2,0)$ | 6 | 6 | 7 | no |
| $(11,2,1)$ | 18 | 12 | 12 | yes |
| $(12,2,1)$ | 18 | 12 | 13 | no |
| $(12,3,1)$ | 18 | 12 | 12 | yes |
| $(13,3,1)$ | 18 | 12 | 13 | no |
| $(12,2,2)$ | 36 | 13 | 13 | yes |
| $(17,3,2)$ | 36 | 18 | 18 | yes |
| $(18,3,2)$ | 36 | 18 | 19 | no |
| $(23,4,3)$ | 60 | 24 | 24 | yes |
| $(24,4,3)$ | 60 | 24 | 25 | no |

Literature lookup: one WebSearch, then a WebFetch of arXiv 1705.02885v2 (HTML), for the statement of the Dixon-Mortimer theorem. The only query terms were the theorem's name and keywords; no project content was sent.

## 10. Card edits (all in `cards-03/`, none sealed yet)

Every edited card's History records its edit.

- **S1661 Statement (c).**
  - Old: "(c) In the witness spans of [[S0726]] and [[S0765]] the top class (...) are: all cells with $n\le8$: a sieve pair jointly symmetric on a block of size $\ge n-2$ (blocks ...); $(9,2)$, eight terms: four pieces, ...; $(10,2)$, nine terms: eight pieces, .... The $S_n$-orbits of the decompositions have $1$ (the unique optima), $105,840,105,420$ (the six- and seven-term cells at $n=7,8$), $15120$, $15120$ elements, and every top-class ray has orbit $\le2520$."
  - New: (c) is restricted to the Dicke-cell witnesses with $k\ge2$, which are named. It reads "at $(4,2)$ empty; at every other cell with $n\le8$ a sieve pair ...", and lists the orbit sizes per named cell ("$1$ element at the six cells with $\chi\le3$, and $105,840,420,105$ at the six-term $(7,2)$, six-term $(8,2)$, seven-term $(8,2)$ and six-term $(8,3)$ cells, and $15120$, $15120$ ..."). The Description gains the $(6,3)$ caveat and the fact that the $W_n$ witnesses were not run; related gains S1646 and S1647.
- **S1667 Statement.** "For $t=\mathbf 1_{\Lambda_k}$," becomes "For $t=\mathbf 1_{\Lambda_k}$ with $k\ge2$,".
- **S1668 Statement.** "Let $\mathbf 1_{\Lambda_k}=\dots$ not $Y$-invariant." becomes "Let $k\ge2$, $\mathbf 1_{\Lambda_k}=\dots$ not $Y$-invariant (as functions)." Related gains S1620.
- **S1669 Statement.** "Consequently, if every negative piece" becomes "Consequently, if $k\ge2$ and every negative piece".
- **S1670 Statement.** "Let $\mathbf 1_{\Lambda_k}=\dots$ of depth $e$," becomes "Let $k\ge2$ and $\mathbf 1_{\Lambda_k}=\dots$ of depth $e$,".
- **S1665.**
  - Description: the theorem is restated with its exact cases, and the exceptions now include $(9,120)$, with the reason it is excluded.
  - Numbering: the card now cites the theorem as 5.2A, following its source.
  - `proofs` gains the `literature:` entry; status stays proved.
- **S1660 Description.** The elementary index-$<n$ proof replaces the Dixon-Mortimer citation.
- **S1666 Evidence.** The exact re-run is added, and `proofs` gains `scripts/r30_12_junta_exact.py`.
- **S1662, S1663.** History notes only. S1662 gains S1647 in related.

Statuses: S1660, S1661, S1664, S1666, S1667, S1668, S1669, S1670, S1671 set to `refereed`, with `referees: [attacks/round30-structure/12-referee-03.md]`. S1665 stays `proved`. S1662 and S1663 stay `stated`, and S1662 stays parked.

## 11. Hand-back

**Status: DONE.** I refereed route 03's cards S1660 to S1671. None is Wrong; nine are now refereed, and five of those needed a fix first, applied before the first build.

1. **Correct as written:** S1660, S1664, S1666, S1671. For S1660(c) I replaced the literature citation with an elementary coset-action proof.
2. **Correct after fixes:**
   - S1667, S1668, S1669, S1670 lacked $k\ge2$, which S0620 and S1120 require.
   - S1668 now says that "$Y$-invariant" means invariant as a function.
   - S1661(c) overclaimed "all cells with $n\le8$": the $(4,2)$ witness has no negative piece, and the $W_n$ witnesses were not run.
3. **S1665(b) is literature-dependent and stays `proved`.** The derivation is correct, but I checked the theorem only through Baumeister-Kielak-Pierro's quotation (PLMS 2019, Thm 3.8, citing Dixon-Mortimer **5.2A**). Its six exceptions include $(n,\text{index})=(9,120)$, which the card had missed; the card's binomial hypothesis excludes that case. A `literature:` entry is added. This affects only S1666's orbit clause and S1670's reading.
4. **Computations re-run, all reproduced:**
   - the 18-ray dictionary at $m=6,7$;
   - the five unique shortest symmetric decompositions;
   - no symmetric decomposition of $D^7_2$ with $\le6$ terms;
   - `emax` at $n=5,\dots,11$ (511 spans, identical histogram, $E_0=2$);
   - `r30_03_orb.py` on all 12 cells, including the $(9,2)$ and $(10,2)$ joint blocks $[4,3,2]$ and $[5,2,1,1,1]$.
5. **Junta sharpness redone exactly.** S1666's sharpness claim used floating-point rank, so I redid it exactly with the new `scripts/r30_12_junta_exact.py` (S_n-averaged generators, rational elimination). All six float answers are confirmed. Four new cases show the threshold $n\ge k+5c+5$ is exactly sharp for the function space at $c=1,2,3$. Whether stabilizer states alone reach the layer at $n=k+5c+4$ remains open.
6. **Round 15 agreement.** S1664 proves round 15's Proposition 1 and Corollary 2 for every $m\ge3$: 18 rays, which see only $|x|\bmod4$ and the two endpoints.
7. For the coordinator: no ids used from S1840 to S1859. Note that S1646 and S1647 (route 02) overlap S1661 and S1662 in subject; they are cross-linked under related.
