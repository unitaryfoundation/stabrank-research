# Route 32: referee of route 19 (division lemma, integral rank, sign-chain atoms)

Status (2026-10-10): DONE. 8 cards refereed (2 after Statement/Description fixes); S0986(iii) exponent corrected; 4 open cards checked well posed; B3.5 refutation scoped to its "atoms free" form.

Referee of `attacks/round29-depth/19-integral-rank.md` and the proposed cards in
`attacks/round29-depth/cards-19/` (S0980 to S0991, SETTLES.md).

## Verdict table

| card | claim | verdict | status set |
|---|---|---|---|
| S0980 | atoms of a sign chain; free below the top; top criterion | Correct (Description clarified) | refereed |
| S0981 | M = 6 chain, non-free atoms, $a_{\max}=2$, then $0$ after one ladder state | Correct (rebuilt independently) | refereed |
| S0982 | $\ge2^{3s}=((M-7)/3)^3$ atoms | Correct | refereed |
| S0983 | $L_V\subseteq L_S(V')$, $\dim V'\le2M^3+(\lfloor m/2\rfloor+2)M^2\le(nM)^3$ | Correct | refereed |
| S0984 | Q linear $V'$ for sign chains | well posed (= route 11's linear B3.5, open) | stated |
| S0985 | Q division lemma | well posed | stated |
| S0986 | DL reductions, exchange rate, wDL, additive DL excluded | Correct after fixes (Statement (iii) exponent; DL defined inline; `uses`) | refereed |
| S0987 | four special cases | Correct after fixes (Description $2^K-1$; `uses`) | refereed |
| S0988 | $\chi_R(c/2)\ge\rho_2(e_2)$ | Correct (frontmatter fix) | refereed |
| S0989 | Q superlinear $e_2$ | well posed | stated |
| S0990 | exact $\rho_2=\chi_R$ of quadric products, $m=2$ | Correct after fixes (`uses`); 3 cases re-run independently, plus a box check of `2:0 4:0` | refereed |
| S0991 | Conj multiplicativity | logic checked | stated |
| SETTLES.md | History lines | Correct after rewording (S0827 line) | -- |

## Re-derivations

### S0980 atom classification

Re-derived from the definition [[S0562]]. A point $(x,k)$ with $x\in G_k$ lies in exactly one $T^k_a$ ($G_k=\bigsqcup_aT^k_a$), in exactly one translate $F^{k-1}_j+c_j$ for $k\ge1$ (translates pairwise disjoint with union $G_k$), and in some $F^k_{j'}$ iff $k<L$ and $x\in Z_k$ (the $F^k$ partition $Z_k$). No other piece is nonzero there; points with $x\notin G_k$, or on unused level codes, have zero signature. The nonzero pieces at $(x,k)$ are $u'^k_a$ ($u^0_a$ too at $k=0$), $B^{k-1}_j$ and $B^k_{j'}$. Their set fixes $(k,a,j,j')$, and the only non-constant value among them is $(-1)^{q^k_a(x)}$. Since $\epsilon_k\equiv e_j$ on $F^{k-1}_j+c_j$ (and $\equiv1$ at $k=0$), $\epsilon_k$ is constant on $E$. So $x\in Z_k\cap E$ iff $(-1)^{q(x)}=\epsilon_E$, and the atoms are exactly as stated. Level sets of the signature of a spanning family are the same as those of a basis, because each determines the other linearly. So it does not matter that the pieces may be dependent. This matches the exact-signature atoms of [[S0541]] and [[S0825]] (nonzero atoms only). Freeness below the top: $C=E\times k$ is a flat, and it is the disjoint union of $N_E$ and the flat Z-atoms. Freeness at the top: if $C\supseteq N$ is a flat that is a union of atoms, then $C\cap(E\times L)$ is a flat that is a union of atoms of the cell, so it is either $N$ or the whole cell $E\times L$. Hence $N$ is free iff $N$ or its partner $N'$ is a flat. Flatness criterion: for half-rank $r\ge1$ on a $d$-flat, the level sets have sizes $2^{d-1-r}(2^r\pm1)$ (unbalanced) or $2^{d-1}$ (balanced). $2^{d-1-r}(2^r+1)$ is never a power of $2$, and $2^{d-1-r}(2^r-1)$ is one only at $r=1$, where it is the codim-2 flat $\{\ell_1=\ell_2=1\}$. In the balanced case a flat of size $2^{d-1}$ is a hyperplane coset, whose complement is the parallel coset, so $q$ would be affine, contradicting $r\ge1$. This argument is simpler than the route's polar-form argument, which is also correct. **Correct.**

### S0981 the M = 6 chain

I rebuilt it with my own code, `scripts/r29_32_chain.py`, which imports only the ray/Smith routines of `r26_04_amax.py`. The code is a generic sign-chain builder that asserts every clause of [[S0562]]: the partitions, flatness, $\epsilon$ constant on the $F$, and disjoint translates. On top of the builder it does four things. (a) It checks the chain sum with the coefficients $c_k$ exactly, using Fractions. (b) It predicts the atoms from the chain data by Theorem 3.1 and compares them with the exact-signature atoms. (c) It tests freeness by the least atom-union flat containing $N$. (d) It builds the $V'$ of [[S0983]] with an independent Dickson reduction and ladder, asserting the ladder identity pointwise. It then measures the depth of $t$, of every atom indicator and of every piece in $L_S(V')$ by Smith comparison. Output of `uv run --with numpy python scripts/r29_32_chain.py s0981`:

```
S0981 chain (top q = x2x3+x4): n=5 M=6 chain sum sign=-1; atoms=6 predicted=6 equal=True; non-flat=2 free=[False, False]
  dim V = 6, |atoms| = 6
  V : |Sigma|=38 exps=[0, 0, 0, 0, 0, 2] a_max=2 e_min(V,t)=2
  V' (S0983): 9 states listed, dim 7, ladder states 2; bound 2M^3+(m/2+2)M^2 = 576
  V': |Sigma|=96 exps=[0, 0, 0, 0, 0, 0, 0] a_max=0; depth of t, atoms, pieces in L_S(V'): ['0']
```

Every number on the card is reproduced: target $-\mathbf 1_{Z_1\times1}$, $6$ atoms, two non-free atoms, $38$ rays, exponents $[0^5,2]$, $e^{\min}=2$, then $\dim V'=7$, $96$ rays and $a_{\max}=0$. A variant with a half-rank-$2$ top quadric ($q=x_2x_3+x_4x_5$, $n=6$, `... hr2`) behaves the same way: two non-free atoms, $a_{\max}(V)=e^{\min}=2$, and $V'$ of dimension $7$ with $a_{\max}=0$ ($41$ rays). **Correct.**

### S0982 cubic atom counts

The construction is a valid sign chain; my builder asserts every clause of the definition. Counts: level 0 has $p+1$ Z-atoms plus the flat $\{z_1=z_2=1\}$; level 1 has $p^2$ cells $\{z_1=0,y^1=v,y^2=w\}$ cut by $F^1$ into $p^3$ flats, plus one; level 2 has $p+1$ atoms. So $|\mathcal A|=p^3+2p+4$ and $M=3p+7$. `... cubic 1`: $n=7$, $M=13$, $\dim V=10$, $16$ atoms $=$ predicted, all flats. `... cubic 2`: $n=10$, $M=19$, $\dim V=16$, $76$ atoms $=$ predicted, all flats; $V'$ of [[S0983]] has dimension $76$. This matches the route's `r29_19_cubic.py` output. **Correct.**
### S0982 cubic atom counts
### S0983 main theorem

**Inclusion.** By [[S0825]], $L_V\subseteq\bigoplus_aR\mathbf 1_a$. So it is enough that each atom indicator is a $\mathbb Z$-combination of the listed states of $V'$:
- Flat atoms are themselves listed states.
- A non-Z atom below the top is $\mathbf 1_{E\times k}$ minus the flat Z-atoms of $E$ ([[S0980]]).
- For a top cell, one atom $\{q=c\}\cap E$ (nonempty) equals the ladder of [[S0822]] with all coefficients $1$; S0822 applies with $\tau=1$ on the flat $E\times L$. The other atom is $\mathbf 1_{E\times L}$ minus it.
- If $q|_E$ is constant, the cell is a single flat atom and needs no ladder.

All listed states are stabilizer states, so $V'$ is stabilizer-spanned. $V\subseteq V^{\rm at}\subseteq V'$.

**Counting.** Write $a_k=|T^k|$ and $b_k=|F^k|$, so $M=2a_0+\sum_{k<L}b_k+\sum_{k\ge1}a_k$.
- Cells: $\#\{E\}\le a_0+\sum_{k\ge1}a_kb_{k-1}\le M^2$.
- Atoms: $|\mathcal A|\le a_0(b_0+1)+\sum_{1\le k<L}a_kb_{k-1}(b_k+1)+2\sum_{\text{top}}1$. This is at most $\sum_ka_kb_{k-1}b_k+2M^2\le M^3+2M^2\le2M^3$ for $M\ge2$.
- Ladder states: at most $\sum_{\text{top }E}(r_E+1)\le(\lfloor m/2\rfloor+1)M^2$, since $r_E\le\lfloor\dim E/2\rfloor\le\lfloor m/2\rfloor$.

Summing gives $2M^3+(\lfloor m/2\rfloor+2)M^2$.

**Final inequality.** It is at most $(nM)^3$: $(n^3-2)M^3\ge(n^3-2)\cdot2M^2\ge(m/2+2)M^2$ for $n\ge2$, $m\le n$.

**Relaxed depth.** $t\in L_S(V')$ with $\dim V'\le K$ gives $e^{(K)}(t)=0$. The condition $K\ge\chi(t)$ of [[S0741]] holds because $\chi(t)\le\dim V'$. This is [[S0828]] on sign-chain spans with exponent $0$ and $C=3$.

**Instance checks.** The script builds this $V'$ literally, with its own ladder. On the S0981 chain, the half-rank-2 variant and the S0982 chains at $s=1,2$, every atom, every piece and $t$ lie in $L_S(V')$ at exponent $0$; the dimensions are $7,7,16,76$.

**Remark on S0983's Evidence line.** It says "$a_{\max}(V')=0$ at $\dim V'=M+1$" for S0981. That $V'$ is $V$ plus one state, not the full theorem $V'$. The theorem's $V'$ has the same span there: $9$ listed states, dimension $7$. Consistent.

**Verdict: Correct.**
### S0984, S0985 questions

Both are well posed. S0984 is exactly the quantitative Conjecture B3.5 of route 11 (`11-enlargement.md` Computed B3.4: $\dim V'\le CM(n/2+1)$), and it is not refuted. In S0981 the dimension is $M+1$, and in S0982 the atom closure is cubic, but a smaller $V'$ is not excluded. S0985's equivalence claim in the Description holds without the shift $P\mapsto P+1$. ($\Rightarrow$) Take $f=\varpi t$, an $R$-combination of a lattice-maximal basis ([[S0101]]). ($\Leftarrow$) Take $V=\mathrm{span}(s_l)$; then $t=f/\varpi$ has $e^{\min}(V,t)\le1$. **Both stay `stated`, with the referee pointer added.**

### S0986 division lemma

(i) $R/\varpi=\mathbb F_2$, so $r_l=\alpha_l+\varpi\beta_l$ with $\alpha_l\in\{0,1\}$. Then $\varpi\mid h=\sum_{\alpha_l=1}s_l$, and $f/\varpi=h/\varpi+\sum\beta_ls_l$, at a cost of $(P+1)K$. Correct.

(ii) $\varpi^et\in L_S(V)$ is an $R$-combination of $\le M$ states ([[S0101]]). Iterating DL gives $\chi_R(\varpi^{e-j}t)\le P^jM$. The translation through [[S0821]](i) needs $K\ge\chi(t)$, which holds. Correct.

(iii) **Wrong as stated; fixed.** Iterating $K_j=(nK_{j-1})^C$ from $K_0=M$ gives $K_j\le(nM)^{a_j}$ with $a_j=Ca_{j-1}+C$, $a_0=1$. So $a_e=C^e+C+C^2+\cdots+C^e\le(e+1)C^e$. Already $K_2=n^C(nM)^{C^2}>(nM)^{C^2}$, and at $C=1$ the true exponent is $e+1$, not $1$. Since $K_2$ is the bound the iteration actually produces, the claimed exponent $C^e$ is unproved, not merely loose. The correct bound $(nM)^{(e+1)C^e}$ is still polynomial for $e=O(1)$, so no consequence changes.

(iv) $\varpi^{2m}$ is a unit times $2^m$, and $2^m\mathbf 1_{\prod Q_j}=\prod_j(1\pm(-1)^{q_j})$ is a sum of $2^m$ states. Dividing additively $2m$ times gives at most $2^m+2mQ(n)$, which is below $(cr)^m$ at $m=r=\sqrt{n/2}$ for large $n$. Dividing multiplicatively gives $(cr)^m\le P^{2m}2^m$, i.e. $P^2\ge cr/2$. Correct.

The Description's "on these vectors DL holds with $P\le(r+3)/2$" is imprecise: DL quantifies over representations, not vectors. What the ladder tower shows is upper bounds: each odd division costs a factor $\le(r+1)/2$ and each even one a factor $1$. I reworded it.

Frontmatter: `uses` listed the open question S0985, which would make this unconditional theorem show as conditional. I moved DL's definition into the Statement and put S0985 under `related`.

**Verdict: Correct after fixes** (Statement edited before first build; old and new text in Frontmatter hygiene).

### S0987 special cases

(a) $(1-\zeta)/\varpi$ for $\zeta=1,i,-1,-i$ is $0,-i,1-i,1$; checked. A ratio of Clifford phases is $\kappa i^\lambda(-1)^q$ with $\lambda$ affine $0/1$-valued (using $i^{-\ell}=i^\ell(-1)^\ell$). So each $\{\omega=\zeta\}$ is a quadric level set on the flat $A\cap\{\lambda=a\}$, and the ladder ([[S0822]], with phase $\tau$) gives $\le\lfloor\dim A/2\rfloor+1$ states each. Correct.

(b) Split into cells and pair inside each cell: $\iota/2$ pairs. Correct.

(c) Pointwise check: if $x$ lies in $A_{l_1},\dots,A_{l_c}$ ($l_1<\dots<l_c$, $c$ even), then $S_{>l_i}(x)\equiv c-i$, which is odd for exactly $c/2$ indices. Affine traces make $S_{>l}|_{A_l}$ affine. Also $h/\varpi=(2/\varpi)(c/2)=-i\varpi(c/2)$. Correct.

(d) Generating function: $\sum_{k\ge0}\binom ck(-2)^k=(-1)^c$, so $\sum_{k\ge2}(-2)^{k-2}\binom ck=((-1)^c-1+2c)/4=\lfloor c/2\rfloor$ for every $c\ge0$. The terms with $k>c$ vanish, so truncating at $\mu\ge\max c$ is exact. Also $\binom{c(x)}k=\sum_{|T|=k}\mathbf 1_{A_T}(x)$ is a $\mathbb Z$-combination of intersections, which are flats. Checked numerically for $c\le40$ (`scripts/r29_32_e2.py`). Correct.

Description example: a refinement needs at least $2^K-1$ cells, one per point of $\bigcup_lA_l=\{x_{1..K}\ne0\}$, not $2^K$. Fixed. `uses` S0985 was moved to `related`, since the Statement does not need the question.

**Verdict: Correct after fixes** (Description and frontmatter only).
### S0988, S0989 e_2 shadow

S0988:
- $c/2$ is integer-valued.
- $R\cap\mathbb Q=\mathbb Z_{(2)}$ and $\varpi R\cap\mathbb Z_{(2)}=2\mathbb Z_{(2)}$, so $(c/2)\bmod\varpi$ is $(c/2)\bmod2$, i.e. bit $1$ of $c$.
- By Lucas, bit $1$ of $c$ is $\binom c2\bmod2=e_2$.

[[S0821]](ii) gives $\chi_R(c/2)\ge\rho_2(e_2)$, and (iii), applied to the integral vector $c/2$, gives $\chi_R(\varpi c/2)\ge\frac12\rho_2(e_2)$. Since $h/\varpi=-i\varpi(c/2)$, this bounds $\chi_R(h/\varpi)$. Finally $\rho_2(e_2)\le\binom K2$.

The two-ladder remark, that $e_2$ is a cubic, was checked by `uv run --with numpy python scripts/r29_32_e2.py 10 1`. Over $n=4..7$, using a standard ladder and a ladder in randomly changed coordinates, $e_2$ of each single ladder has ANF degree $4$, and $e_2$ of the union has degree $\le3$. S0985 was moved from `uses` to `related`. **Correct after fixes** (frontmatter only).

S0989 is well posed. A yes gives $\chi_R(h/\varpi)\ge\frac12K^{1+\delta}>P(n)K$ once $K^\delta>2P(n)$, which holds when $K=n^{\omega(1)}$; that refutes DL($P$) for every polynomial $P$. It cannot refute wDL, since $\rho_2(e_2)\le K^2$. **Stays `stated`.**

### S0990 quadric products

**"Hence $\chi_R$" is justified, with equality.** By [[S0821]](ii), $\rho_2\le\chi_R$. For a block, $\chi_R\le$ the ladder cost: $r+1$, or $r$ for $\{q=1\}$ with no affine part ([[S0822]], last ladder flat empty). That cost equals the computed $\rho_2$ of the block. For a product, [[S0821]](iv) gives $\rho_2(u\otimes v)\le\chi_R(u\otimes v)\le\chi_R(u)\chi_R(v)=\rho_2(u)\rho_2(v)$, and the computation gives $\rho_2(u\otimes v)=\rho_2(u)\rho_2(v)$. So all four quantities are equal.

**Restriction (Corollary 2.5).** Restrict `4:0 4:0` to $x_2=x_3=0$ in one block, and `2:0 6:0` to $x_4=x_5=0$; both give `2:0 4:0`. Upper bounds: $3\cdot3$ and $2\cdot4$.

**Completeness of route 19's methods** (scripts read in full):
- *Plain SAT* (`r29_08_f2rank.py` encoder). RREF with zero rows last and $b=0$ on zero rows gives a unique encoding of each nonempty flat, and strict lex order makes the $r$ flats distinct. So UNSAT means "no $r$ distinct flats", and "$\rho_2>r$" needs UNSAT at every $r'\le r$, as the route says. Only $r=5$ (for `2:0 4:0`, `2:0 2:0 2:0`) and $r=3$ appear in `logs/r29_19_batch.log`. The lower $r$ come from unlogged runs, the cubes (RMIN $=1$) and the MITM.
- *Cubes.* Some flat contains $x_0$, because $x_0$ is covered an odd number of times. Every flat has some codimension, and the profile is sorted. Strict lex order is applied only within equal codimensions, among flats $1..r-1$. Complete.
- *MITM.* $S_2$ contains $\{0\}$ and the single flats. The orbit representative $\min_p(F\circ p)$, over the full list of affine maps $p$ fixing $g$, is $F\circ p^*$ for some $p^*$ fixing $g$, which is all completeness needs (group closure is not needed). The hash table is a filter with no false negatives, followed by an exact searchsorted. Complete. The box logs (`ssh stabrank-r28 cat ~/stabrank-research/logs/r29_19_mitm_{a,b}.log`) show $\rho_2\le5$ False for `2:0 4:0` (132 reps, $|H|=4320$, $|S_2|=290112400$) and for `2:0 2:0 2:0` (612 reps, $|H|=216$).
- `r29_19_cubes_triple.log`: $r=6$, 3233 UNSAT cubes and 1 TIMEOUT, as stated.

**Independent re-run: anchored exhaustive search** (`scripts/r29_32_rho.py`, my own code). This is neither SAT nor route 19's MITM. Take $x=\min\mathrm{supp}\,g$, branch over the flats $x+U$ for every subspace $U$, recurse on the remainder, and at the last level test membership in $\{0\}\cup$ flats. It is complete because $x$ is covered an odd number of times. Upper bounds come from the tensor product of ladder flats, verified pointwise.

| target | $n$ | flats | result | witness |
|---|---|---|---|---|
| `2:0 2:0` | 4 | 307 | $\rho_2\le3$ False, $\le4$ True | **4** |
| `3:0 3:0` | 6 | 26387 | $\le3$ False | 4 → **4** |
| `2:0 4:1` | 6 | 26387 | $\le3$ False | 4 → **4** |
| `6:0` | 6 | | $\le3$ False | 4 → **4** |
| `6:1` | 6 | | $\le2$ False, $\le3$ True | **3** |
| `4:0`, `4:1`, `3:0` | 4,4,3 | | exact $3,2,2$ | |

Commands: `uv run --with numpy python scripts/r29_32_rho.py 4 2:0 2:0`, then `... 3 3:0 3:0`, `... 3 2:0 4:1`, `... 3 6:0`, `... 3 6:1`, `... 3 4:0`, `... 3 4:1`, `... 3 3:0`. Each takes under 30 s.

**Box: a second independent method for `2:0 4:0`** (`scripts/r29_32_box.py`). Anchor at $0$, branch over subspaces up to the $144$ linear automorphisms of the blocks (a subgroup of route 19's $H$), then test $(g+U+S_2)\cap S_2$. Run with `ssh stabrank-r28 'cd ~/stabrank-research && nohup python3 -u scripts/r29_32_box.py 5 7 2:0 4:0 > logs/r29_32_box_a.log 2>&1 < /dev/null &'`. Sanity check on the laptop (`uv run --with numpy python scripts/r29_32_box.py 4 1 2:0 2:0`): $\le3$ False, $\le4$ True. Box result (`logs/r29_32_box_a.log`): `|group|=144 reps=128 |S2|=290112400`; $\rho_2\le3$ False (79 s), $\le4$ False (80 s), $\le5$ False (1061 s). So $\rho_2(\text{`2:0 4:0`})=6$ is confirmed by a third method, with the witness from the product of ladders ($3\cdot2$ flats).

**Verdict: Correct after fixes** (frontmatter: S0834 moved from `uses` to `related`, so the computed card does not show as conditional on an open question).

### S0991 conjecture and logic

The Conjecture implies S0834 with $c=1$: $\chi_R\ge\rho_2=\prod\rho_2(\mathbf 1_{Q_j})\ge r^m$, using $\rho_2\ge r$ from [[S0822]]'s restriction argument.

It also implies that S0832 is false. Take $m=r=\sqrt{n/2}$ level-$0$ blocks. Then $\chi\le2^m$, since $\mathbf 1_{q=0}=\frac12(1+(-1)^q)$, while $\chi_R\ge r^m=2^{\frac12\sqrt{n/2}\log_2(n/2)}$, and $(n\chi)^C\le2^{C(\log_2n+\sqrt{n/2})}$ is eventually smaller.

S0828 survives in the sense that it is *not refuted*. The product vector has presented depth $2m\le2\log_2(2^m)$ in the span of its $2^m$ states, which S0828 allows. Whether S0828 holds on *every* span containing it, including rank-attaining ones, is not decided; [[S0834]]'s Description already says so. So "untouched" means "not contradicted", which is correct. The Description's degree-argument remark is a heuristic, which is fine for a conjecture card. **Stays `stated`, pointer added.**

### SETTLES.md and S0827

Route 11 stated B3.5 in two forms:
- **Linear form.** Computed B3.4 of `11-enlargement.md`: "$L_V\subseteq L_S(V')$ with $\dim V'\le CM(n/2+1)$".
- **"Atoms are free" form.** Hand-back "Next (a)": "sign-chain atoms are free".

Route 19 refutes only the second form, together with the "$|\mathcal A|\le2M$" extrapolation. The linear form is S0984 and stays open: S0981 even satisfies it with $\dim V'=M+1$. So "B3.5 is refuted as stated" must name the form; I reworded SETTLES.md, S0980 and S0981.

S0827's Statement is a finite computation on named instances. It survives unchanged, and it is consistent with S0980: in those instances every top cell must have an affine or unbalanced half-rank-1 quadric. Its Description says "the general one-strand statement is open (route file Conjecture B3.5)", so it needs a History line, not a status change. The suggested lines for S0834, S0832 and S0828 are accurate.

## Commands and outputs

The laptop commands run from the repo root, each under 30 s. Outputs are quoted in the sections above.
- `uv run --with numpy python scripts/r29_32_chain.py s0981`, then `... hr2`, `... cubic 1`, `... cubic 2` (S0980 to S0983).
- `uv run --with numpy python scripts/r29_32_rho.py 4 2:0 2:0`, then `... 3 3:0 3:0`, `... 3 2:0 4:1`, `... 3 6:0`, `... 3 6:1`, `... 3 4:0`, `... 3 4:1`, `... 3 3:0` (S0990).
- `uv run --with numpy python scripts/r29_32_e2.py 10 1` (S0987(d), S0988 remark).
- `uv run --with numpy python scripts/r29_32_box.py 4 1 2:0 2:0` (sanity check of the box method).

Box: `rsync -a scripts/r29_32_rho.py scripts/r29_32_box.py stabrank-r28:~/stabrank-research/scripts/`, then the `r29_32_box.py 5 7 2:0 4:0` job (log `~/stabrank-research/logs/r29_32_box_a.log`). I also read route 19's logs: `attacks/round29-depth/logs/r29_19_batch.log`, `r29_19_cubes_triple.log`, and the box logs `r29_19_mitm_{a,b}.log`.

## Frontmatter hygiene

- The ids S0980 to S0991 do not collide with any ledger id listed in the brief.
- Every `[[...]]` id cited is in the ledger: S0060, S0100, S0101, S0125, S0163, S0165, S0541, S0562, S0581, S0662 to S0664, S0741, S0820 to S0834.
- `priority: low` is not a ledger value (goal | high | normal | parked), so I set S0982, S0984 and S0989 to `normal`.
- Open questions were listed in `uses` of proved cards, which would make those cards show as conditional. I moved them to `related`: S0985 in S0986, S0987 and S0988, and S0834 in S0990.
- **S0986 Statement**, edited before the first build:
  - Old opening: "(i) $\mathrm{DL}(P)$ ([[S0985]]) holds iff it holds for unit coefficients $r_l=1$, up to $P\mapsto P+1$."
  - New opening: "For $P:\mathbb N\to\mathbb R_{\ge1}$ let $\mathrm{DL}(P)$ be the statement (as in [[S0985]]): for all $n$, $K$, $r_l\in R$ and stabilizer states $s_l$ on $n$ qubits, if $f=\sum_{l\le K}r_ls_l\in\varpi R^{2^n}$ then $\chi_R(f/\varpi)\le P(n)K$; and $\mathrm{wDL}(C)$ the same with the bound $(nK)^C$. (i) $\mathrm{DL}(P)$ holds iff ..."
  - Old (iii): "Under $\mathrm{wDL}(C)$ instead, $\chi_R(t)\le(nM)^{C^{e}}$."
  - New (iii): "... $\chi_R(t)\le(nM)^{(e+1)C^{e}}$."
  - (ii) and (iv) are unchanged.
- Referee pointers were added to all twelve cards. Status was set to `refereed` on the eight proved or computed cards (S0980 to S0983, S0986 to S0988, S0990); the questions and the conjecture stay `stated`.
- I edited no ledger card. S0827 gets a History line through SETTLES.md (coordinator).

## Hand-back

**Status: DONE.** I refereed route 19's twelve cards and SETTLES.md. I made no ledger edits and ran no git or build.py. I edited only route 19's unbuilt cards.

1. **Sign chains (S0980 to S0983): Correct.**
   - S0980: re-derived the atom list and the top-cell criterion from S0562.
   - S0981: rebuilt independently (`scripts/r29_32_chain.py`); every number reproduced ($38$ rays, exps $[0^5,2]$, $e^{\min}=2$; $V'$ of dimension $7$ with $96$ rays and $a_{\max}=0$). A half-rank-2 variant behaves the same.
   - S0982: atom counts $16$ and $76$ at $s=1,2$.
   - S0983: re-derived the counting $|\mathcal A|\le M^3+2M^2$. The theorem's $V'$ was built literally and verified on four chains.
2. **B3.5 and S0827.** Route 11 stated B3.5 in two forms. Route 19 refutes the "atoms are free" form (route 11's hand-back). The linear-dimension form (route 11's B3.4) is S0984 and stays open. I reworded S0980, S0981 and SETTLES.md to say which form is refuted. S0827's Statement, a finite computation, survives; it needs only a History line, now in SETTLES.md.
3. **Division lemma (S0985 to S0989).**
   - S0986(iii) was wrong as stated. The iteration gives $(nM)^{(e+1)C^e}$, not $(nM)^{C^e}$; already $K_2=n^C(nM)^{C^2}$. Fixed in the Statement before the first build. DL is now defined inline so that S0985 leaves `uses`.
   - (i), (ii) and (iv) are correct.
   - S0987: all four cases are correct. The Newton identity holds for all $c$, via $\sum_k\binom ck(-2)^k=(-1)^c$. The "$2^K$ cells" in the Description became "$\ge2^K-1$".
   - S0988 is correct. Its two-ladder cubic remark was confirmed numerically.
   - S0985 and S0989 are well posed.
4. **S0990: Correct.** "Hence $\chi_R$" holds with equality: $\rho_2\le\chi_R\le$ product of ladder costs $=\rho_2$. The completeness arguments of the plain SAT, cube and MITM methods were checked against the code. I re-ran three cases with my own anchored exhaustive search (`scripts/r29_32_rho.py`): `2:0 2:0` $=4$, and `3:0 3:0`, `2:0 4:1` $>3$ (witness $4$). The blocks `6:0`, `6:1`, `4:0`, `4:1`, `3:0` were also re-run. A box check, by a further independent method, confirmed $\rho_2(\text{`2:0 4:0`})>5$: anchored search with a linear-automorphism orbit split, $128$ reps, all False in 1061 s. So the value $6$ there is confirmed.
5. **S0991.** The logic holds: it implies S0834 ($c=1$) and refutes S0832. "S0828 untouched" means "not contradicted", which is correct.
6. **Hygiene.**
   - `priority: low` changed to `normal` on S0982, S0984, S0989.
   - Open questions moved from `uses` to `related`: S0985 on S0986, S0987, S0988; S0834 on S0990.
   - `refereed` on S0980 to S0983, S0986 to S0988, S0990. The questions and the conjecture stay `stated`, with the referee pointer.
   - Ids S1240 to S1259 unused.
