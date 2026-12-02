# Lean route to $c_T>0$: report on `jackryan225/exponential-stabilizer-rank`

Status: complete (reading only)

Date: 2026-12-02. Scope: reading of public sources only. Nothing was built or run. No file under `ledger/` was edited.

**Summary.** The Lean statements match the ledger's $\chi$ and $T$ exactly. The route assumes planar prices (S41562, packaged more strongly, used at one five-point configuration), proves in Lean the one-party extension and midpoint uniqueness it needs from OpenAI's vendored library, and replaces the Bravyi–Fattal–Gottesman normal form by an elementary subspace count that I checked on paper. No explicit exponent. Builds are logged as passing with standard axioms only; none was reproduced. The hypothesis is strong: with the checked part it contradicts Strassen's asymptotic rank conjecture.

## Q1. The main Lean theorem and its definitions

Sources: `Challenge/Statement.lean` (six statements, all with body `sorry`; this file is the statement sheet, it imports only `StabilizerRank.Def` and Mathlib), `StabilizerRank/Final.lean` (the same six statements with proofs), `StabilizerRank/Def.lean`, `FIDELITY.md`.

**Vectors.** A finite type `Q` labels the qubits. A vector is a plain function `(Q → ZMod 2) → ℂ`, that is, $\psi:\mathbb F_2^Q\to\mathbb C$. No norm, no inner product and no normalisation appear in any statement.

**Tensor power.** Not a named operator. $\psi^{\otimes n}$ is written out as the function $b\mapsto\prod_{i<n}\psi(b(i,\cdot))$ on bit strings indexed by `Fin n × Q`. This is the usual tensor power in the computational basis.

**Main theorem** (`stabilizer_rank_exponential` in `Final.lean`, paraphrased): given `plane : MatrixSpectralPlane.{0}`, for every finite `Q` and every $\psi:\mathbb F_2^Q\to\mathbb C$ with `¬ IsStabilizer Complex.I ψ`, there is a real $c>0$ such that for all $n,J\in\mathbb N$ and all families $s_1,\dots,s_J$ of stabilizer vectors on `Fin n × Q`, if $\psi^{\otimes n}=\sum_{j\le J}s_j$ pointwise then $2^{cn}\le J$. The key line of the conclusion is

`(∀ b, ∏ i, ψ (fun q => b (i, q)) = ∑ j, s j b) → (2 : ℝ) ^ (c * n) ≤ J`.

So: one $c$ depending on $\psi$ only, valid for every $n\ge0$ (not "infinitely many $n$", not "large $n$"), over $\mathbb C$, for exact decompositions.

**Other statements in the same file.**
- `t_state`: the same conclusion for the function $b\mapsto e^{i\pi|b|/4}$ on $\mathbb F_2^n$, which is $(|0\rangle+e^{i\pi/4}|1\rangle)^{\otimes n}$, that is $2^{n/2}\,T^{\otimes n}$ in the notation of S0001. Scalars do not change rank, so this is the statement of S41570.
- `t_state_field`: the same over any field $F$ with $2\ne0$ and an element $\omega$ with $\omega^4=-1$, with $\omega^2$ in the role of $i$.
- `tensor_power`: powers of a stabilizer vector are stabilizer vectors (no hypothesis).
- `standard_form`: `IsStabilizer Complex.I ψ` holds iff $\psi(b)=a\cdot[b\in A]\cdot i^{\sum_kl_kb_k}(-1)^{\sum_{k,m}q_{km}b_kb_m}$ for some $a\in\mathbb C$, affine subspace $A\subseteq\mathbb F_2^Q$, and natural-number arrays $l,q$ (no hypothesis).
- `stabilizer_rank_exponential_standard`: the main theorem restated with the standard form written out in the statement, so that it mentions no definition of the repository.

**Stabilizer vectors** (`StabilizerRank/Def.lean`, imports Mathlib only). `IsStabilizer i ψ` is an inductive predicate over a field $F$ with a chosen element $i$, with four constructors:
- `zeros c`: the vector $c\,|0\cdots0\rangle$ for any $c\in F$, including $c=0$;
- `hadamard k`: apply the unnormalised Hadamard $\begin{pmatrix}1&1\\1&-1\end{pmatrix}$ at qubit $k$;
- `phase k`: multiply by $i^{b_k}$, that is $S=\mathrm{diag}(1,i)$ at qubit $k$;
- `cnot k l` ($k\ne l$): CNOT with control $k$, target $l$.

So a stabilizer vector is any complex multiple (zero included) of $C|0^n\rangle$ with $C$ a word in $H,S,\mathrm{CNOT}$. This is the Clifford-orbit definition of the Description of S0001, closed under all complex scalars. Pauli $X,Z$ are words in $H,S$ ($Z=S^2$, $X=HZH$), so nothing is missing. The theorem `standard_form` (proved, no hypothesis) identifies the class with the functions $a\,[b\in A]\,i^{\ell(b)}(-1)^{q(b)}$, which is the second description in S0001.

**Stabilizer rank.** Not a named function. The theorems quantify over all $J$ and all $J$-tuples of stabilizer vectors summing to the target. Because the class is closed under scalars, "sum of $J$ stabilizer vectors" is the same as "linear combination of $J$ stabilizer states", so the least such $J$ is $\chi$ of S0001.

**Comparison with S0001: no mismatch found.** Details checked:
- Complex coefficients: yes (the scalar sits in the `zeros` constructor).
- Zero vector: it is a stabilizer vector in Lean (`zeros 0`), so the hypothesis "not a stabilizer vector" already excludes $\psi=0$; the theorem is not asserted for $\psi=0$ (where it would be false, $\chi(0)=0$).
- $n=0$: $\psi^{\otimes0}$ is the constant $1$ on a one-point space; the theorem then says $J\ge1$. Harmless.
- Repeated or zero terms in the family $s_j$ are allowed; they only make $J$ larger, so the bound on the least $J$ is unaffected.
- All stabilizer states on `Fin n × Q` are allowed, entangled across copies. It is not a product-decomposition statement.
- Not restricted to real vectors, CSS states, or graph states.
- The ledger's own Lean notion `IsStabP 2` ("includes nonzero scalar multiples") differs only in that the zero vector is excluded there. That changes no rank of a nonzero vector.

The one thing I take on trust here is the Lean proof of `standard_form` (that the inductive class equals the standard-form class). On paper this is the standard fact, and `stabilizer_rank_exponential_standard` makes the main theorem independent of the inductive definition anyway.

## Q2. The hypothesis `MatrixSpectralPlane` versus S41562, S41563, S41564

**Exact statement** (`StabilizerRank/Final.lean`; the same text is printed in `logs/p5r-4b-plane.txt`):

`def MatrixSpectralPlane : Prop := ∀ (F : Type u) [Field F], ∃ P : SpectralPlacementPrices F (EuclideanSpace ℝ (Fin 2)), ∀ {I : Type} [Fintype I] (T : SiteTensor.Raw.{0} I F), ConvexOn ℝ Set.univ (P.price T)`

In OpenAI's file `lean/OAI/LinearAlgebra/SpectralBooks/EveryField.lean` (branch `main`, read on 2026-12-02) the theorem `matrix_spectral_plane (F : Type*) [Field F]` has the same body. The repository's `unconditional/SameStatementU.lean` checks by a metaprogram that the value of the definition is structurally equal to the type of OpenAI's theorem after renaming the universe. The conditional `Check/SameStatement.lean` does not check this (it compares the statement sheet with `Final.lean` only), and `Check/Plane.lean` only prints the definition (log `p5r-4b`). So in the conditional build the identity of hypothesis and OpenAI theorem rests on reading. I compared the printed definition with `EveryField.lean` on `main` and they agree as relayed to me; `FIDELITY.md` cites commit `3344da5`, line 67, and notes the one difference (`Type u` against `Type*`).

**What it asserts.** For every field $F$, the Euclidean plane carries a structure `SpectralPlacementPrices F X` (here $X=\mathbb R^2$), and the price of each tensor is a convex function of the placement. I could not locate the file that defines the structure (see "Could not read"). From the way its fields and lemmas are used in the files I read, the structure provides:
- a function `P.price T x` for every finite party type $I$, every tensor $T$ on $I$ over $F$, and every placement $x:I\to X$ of the parties at points of $X$;
- for every placement, a normalised spectral point $\varphi$ on $I$ such that `P.price T x` $=D\cdot\log_2\varphi(T)$ for nonzero $T$, with $D$ the price of the full binary diagonal (`P.normalized`, `P.diagonal_pos`, `P.zero_tensor`);
- wire prices equal to distances, and compatibility with grouping parties (`P.wire`, `P.group`);
- further members or lemmas seen in use: `P.diagonal` (price of a label on a finite set of points), `P.dist_le_diagonal`, `P.price_binaryDiagonal_eq`, `P.normalized_group`, `P.collapsed`; a GHZ label on three sites costs at most half the perimeter (`diagonal_triangle_le_half_perimeter`, from `TriangleSemiperimeter.lean`); monotonicity under restriction (`price_mono`). I cannot say which of these are fields and which are theorems.

So the hypothesis says: the whole plane is a "spectral space", one coherent system of spectral points for all finite configurations at once, over every field, with convexity on top. The repository uses only `obtain ⟨P, -⟩ := plane ℂ` (or `plane F`): one field, existence of $P$, convexity discarded.

**Comparison with S41562.** S41562 is the per-configuration statement: for each finite noncollinear $J\subset\mathbb R^2$ there is a spectral point with $W(J)\,d_\varphi(a,b)=\|a-b\|$. The Lean hypothesis is stronger in form in four ways: (i) all fields, (ii) one coherent structure for all configurations, including collinear and repeated points, (iii) grouping compatibility, (iv) convexity. It is the same in substance at the point of use: the proof evaluates $P$ at one five-point configuration (unit equilateral triangle plus two side midpoints), over $\mathbb C$, and uses the spectral point there, the wire prices, and the bound $\frac32$ for the triangle label. As mathematics, S41562 for that single $J$ (where $W(J)=\frac32$) supplies everything the argument takes from the hypothesis. I therefore read the hypothesis as "S41562, packaged more strongly than needed".

One qualification. Sub-lemmas `between_of_free` and `midpoint_unique` are stated for an arbitrary space with prices and are applied to the six-point space built from the extended spectral point (`exists_metric_price_realization`). So the general theory of such structures (CAT(0), geodesic completion) is used, but it is used as compiled library theorems, not as part of the hypothesis.

**S41563 (extension by one party): needed, in a weaker form, and proved inside the build.** `NOF/Extend.lean`, `exists_extension`: if all contractions of $m\cdot U$ at the new party have price at most $mc$, there is an extension with price of $U$ at most $c$. This is the inequality direction "$\min\le\sup$" of S41563 for one specific $U$. It is derived from the OpenAI library theorem `spectral_extension_of_contraction_bounds` (files `SpectralExtension.lean`, `FiniteIntervalExtension.lean`), which is compiled in the conditional build. The paper proves its own version (Lemma 3.1) by Zorn's lemma.

**S41564 (midpoint uniqueness): needed, and proved inside the build.** `NOF/Free.lean`, `midpoint_unique`, from the OpenAI library theorems `exists_complete_geodesic_extension_unpointed` and `catZero`. The paper replaces it by (I2)+(I3) from the preprint.

**Net effect for the ledger.** The Lean route uses the same three ingredients as Liu–Zhou (planar prices, one-party extension, midpoint uniqueness). The difference is where they sit: planar prices are the stated hypothesis; the other two are proved in Lean from the OpenAI library that the repository vendors (867 files copied unchanged, per `FIDELITY.md`). If the build claims are true, S41563 and S41564 in the forms needed are kernel-checked consequences of Mathlib axioms, and only S41562 remains assumed. What the route drops is the Bravyi–Fattal–Gottesman normal form, replaced by Step A of Q3.

**A caution about the strength of the hypothesis.** Step C of Q3 produces a three-party tensor $\widehat T$ with local dimensions $4^m$ and spectral value $\varphi(\widehat T)=2^{H/(3/2)}>4^m$. A spectral point is a lower bound for asymptotic rank, so $\widehat T$ (whose support lies in the tight support of a matrix multiplication tensor) has asymptotic rank strictly above its local dimension. That contradicts Strassen's asymptotic rank conjecture. Consistently, OpenAI's `EveryField.lean` derives `matrix_spectral_plane` from `nonTreeWireMetric_every_field`, and the same private lemma yields `matrix_square_exponent : 3 / Real.sqrt 2 ≤ formalOmega F 1 1 1`, a lower bound $\omega\ge3/\sqrt2\approx2.121$ on the matrix multiplication exponent; the scope page `lean/docs/379.md` states $\omega=9/4$ and dual exponent $\frac12$ over every field. So the single hypothesis is not a mild technical lemma: together with the kernel-checked part it refutes the asymptotic rank conjecture, and in OpenAI's library its source also refutes $\omega=2$. The same is true of the Liu–Zhou route (a tensor of format $2^h$ with price above $\frac32h$). Anyone relying on S41570 by either route is relying on that.

## Q3. The mathematical argument, refereed

### 3.0 Two proofs, not one

The informal paper (`paper/stabilizer-rank.tex`) and the Lean development do not follow the same route in every part. `FIDELITY.md` says so: the paper's Lemmas 2.1 to 2.3 "are not formalised in that form", and the paper imports four facts (I1) to (I4) from the OpenAI preprint, while the Lean build takes the single hypothesis `MatrixSpectralPlane`. I describe the common skeleton first, then the differences.

### 3.1 Common skeleton

**Prices.** A spectral point $\varphi$ on tensors over a finite party set is normalised, multiplicative under tensor product, monotone under restriction, and subadditive under sums (the paper states this as a covering axiom). A price is $H=s\log_2\varphi$ with the scale $s$ chosen so that a binary wire between two parties costs their Euclidean distance. Write $\delta(A)=H(\langle2\rangle_A)$ for the price of a binary GHZ tensor on the party set $A$, and $d(a,b)=\delta(\{a,b\})$.

**Configuration.** Parties $o_1,o_2,o_3$ at the vertices of an equilateral triangle of side $1$. The planar price theorem gives $d(o_i,o_j)=1$ and $\delta(\{o_1,o_2,o_3\})=\frac32$ (half the perimeter). The Lean code uses five sites `o1, o2, o3, m2, m3` (type `Old`); the paper uses the triangle and one midpoint $m_{12}$.

**The lift (number-on-forehead form).** For a table $T:X\times Y\times Z\to\mathbb C$,
$$\widehat T=\sum_{x,y,z}T(x,y,z)\,e_{(x,y)}\otimes e_{(y,z)}\otimes e_{(z,x)},$$
with $o_1$ holding $(x,y)$, $o_2$ holding $(y,z)$, $o_3$ holding $(z,x)$. Each party sees two of the three blocks. One has $\widehat{T\otimes T'}=\widehat T\otimes\widehat{T'}$, and $\widehat 1$ is a product of three wires (the matrix-multiplication tensor), of price $\log_2|X|+\log_2|Y|+\log_2|Z|$. A qubit vector on $N$ qubits becomes a table by splitting the qubits into three blocks.

**Step A: stabilizer vectors are cheap** (paper Lemma 3.3; Lean `stab_price`, `subspace_price`, `quad_price` in `StabilizerRank/Lift.lean`). For a nonzero stabilizer vector $\sigma$ on blocks $X,Y,Z$: $H(\widehat\sigma)\le\log_2|X|+\log_2|Y|+\log_2|Z|$, the price of the trivial table.

Proof. Write $\sigma=c\,[w\in A]\,i^{\ell(w)}(-1)^{q(w)}$. Every monomial of the phase involves at most two coordinates, hence at most two blocks, and every pair of blocks is held entirely by one party. So the phase is a product of three "cylinder" functions $u(x,y)v(y,z)w(z,x)$, each an invertible diagonal map at one party (Lean: `mul_cylinder_restricts`). A translation of $A$ is a relabelling (Lean: `comp_restricts`). This reduces to $\sigma=[w\in W]$ with $W\le X\oplus Y\oplus Z$ linear. Put $K_1=W\cap Z$, $K_2=W\cap X$, $K_3=W\cap Y$ and choose $M$ with $W=K_1\oplus K_2\oplus K_3\oplus M$. The projection to $(x,y)$ has kernel $K_1$ on $W$, so $o_1$'s index is an injective function of $(k_2,k_3,m)$; cyclically for $o_2,o_3$. After injective relabelling $\widehat{[W]}$ is the product of a wire $o_2o_3$ of size $|K_1|$, a wire $o_1o_3$ of size $|K_2|$, a wire $o_1o_2$ of size $|K_3|$, and a three-party GHZ of size $|M|$ (Lean: the tensor `quad`). Its price is $k_1+k_2+k_3+\frac32m$ in bits. Injectivity gives $k_2+k_3+m\le\dim X+\dim Y$ and two cyclic copies; adding, $k_1+k_2+k_3+\frac32m\le\dim X+\dim Y+\dim Z$. $\square$

This is the step that replaces the Bravyi–Fattal–Gottesman normal form. I checked it on paper and it is correct and complete. It works because the lift puts every pair of blocks inside one party, so all quadratic phases become local and only the support subspace matters. The Lean statement needs only the upper bound $\delta(\{o_1,o_2,o_3\})\le\frac32$ (`P.diagonal_triangle_le_half_perimeter`) and the wire prices.

**Step B: the sum inequality** (paper eq. "sum"; Lean `price_sum_le`). If $f=\sum_{j\le J}t_j$ and $H(\widehat{t_j})\le B$ for all $j$, then $H(\widehat f)\le B+\frac32\log_2J$. This is subadditivity of $\varphi$ in logarithmic form, with $\frac32=\delta(\{o_1,o_2,o_3\})$. Standard for spectral points. In Lean it comes from an OpenAI lemma `ForceSelection.exists_summand_of_decompositions`.

**Step C: some table is expensive** (the price gap). There are $m$ and a table $T$ on $(\mathbb F_2^m)^3$ with $H(\widehat T)>3m$.

*Lean version* (`NOF/Prop.lean`, theorem `exists_table`; the module comment states the idea). The sites are $o_1=0$, $o_2=(1,0)$, $o_3=(\cos\frac\pi3,\sin\frac\pi3)$ and the midpoints $m_2$ of $o_1o_2$ and $m_3$ of $o_1o_3$. Suppose every table has $H(\widehat T)\le3m$. Let $R$ be a new party and $U=\langle2\rangle_{o_1Ro_3}\otimes\langle2\rangle_{o_1Ro_2}\otimes\langle2\rangle_{o_2Ro_3}$ (the party $R$ holds all three labels $x,y,z$). Contracting the $R$-leg of $U^{\otimes m}$ with any functional gives a lift $\widehat T$, so the assumption bounds every such contraction by $3m$.
1. Extension by one party (`NOF/Extend.lean`, `exists_extension`, built on the OpenAI library lemma `spectral_extension_of_contraction_bounds`): there is a spectral point $f$ on the six parties that agrees with the planar one on the old five and has $H_f(U)\le3$.
2. Each label satisfies $H_f(\langle2\rangle_{aRb})\ge d(a,b)=1$ (monotonicity). The three add up to at most $3$, so each equals $1$.
3. A three-party label that costs no more than the wire $ab$ forces $d(a,R)+d(R,b)\le d(a,b)$ (`between_of_free`, through the OpenAI lemma `exists_metric_price_realization` and `Q.dist_le_diagonal`). With the triangle inequality, $d(R,o_i)+d(R,o_j)=1$ for all three pairs, so $d(R,o_i)=\frac12$ for $i=1,2,3$.
4. Midpoint uniqueness (`midpoint_unique`): $R$ and $m_2$ are both midpoints of $o_1o_2$, so $d(R,m_2)=0$; likewise $d(R,m_3)=0$. Hence $d(m_2,m_3)=0$, but the planar price gives $d(m_2,m_3)=\frac12$. Contradiction.

This is the Liu–Zhou strict-gap argument (ledger S41566) in number-on-forehead dress, with two midpoints in place of one midpoint and the height $\frac{\sqrt3}2$. It uses an extension-by-one-party statement and midpoint uniqueness; see Q2.

*Paper version* (Proposition 3.2). Same assumption with slack $E$, same $U$ and extension (paper Lemma 3.1, proved in the paper by a Zorn argument). Then, instead of midpoint uniqueness, it cites from the OpenAI preprint (I2) submodularity $\delta(A\cup B)+\delta(A\cap B)\le\delta(A)+\delta(B)$ for intersecting sets and (I3) an isometric embedding of the parties into a complete CAT(0) space. With $x_{ij}=\delta(\{o_i,o_j,R\})-1\ge0$, $\sum x_{ij}\le E$, submodularity gives $\sum_id(R,o_i)\le\frac32+2E$; the flat-triangle lemma and nearest-point projection in CAT(0) give $\sum_id(R,o_i)\ge\sqrt3$ (Fermat point of the triangle). So $E\ge(2\sqrt3-3)/4\approx0.116$: a quantitative gap $\sup_TH(\widehat T)/m\ge3.116$. The Lean build proves only the qualitative gap ($>3$) and does not use (I2), (I3).

Where the two sub-lemmas of the Lean version come from (`NOF/Free.lean`):
- `between_of_free` is proved from rectangular matrix multiplication. The product of three wires of sizes $(i,j,k)$ on $(a,y,b)$ is a restriction of $\langle r\rangle_{ayb}$ whenever the matrix multiplication tensor $\langle i,j,k\rangle$ has rank at most $r$ (`triangle_restricts`), so $d(a,b)\log i+d(a,y)\log k+d(y,b)\log j\le\delta(ayb)\log r$. With one long wire on $ab$ and two short equal wires, the conclusion $d(a,y)+d(y,b)\le d(a,b)$ needs the fact $\lim_{k\to\infty}\big(\omega(1,1,k)-k\big)=1$, in words: an $N\times m$ by $m\times m$ product with $N\ge m^{C}$ costs $Nm^{1+o(1)}$ as $C\to\infty$. The Lean proof takes this from the OpenAI module `OAI.LinearAlgebra.MatrixExponent.Rectangle` (`Rectangle.upper`, `Rectangle.exponent_lt_iff_rank`), valid over every field. I did not read that module. On paper the fact is consistent with the simplest Coppersmith–Winograd tensor (border rank $q+2$, weights $(1-2b,b,b)$, $q\approx1/b$ gives exponent $1+p+o(p)$ for the format $(1,p,p)$), so I believe it, but I have not checked a full proof.
- `midpoint_unique` is proved from two OpenAI library theorems about any space with prices: it embeds isometrically in a complete geodesic space with prices (`P.exists_complete_geodesic_extension_unpointed`) and that space is CAT(0) (`Q.catZero`). In a CAT(0) space midpoints are unique. This is the content of S41564, obtained from the paper's (I3).

**Step D: from an expensive table to a rank bound for a gate set** (Lean `rank_core`, `rank_lower_bound`, `exists_zero_one`, `exists_bit_table` in `NOF/Main.lean` and `StabilizerRank/Main.lean`).
1. From a table $T$ with $H(\widehat T)=3m+\eta$, $\eta>0$, get a table with values in $\{0,1\}$ and the same kind of gap. $T^{\otimes M}$ takes at most $(M+1)^{q}$ distinct values $v_s$ ($q$ the number of entries of $T$). The $0/1$ table $S((x,s),y,z)=[T^{\otimes M}(x,y,z)=v_s]$ has $T^{\otimes M}=\sum_sv_sS(\cdot,s)$, which is a restriction at the parties holding $x$. So $H(\widehat S)\ge M(3m+\eta)$ while $S$ has $3Mm+O(q\log M)$ bits. Take $M$ large. I checked this; it is correct.
2. If $n_0$ copies of a function $g$ "represent" $S$ (that is, $S$ is obtained from $g^{\otimes n_0}$ by operations that send stabilizer functions to stabilizer functions: pull-back along affine maps, multiplication by quadratic phases, summing out variables), then $S^{\otimes N}$ is represented by $g^{\otimes n}$ for $n\ge Nn_0$, and a decomposition of $g^{\otimes n}$ into $J$ stabilizer functions gives one of $S^{\otimes N}$. Steps A and B then give $N\cdot H(\widehat S)\le N\cdot\mathrm{bits}(S)+\frac32\log_2J$, so $\log_2J\ge\frac23N\cdot\mathrm{gap}$.
3. Any $0/1$ table is represented by copies of the AND indicator $[c=ab]$ (`rep_zeroOne`: a Boolean circuit with ancillas summed out), and AND is represented by $T$ gates (`rep_and`, the Toffoli-from-$T$ identity), by CCZ, or by any non-affine set (`rep_and_of_nonaffine`).
4. `dec_all` passes from "all $n\ge n_0$" to "all $n\ge0$": for $1\le n<n_0$ the power is not a stabilizer function so $J\ge2$, and $c$ is shrunk.

This is gate injection in substance: $T$ copies are consumed to build a Boolean circuit. The README's statement that no gate injection is used can only refer to the absence of the Liu–Zhou transfer lemma in its usual form; the mechanism is the same. I flag this as a wording point, not an error.

**Step E: from $T$ to every non-stabilizer $\psi$.**

*Lean version* (`StabilizerRank/Reduce.lean`, `Dense.lean`, `All.lean`; theorem `exponential_of_not_stab`).
1. Reduction to one qubit (`exists_one_bit`): if $g$ is not a stabilizer function, then $g$ represents a one-bit function $(1,a)$ with $a\ne0$, $a^4\ne1$. Proved in contrapositive form by elementary identities: if every represented one-bit function with nonzero entries has equal fourth powers, then on any represented $h$ the support is an affine subspace (`line`, `plane`, `support'`), mixed second differences are $\pm1$, and third differences are trivial (`cube`), so $h$ is a quadratic phase on an affine subspace (`stab_of_one_bit`). I redid the two-bit case by hand: with $f_{00}=1$, $f_{10}=u$, $f_{01}=v$, $f_{11}=t$, multiplying by a phase $\varepsilon^{x}$ and summing over $x$ gives the one-bit function $(1+\varepsilon u,\ v+\varepsilon t)$; taking $\varepsilon u=1$ forces $t\ne0$ (since $16\ne1$) and $(1+t/(uv))^4\in\{16,0\}$, so $t=\pm uv$ (since $(1\pm i)^4=-4\ne16$). This matches the Lean statement `plane` and explains its hypothesis $30\ne0$.
2. Hadamard trick (`rep_hadamard`): from $(1,a)$ one gets $(1,r)$ with $r=(1-a)/(1+a)$. If $a$ is a root of unity other than $\pm1,\pm i$ then $|r|=|\tan(\theta/2)|\notin\{0,1\}$, so $r$ is nonzero and not a root of unity. If $a$ is not a root of unity, keep $a$.
3. Density (`dense`): for $r\ne0$ not a root of unity, the functions $w\mapsto r^{p_0+\sum_\ell p_\ell\,\ell(w)}$ ($\ell$ over linear forms on $\mathbb F_2^d$, $p\in\mathbb N$) are Zariski dense in $\mathbb C^{\mathbb F_2^d}$. Proof: a monomial $X^k$ evaluates to $r^{e_k(p)}$ with $e_k$ additive in $p$; distinct $k$ give distinct $e_k$ because $1$ and the forms $\ell$ span all functions on $\mathbb F_2^d$ (they are the characters, up to an affine change); distinct multiplicative characters are linearly independent. Correct. All these functions are represented by $g$ (pull-backs of the one-bit gate along $\ell$, and pointwise products).
4. Prices pass to Zariski closures (`ForceSelection.exists_summand_of_decompositions` with `affineZariskiClosure`): if $T$ lies in the closure of a set $D$ of tables then for each $n$, $T^{\otimes n}$ is a linear combination of at most $\dim\mathrm{Sym}^n=\mathrm{poly}(n)$ powers $S^{\otimes n}$, $S\in D$ (a linear form on $\mathrm{Sym}^n$ is a polynomial of degree $n$), so $H(\widehat T)\le\sup_DH(\widehat S)$ by Steps B and multiplicativity. This is the standard argument and it is sound. Hence some represented table is as expensive as the witness of Step C (`exists_rep_table`), and Step D2 applies (`rank_generic`).

*Paper version* (Lemmas 2.1 to 2.3): reduction to one qubit by Pauli projections and Lagrangian subspaces (Lemma 2.3); a one-qubit Clifford image with two coordinates of different modulus (Lemma 2.1, via $\sum_B\sum_e|\langle e,\psi\rangle|^4=2$ over the three mutually unbiased bases); then density of the reachable set by an algebraic-group argument (Lemma 2.2: the stabiliser group of the closure contains the Clifford group and a non-scalar diagonal torus element, so its Lie algebra is Pauli-invariant, contains some $P_v$, hence all, hence $\mathfrak{sl}$). I followed these on paper and found no error; the step "no power of $D$ is scalar, so the Lie algebra of the closure of $\langle D\rangle$ has a non-scalar element" is compressed but correct (pass to the identity component). These three lemmas are not what Lean checks.

**The whole chain in one line.** For the witness $S$ with $\mathrm{bits}(S)=\beta$ and $H(\widehat S)\ge\beta+\eta$, represented by $n_0$ copies of $\psi$, and any decomposition of $\psi^{\otimes n}$ into $J$ stabilizer vectors with $n\ge Nn_0$:
$$N(\beta+\eta)\ \le\ N\,H(\widehat S)\ \le\ H\big(\widehat{S^{\otimes N}}\big)\ \le\ N\beta+\tfrac32\log_2J,\qquad\text{so}\qquad\log_2J\ \ge\ \tfrac23\,\eta\,\Big\lfloor\frac n{n_0}\Big\rfloor.$$
Multiplicativity of the spectral point gives the second inequality, Step A (stabilizer vectors are cheap) and subadditivity (Step B) give the third, and the first is the price gap of Step C transported to a represented table by Steps D1 and E. The passage from the witness to every non-stabilizer $\psi$ is entirely in "represented by $n_0$ copies of $\psi$".

### 3.2 Referee's verdict on the mathematics

Sound as far as I could check on paper: Step A (complete), Step B, Step D, Step E in the Lean form (complete), Step E in the paper form (no error found).

Not checked by me, taken from the OpenAI library or preprint:
- the planar price theorem itself (the hypothesis);
- the extension by one party (`spectral_extension_of_contraction_bounds`; the paper's own Lemma 3.1 proof is a sketch: the last step, one spectral point below the upper functional that agrees with $\varphi$ on all old tensors at once, is asserted by compactness without the finite-intersection argument);
- the rectangular matrix multiplication input to `between_of_free`;
- the CAT(0) and geodesic-completion theorems behind `midpoint_unique`, and in the paper (I2) submodularity for an abstract new party. I could not derive (I2) for general spectral points by an elementary restriction, so in the paper's quantitative Proposition 3.2 it is a genuine import.

One error in the paper, outside the proof: Remark 4 says a stabilizer state on $3h$ qubits has price at most $\frac32h$ in a "short corollary" route; under the paper's own accounting $|+\rangle^{\otimes3h}$ has price $3h$ in the lift. The remark seems to refer to a different embedding (GHZ-type, one block per party, as in Liu–Zhou) and is not used.

The paper's Section 4.1 (an "explicit" constant for $T$) is discussed under Q5.

## Q4. What is and is not verified

Everything in this section is the repository's own account (README, `FIDELITY.md`, files under `logs/`), plus what I saw in the sources. I built nothing.

**Conditional build** (default target `StabilizerRank`; Lean 4.34.1, Mathlib commit `d13f23b`).
- `logs/p5r-2c-build.txt`: 9,819 jobs, "Build completed successfully", no "declaration uses sorry" warning, only linter and deprecation warnings.
- `logs/p5r-3-axioms.txt`: eight declarations depend on exactly `propext`, `Classical.choice`, `Quot.sound`: the six theorems `StabilizerRank.Final.{stabilizer_rank_exponential, tensor_power, t_state, t_state_field, standard_form, stabilizer_rank_exponential_standard}`, and `StabilizerRank.exists_decomposition`, `StabilizerRank.t_state_not_stabilizer`. For the four rank theorems the hypothesis `MatrixSpectralPlane` is an explicit argument, so it does not show as an axiom. An axiom list of this form excludes `sorry` (`sorryAx`) and `native_decide` (`Lean.ofReduceBool`, `Lean.trustCompiler`) anywhere in the dependency cone, including the 867 vendored OpenAI files that are actually used.
- In the files I read (`Def`, `Final`, `All`, `Main`, `Lift`, `Reduce`, `Dense`, `Orbit`, `NOF/{Main, Extend, Prop, Free, Table}`) I saw no `sorry`, no `axiom` declaration, no `native_decide`. Ordinary `decide` is used for small facts.
- `Challenge/Statement.lean` contains six `sorry`, by design: it is the statement sheet and is not in the default target. `Check/SameStatement.lean` checks that each proved theorem in `Final.lean` has the type "hypothesis implies sheet statement" (by `with_reducible rfl` and by structural equality of terms).
- No axiom list was printed for the internal lemmas `ccz_state` and `and_nonaffine` (`StabilizerRank/Main.lean`), and they have no statement sheet. So the CCZ corollary of the paper is compiled but not audited to the same standard.
- CI (`.github/workflows/check.yml`): on push it verifies the SHA-256 sums of the vendored files, runs `lake build`, runs the axiom check (fails on `sorryAx`, `ofReduceBool`, `trustCompiler`; expects eight lines), `Check/SameStatement.lean` and `Check/Plane.lean`. It does not run the unconditional build or `leanchecker`. The commits page showed no CI status marks when I read it; one commit message says a CI result was recorded.

**Unconditional build** (`unconditional/`, not a default target; `build.sh` fetches the rest of `openai/math` at commit `3344da5` and 37 files of `ZIB-IOL/lemmata`).
- `logs/p5r-5-uncond.txt`: 16,410 jobs, "Build completed successfully"; the only `sorry` warnings are the six in `Challenge/Statement.lean`; `SameStatementU` reports that the statements are equal as terms and that the hypothesis is the statement of `matrix_spectral_plane`.
- `logs/p5r-6-axiomsu.txt`: `Solution.plane`, the six `Solution.*` theorems, `FCBridge.bridge` and `FCBridgeU.superpolynomial_stabilizer_rank` depend on the three standard axioms only.
- `FIDELITY.md`: the import closure has 7,283 files; `leanchecker` replays the repository's own 27 modules, not OpenAI's. The build "takes many hours and a lot of memory" (README).
- So, by their account, OpenAI's Lean proof of the plane theorem compiles without `sorry` on their machine with the stated toolchain. Nobody independent is reported to have reproduced it.

**OpenAI's side.**
- `lean/formalization.yaml` (read on `main`): a document-level field `review: status: unchecked`. Its `main_results` list has three declarations (`square_exponent`, `dual_exponent`, `rectangular_exponent` in `ExactExponent.lean`, each with a Comparator configuration). `matrix_spectral_plane` is not among them; the Euclidean-geometry preprint appears only under `sources`. The repository README's phrase "listed as unreviewed" matches this.
- `lean/docs/379.md`: the scope page for this formalization. It has no Comparator link for the Euclidean-geometry results and says the infinite-dimensional extension is not formalised.
- `openai/math` README: the manuscripts are model-produced "raw research data" at different stages of verification; about 42 percent of top-line results are formalised.

**Not in Lean at all** (per `FIDELITY.md` and the paper's remarks): the paper's Lemmas 2.1 to 2.3 in their stated form, the quantitative gap $3+\frac{23}{200}$ of Proposition 3.2, the constant of Section 4.1, any statement about qudits, approximate rank, extent or fidelity.

**Review.** The authorship line is one person with several AI models. The "independent reads" in `FIDELITY.md` are by AI models (statement fidelity only). All six commits are dated 2026-11-25. No human expert review is claimed. The Lean statement fidelity is good (Q1), so the residual risk is concentrated in: (a) whether the builds really pass as logged, (b) the truth of `matrix_spectral_plane`, which in the unconditional build means the soundness of a 7,283-file machine-written development checked by the Lean kernel but, by OpenAI's own catalogue, not reviewed.

**Caveat on my own reading.** My fetch tool returns a model-written digest of each page, not the raw bytes. Lean signatures quoted here are as relayed by that tool. They were mutually consistent across files (`Statement.lean`, `Final.lean`, the log of the printed definition), but a character-level check needs a direct look at the files.

## Q5. Explicit exponent for $T$

No. Nothing in the repository gives a number.

- Lean: every rank theorem has the form $\exists c>0$. The constant is produced inside `rank_core` as (price gap)$/$(price of the binary label), divided by the number of gates representing the witness table, and then shrunk in `exponential_of_powers` and `dec_all`. The price gap comes from `exists_table`, which is a proof by contradiction through the one-party extension (a Hahn–Banach or Zorn type existence statement). No table and no gap are exhibited.
- README: says in so many words that $c$ is not computed, and quotes only the known upper bound $0.3963$ for the exponent of $T$.
- Paper, Proposition 3.2: a quantitative gap, $\sup_{b,T}H(\widehat T)/b\ge3+\frac{2\sqrt3-3}4>3+\frac{23}{200}$. This bounds the supremum, not the block size $b$ at which a given gap is reached. Not formalised, and it uses the extra imports (I2), (I3).
- Paper, Section 4.1: a formula $c=\dfrac1{630\,(1+L(L+1)/2)}$ with $L=3b+11$, obtained by sorting-network counting of the $T$ gates needed to compute a class indicator of the witness. Here $b$ is the block size of a table with $H(\widehat T)\ge(3+\frac{23}{200})b$, which is not known. The paper's own Remark 1 concedes this. Even at the best conceivable value $b=1$ ($L=14$) the formula gives $c\approx1.5\times10^{-5}$, about three orders of magnitude below the ledger's explicit bound $c_T\ge0.01346$ (S41809 and round 66).

**Route to an exponent.** One would need an effective form of Step C: an explicit $m$ and $\eta>0$ and a table on $(\mathbb F_2^m)^3$ with $H(\widehat T)\ge3m+\eta$, or an effective one-party extension (a bound on the format at which the supremum in S41563 is nearly attained). Neither the Lean proof nor the paper offers this, and the price of an explicit table cannot be computed from the hypothesis, which gives distances only. After that, the loss from compiling a $0/1$ table into $T$ gates (Step D) is polynomial in the number of bits per unit of gap, so the resulting $c$ would in any case be far below the ledger's current value. I see nothing here that helps goal S41810.

## Q6. Overall assessment

The repository contains a coherent, well-organised argument whose Lean statements are exactly the ledger's notions ($\chi$ of S0001, $T$ of S0001, one $c$ for all $n\ge0$, all complex stabilizer decompositions), and which proves more than S41570: exponential exact rank for the powers of every non-stabilizer vector on finitely many qubits. Its mathematics, as far as I could referee it on paper, is sound, and it removes the Bravyi–Fattal–Gottesman normal form: the stabilizer upper bound is an elementary subspace count in a number-on-forehead lift (Q3, Step A), which I verified in full. It is not independent of the Liu–Zhou route in its deep input: it assumes planar prices (S41562, in a stronger packaging, used at one five-point configuration) and it does use a one-party extension and midpoint uniqueness (S41563, S41564 in the forms needed), which it derives in Lean from OpenAI's vendored library, including a rectangular matrix multiplication fact and a CAT(0) theorem that I did not check.

What the ledger may say: "There is a second derivation of $c_T>0$ (and of the all-states dichotomy), claimed as a Lean 4 proof conditional on the single hypothesis `MatrixSpectralPlane`, equal to OpenAI's `matrix_spectral_plane`; by the repository's logs it compiles without `sorry` and with standard axioms only, and a second logged build discharges the hypothesis with OpenAI's Lean proof. The statement fidelity to S0001 and S41570 was checked by reading; the stabilizer bound, the $0/1$ reduction, the density step and the one-qubit reduction were checked on paper."

What the ledger must say is not verified: no build was reproduced by us or, as far as the sources say, by anyone independent; the truth of the hypothesis (S41562) is unchecked on paper, and OpenAI's own catalogue marks the formalisation `unchecked`; the library theorems behind extension, betweenness and midpoint uniqueness were read at statement level only; the paper's quantitative gap and its Section 4.1 constant are not formalised and give no explicit exponent. It should also record that the hypothesis is a very strong statement: with the checked part it yields three-party tensors whose asymptotic rank exceeds their local dimension, against Strassen's asymptotic rank conjecture, and OpenAI derives it together with $\omega\ge3/\sqrt2$.

Suggested ledger form (for the coordinator; I edited nothing under `ledger/`): a reduction card "planar prices at the configuration $\{o_1,o_2,o_3,m_2,m_3\}$ imply S41570 and the all-states statement of S0308", with `assumes: [S41562]`, a `proofs` pointer to this report and the repository at commit `f781ac6`, and a History line stating that the Lean build was not reproduced. S41570 would then have two routes that share S41562 and differ in everything after it.

## URLs read

All read on 2026-12-02 through a fetch tool that returns a digest (see the caveat at the end of Q4). `R/` stands for `https://raw.githubusercontent.com/jackryan225/exponential-stabilizer-rank/main/`, `G/` for `https://github.com/jackryan225/exponential-stabilizer-rank/`. Branch `main`, head `f781ac6` (six commits, all dated 2026-11-25).

Repository, read in full (as digests):
- `R/README.md`; `R/FIDELITY.md`
- `R/Challenge/Statement.lean`; `R/StabilizerRank/Def.lean`; `R/StabilizerRank/Final.lean`
- `R/StabilizerRank/All.lean`; `R/StabilizerRank/Main.lean`; `R/StabilizerRank/Lift.lean`
- `R/StabilizerRank/Reduce.lean`; `R/StabilizerRank/Dense.lean`; `R/StabilizerRank/Orbit.lean`
- `R/NOF/Main.lean`; `R/NOF/Extend.lean`; `R/NOF/Prop.lean`; `R/NOF/Free.lean`; `R/NOF/Table.lean`
- `R/Check/SameStatement.lean`; `R/unconditional/SameStatementU.lean`
- `R/lakefile.toml`; `R/.github/workflows/check.yml`
- `R/paper/stabilizer-rank.tex` (whole paper, in two passes: abstract to Section 2, then Section 3 to the bibliography)
- `R/logs/p5r-3-axioms.txt`; `R/logs/p5r-4b-plane.txt`; `R/logs/p5r-6-axiomsu.txt` (short, complete)
- `R/logs/p5r-2c-build.txt`; `R/logs/p5r-5-uncond.txt` (summary of the log and its last lines)

Repository, statements only (signatures and docstrings, not proofs of the lemmas they import):
- `R/OAI/LinearAlgebra/SpectralBooks/Theorem.lean`; `.../PlacedSpectralWires.lean`; `.../PlacementDiagonal.lean`; `.../PlacementPullback.lean`

Repository, listings only:
- `G/` (top level); `G/tree/main/StabilizerRank`; `G/tree/main/NOF`; `G/tree/main/unconditional`; `G/tree/main/logs`; `G/tree/main/.github/workflows`; `G/tree/main/OAI/LinearAlgebra/SpectralBooks` (truncated after 88 files); `G/tree/main/OAI/LinearAlgebra/SpectralBooks/SpectralPlacementPrices`; `G/commits/main/`

OpenAI:
- `https://raw.githubusercontent.com/openai/math/main/lean/OAI/LinearAlgebra/SpectralBooks/EveryField.lean` (statements and top-level proof terms of all seven declarations)
- `https://raw.githubusercontent.com/openai/math/main/lean/docs/379.md` (all)
- `https://raw.githubusercontent.com/openai/math/main/lean/formalization.yaml` (searched for the relevant entries and the review field)
- `https://raw.githubusercontent.com/openai/math/main/README.md` (all)

Local: the Statements of ledger cards S0001, S41570, S41562, S41563, S41564.

## Could not read

- **The definition of the structure `SpectralPlacementPrices`.** I did not find its file. Tried and got 404: `R/OAI/LinearAlgebra/SpectralBooks/SpectralPlacementPrices.lean`, `R/OAI/LinearAlgebra/SpectralBooks/EveryField.lean` (the latter is expected: the conditional build does not vendor the proof). The directory listing is truncated alphabetically after `PriceMetricQuotient.lean`; the candidate is `SpectralDiagonal.lean` or a file it imports. Consequence: my description of the hypothesis in Q2 is inferred from how the fields are used, not read from the definition. This is the main gap in this report.
- **OpenAI library proofs** behind `spectral_extension_of_contraction_bounds`, `exists_metric_price_realization`, `Rectangle.upper` and the rest of `MatrixExponent/Rectangle.lean`, `exists_complete_geodesic_extension_unpointed`, `catZero`, `ForceSelection.exists_summand_of_decompositions`, `diagonal_triangle_le_half_perimeter`. Not opened.
- **OpenAI's proof of `matrix_spectral_plane`** beyond the one-line term in `EveryField.lean` (`exists_jointly_convex_spectral_plane (nonTreeWireMetric_every_field F)`), and the definition of `HasNonTreeWireMetric`.
- **The OpenAI preprint PDF.** Not fetched in this pass; the comparison with S41562 to S41564 uses the ledger cards.
- **Repository files not opened:** `StabilizerRank/{Boolean, Clifford, Phase, Push, Rep, Sanity, Standard}.lean`, `NOF/Ind.lean`, `NCBound/`, `Check/{Axioms, Plane, FCBridge}.lean`, `unconditional/{Solution, AxiomsU, FCBridgeU}.lean`, `unconditional/build.sh`, `logs/p5r-1-sums.txt`, `logs/p5r-4-same.txt`, `logs/p5r-7-leanchecker.txt`, `logs/clean-build/`. In particular I did not read `Rep.lean` (the definition of "represents") or `Boolean.lean` (`rep_and`, `rep_zeroOne`); my account of Step D3 rests on names, signatures in `Main.lean`, and docstrings.
- **The README sentence** that the proof avoids the Bravyi–Fattal–Gottesman form and gate injection: my digest of the README did not reproduce it; I rely on the brief for its wording. `FIDELITY.md` section (d) confirms the first half (prices are bounded "by a direct subspace decomposition" in `Lift.lean`).
- No Lean was built or run, and no CI run page was opened.
