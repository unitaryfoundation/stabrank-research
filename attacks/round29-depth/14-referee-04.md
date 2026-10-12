# Route 14: referee of route 04 (depth versus qubits)

**Status (2026-10-10, route 14): DONE.** Referee of route 04's cards S0680 to S0690 (`attacks/round29-depth/cards-04/`). No card is Wrong. Correct as they stand: S0680, S0681, S0682, S0688. Correct after frontmatter or Description fixes, applied: S0683, S0684, S0686, S0689, S0690. S0685 is a sound conjecture card. S0687's Statement must be narrowed by the coordinator to one question. The round-28 $R_3$ discrepancy is a text error in round 28, not a bit-order issue. Verdict table in Section 1', Hand-back in Section 7. Ids S0880 to S0899 unused.

## 1. Verdict table

See Section 1' (after the audit).

## 2. Conventions checked

[[S0100]]: $R=\mathbb Z[i]_{(\varpi)}$, $v(2)=2$, unnormalised rays $\tau\mathbf 1_A$ with unit entries. Route 04 and `scripts/r26_04_amax.py` use the same encoding (entry $-1$ off the support, $k$ for $i^k$; $x_k$ = bit $k$). Clifford phases are tested as $z_0+\sum a_jy_j+2\sum b_{jl}y_jy_l$ ($a_j\in\mathbb Z_4$), which is the standard form. Monomial Cliffords (affine permutations times diagonal Clifford phases) preserve $R^{2^n}$, rays, $L_V$, $L_S$, and so $a_{\max}$ (route file 0.2; also round 28 route 01 Comp. 2.1).

## 3. Re-derivations

### S0680 slicing inequality

*Objects.* $\pi_c$: restriction to $\{x_j=c\}$, read on $n-1$ qubits; $V_c=\pi_cV$; $W_j=V+Z_jV$. Since $\frac12(f\pm Z_jf)=\pi_cf\otimes\delta_c$, $W_j\supseteq V_0\otimes\delta_0\oplus V_1\otimes\delta_1$, and both $V$ and $Z_jV$ lie in the right side, so equality. Slices of rays are rays or $0$ ([[S0373]](1)), $u\otimes\delta_c$ is a ray for a ray $u$ ([[S0373]](3)), so $V_c$, $W_j$ are stabilizer-spanned. Cost: $c_j(V)$ = exponent of the finite $R$-module $(L_S(W_j)\cap V)/L_S(V)$; it is well defined because $\Sigma(V)\subseteq\Sigma(W_j)$ gives $L_S(V)\subseteq L_S(W_j)\cap V\subseteq L_V$ and $L_S(V)$ has full rank in $V$.

*Proof check.* $a_{\max}(W_j)=\max_ca_{\max}(V_c)$ is [[S0543]] (equality across a coordinate hyperplane) plus the lattice equivalence $V_c\otimes\delta_c\simeq V_c$. For $t\in L_V\subseteq L_{W_j}$: $\varpi^{a}t\in L_S(W_j)\cap V$ with $a=a_{\max}(W_j)$, then $\varpi^{a+c_j}t\in L_S(V)$. $c_j\le a_{\max}(V)$ from $L_S(W_j)\cap V\subseteq L_V$. If $Z_jV=V$ then $W_j=V$, the module is $0$, $c_j=0$, and equality holds because $W_j=V$. Correct.

*Against S0563.* $Z_j$ is a Hermitian Pauli with $Z_jV=V$; S0563 gives $\le2+\max$; S0680 gives $+0$. No conflict: S0563's necessity example uses $X_2$ (an $X$-part), and in the diagonal case S0563's eigenspaces are exactly the slices. **S0680: Correct.**

### S0681 slicing cost unbounded by 2 (Computed)

Rebuilt $R_3$ from the card's explicit data with my own builder (`scripts/r29_14_check.py r3`, Section 4): $M=4$, $K=6$, $|\Sigma|=4$ (rigid), exponents $[0,1,2,3]$. Slices: qubit $0$: dims $4,4$; qubit $1$: dims $4,2$; qubit $2$: dims $3,3$; all six have exponents $0$. So $c_j(R_3)\ge3-0$ and $c_j\le a_{\max}=3$ (S0680): $c_j(R_3)=3$ exactly, $j=0,1,2$. $V_4$ (`v4`): exponents $[0,2,2,4]$, $|\Sigma|=4$; slices at $x_0$ (dims $4,3$) and $x_1$ (dims $3,4$) lattice-trivial, so $c_0=c_1=4$; at $x_2,x_3$ the $x=0$ slice has dimension $4$ and $a_{\max}=2$, the other dimension $3$ and $a_{\max}=0$. Everything in the Statement reproduced.

Remarks (Description, not Statement). (a) The qubit-$0$ and qubit-$1$ slices of $R_3$ of dimension $4$ are the whole of $\mathbb Q(i)^4$, so their triviality is automatic; the content is at qubit $2$ (dimension $3$) and in the gluing. (b) Since $a^*(2)=1$ (S0683), every $3$-qubit span with $a_{\max}=3$ has cost $\ge2$ at every qubit; $R_3$ gives $3$. **S0681: Correct.**
### S0682 Pauli symmetries buy qubits

*Proof check (induction on $r$).* Generator $P=\mu X^\alpha Z^z$, Hermitian.
- $\alpha=0$: $P=\pm Z^z$, $z\ne0$. A linear change of coordinates $y_j=z\cdot x$ (monomial, preserves $a_{\max}$) makes $P=\pm Z_j$; S0680 with cost $0$ gives $a_{\max}(V)=\max a_{\max}(V_\pm)$, and $V_\pm$ are slices, lattice-equivalent to $(n-1)$-qubit spans. Other generators commute with $Z_j$, so their $X$-parts have bit $j=0$; on a slice they act as Paulis. The image group: $g\mapsto g|_{\text{slice}}$ has kernel $\{I,P\}$ up to sign; $-I$ in the image would need $g=-P\in G$ and so $-I=P(-P)\in G$, excluded. Rank $r-1$, $r_X$ unchanged.
- $\alpha_j=1$: S0563 gives $+2$. On $V_+$, $f(x',1)$ is a unit multiple of $f(x'+\alpha',0)$, so $\pi_0:V_+\to\pi_0V_+$ is injective, detects integrality and maps rays to rays (nonzero by the same identity); onto rays by [[S0373]](3) (the preimage of $u$ is $u\otimes\delta_0+\mu'P'u\otimes\delta_1$). So $L_{V_+}/L_S(V_+)\cong L_{\pi_0V_+}/L_S(\pi_0V_+)$. $G_0=\{g\in G:\alpha_j(g)=0\}$ has index $2$, $G=\langle P\rangle\times G_0$, $G_0$ commutes with $P$ (abelian), preserves $V_\pm$, and $\pi_0g=g'\pi_0$ with $g'$ a Pauli on $n-1$ qubits. Kernel: $g'=\pm I$ forces $g\in\{\pm I,\pm Z_j\}$; $Z_j$ anticommutes with $P$, $-I\notin G$; so $G_0\to G'_0$ is injective, $-I\notin G'_0$, rank $r-1$. The $X$-parts of $G_0$ have bit $j=0$ and $\alpha$ has bit $j=1$, so $r_X(G'_0)=r_X-1$.
- Count: case 2 occurs exactly $r_X$ times (each lowers $r_X$ by $1$, case 1 never; at $r=0$, $r_X=0$). Iterating yields the joint eigenspaces $V_\chi$, each lattice-equivalent to an $(n-r)$-qubit span. Bound $2r_X+\max_\chi a_{\max}(V_\chi)\le2r_X+a^*(n-r)$.

The route file's phrase "(multiplying by $P$) to have $\alpha_j=0$ resp. $\alpha\cdot z=0$" is garbled for case 1 (nothing needs normalising there: commuting with $Z_j$ already forces bit $j$ of the $X$-part to vanish); the argument above is the intended one. **S0682: Correct** (Description fix: none needed; Evidence should cite S0543 for the cost-$0$ case, which S0680 already uses).

### S0683 small-qubit values of a*

*Is $a^*(2)=1$ exhaustive?* Yes. Route 04 enumerates the $60$ rays, fixes the first basis state to one of the three monomial-orbit representatives (point, line, plane; monomial Cliffords are transitive on flats of each dimension and on Clifford phases on them, and preserve $a_{\max}$) and runs all pairs and triples through `sigma_and_amax`. Dimensions $1$ and $4$ are trivial ($4$ = the whole space). I reproduced its histograms with my own enumerator (`two_reps`: $M=2$: $171\times0$, $6\times1$; $M=3$: $4815\times0$, $180\times1$). I then ran it with **no orbit reduction** (`two_all`, watchdog): all $1770$ pairs ($1674\times0$, $96\times1$) and all $33300$ independent triples of rays ($31572\times0$, $1728\times1$). The maximum is $1$, so $a^*(2)=1$, attained by $\mathrm{span}(\mathbf 1,i^{x_0}(-1)^{x_1})$ (exponents $[0,1]$, $|\Sigma|=2$).

*Consistency.* $V_1$ of [[S0105]] is this span ($a_{\max}=1$). [[S0110]](iii) needs a quadratic $q$ such that neither $q$ nor $q+1$ is a product of two affine functions. On $\mathbb F_2^2$ every non-affine $q$ is $x_0x_1+\ell$, and $q$ or $q+1$ is always such a product ($x_0x_1$, $x_0(x_1+1)$, $(x_0+1)(x_1+1)+1$, $x_0x_1+1$). So rank $2$ never gives $2$ on two qubits, consistent with the computation. At $M=3$, [[S0183]] allows $2$, and the computation shows $1$.

*Products.* $R_3$ (rigid, computed), $V_4$ (rigid, [[S0546]]) and $V_1$ (rigid, [[S0110]](ii)) are Pauli-pair-free. Iterating [[S0124]] needs the partial products to stay rigid, which is [[S0123]] (missing from `uses`; added). $n=3a+4b$ covers $3,4$ and every $n\ge6$ (the Frobenius number of $\{3,4\}$ is $5$). $a^*(5)\ge4$: I recomputed $R_3\otimes V_1$ independently: exponents $[0,1,1,2,2,3,3,4]$, $|\Sigma|=8$, $K=24$. **S0683: Correct after fixes** (`uses` + S0123; S0681 flagged as round-29 pending; Description note added).

### S0684 one Hadamard moves a_max by 2

*Normalisation and $\sqrt2$.* $H_j$ has entries $\pm1$ and $H_j^2=2$; spans do not see scalars, so $H_jV=(H_j/\sqrt2)V$ and no $\sqrt2$ enters any lattice. For a ray $s=\tau\mathbf 1_A$ write $H_js=c\hat s$ with $\hat s$ a unit-valued stabilizer state (Clifford covariance). Since $c=(H_js)(x)/\hat s(x)$ for any $x\in\mathrm{supp}\,\hat s$, $c\in\mathbb Z[i]$. Case analysis: if $e_j\notin\mathrm{dir}A$ ($A=A'\times\{\beta\}$), $H_js=s'\otimes(1,\pm1)$ and $v(c)=0$; if $e_j\in\mathrm{dir}A$, the ratio $\rho(x')=s(x',1)/s(x',0)$ is $i^{\lambda}(-1)^{\ell(x')}$ with $\lambda\in\mathbb Z_4$ constant and $\ell$ affine, and $(H_js)(x',y)=s(x',0)(1+(-1)^y\rho(x'))$: for $\lambda$ even the values are $0$ or $2s(x',0)$ on a hyperplane of $A$, so $c=2$, $v(c)=2$; for $\lambda$ odd all values are $s(x',0)(1\pm i)$, $v(c)=1$, support $A$. So the image is always a single ray times $c$ with $v(c)\in\{0,1,2\}$, never a sum. Lattices: $H_jL_V\subseteq L_{H_jV}$, $H_jL_S(V)\subseteq L_S(H_jV)$ (since $c\in R$), and $2L_{H_jV}\subseteq H_jL_V$ (from $H_j^{-1}=\frac12H_j$). The valuation bookkeeping is entirely $v(2)=2$: for $t'\in L_{H_jV}$, $2H_j^{-1}t'=H_jt'\in L_V$, so $\varpi^a H_jt'\in L_S(V)$ and $H_j(\varpi^aH_jt')=2\varpi^at'\in L_S(H_jV)$, with $2=-i\varpi^2$. The statement needs no $(1+i)^{-1}$ normalisation and no factor change. The bound is sharp: `had` gives $a_{\max}(H_jV_4)=2$ for every $j$.

*Clifford chain.* Monomial Cliffords preserve $R^{2^n}$ and rays, hence $a_{\max}$. Every Clifford is, up to a scalar, $F_1\,H_S\,\Pi\,F_2$ with $F_i$ Hadamard-free (monomial), $\Pi$ a qubit permutation and $|S|\le n$ (Bravyi-Maslov, arXiv:2003.09412). So $h(C)\le n$, $|a_{\max}(CV)-a_{\max}(V)|\le2h(C)$, $a_{\max}\le2h_0$, and $h_0<\infty\Rightarrow a_{\max}\le2n$. Exact checks: $H_{\{0,3\}}V_4$, $H_{\{2,3\}}V_4$ and $H_{\{0,2\}}R_3$, $H_{\{1,2\}}R_3$ are lattice-trivial; single Hadamards give $2$ on both. So $h_0(V_4)=h_0(R_3)=2$, matching the lower bound $\lceil a_{\max}/2\rceil$. All $H_S$-images were verified to be rays (`is_stabilizer` assertion). **S0684: Correct after fixes** (`proofs` + `literature: Bravyi-Maslov arXiv:2003.09412`).

### S0685 / S0686 Clifford trivialisation

S0685 (conjecture, `stated`) is well posed: the Clifford orbit of $V$ is finite and "lattice-trivial" is $a_{\max}=0$. Nothing known refutes it: route 03's chains need $h_0\ge L+1$, which is below $n$. Evidence is small ($n\le5$), as the card says. **S0685: Correct (as a conjecture card).** S0684 in `uses` is round-29 pending (passed here).

S0686: S0685 gives a $C$ with $a_{\max}(CV)=0$. S0684 gives $h(C)\le n$ and $a_{\max}(V)\le2h(C)\le2n$. That is a two-line combination of S0684 with a hypothesis, so `proved` is admissible. Frontmatter: README says a reduction is a **theorem**-kind card (route 01's S0623 uses `kind: theorem`), so I set `kind: theorem`. `assumes: [S0685]`, `concludes: [S0687]` are right **once S0687 asks only one question** (next item). **S0686: Correct after fixes.**

### S0687 Q a_max <= 2n

The Statement bundles two questions: "$a^*(n)\le2n$?" and "is $a^*(n)=2n-\Theta(\log n)$?". S0686 concludes S0687, but S0685 does not give the second part, which needs an upper bound $2n-\Omega(\log n)$ as well as route 03's lower bound. So "concludes: [S0687]" would overclaim, and a question card should be one claim (README rule 6). **Corrected Statement** (the card is unbuilt, so the coordinator can put it in before the first build; I did not touch the Statement): *Let $a^*(n)=\max\{a_{\max}(V):V\subseteq\mathbb Q(i)^{2^n}\text{ stabilizer-spanned}\}$. Is $a^*(n)\le2n$ for all $n$?* The sharper "$2n-\Theta(\log n)$" moves to the Description as a follow-up (or to a separate card, say S0880, if wanted). The rest of the card is accurate: $a^*(n)\le M\log_2M\le n2^n$ by S0103 is the only unconditional upper bound. **S0687: Correct after fixes** (corrected Statement appended to its Description).

### S0688 restriction to an atom-transversal flat

Re-derived. Restriction of a ray to a flat is a ray or $0$: make the flat an intersection of coordinate hyperplanes by a monomial change of coordinates and iterate [[S0373]](1); this is also [[S0422]]'s argument. Elements of $V$ are atom-constant, and $F$ meets every atom, so $\pi_Ft=0\Rightarrow t=0$. Also $\pi_Ft$ integral $\Rightarrow t$ integral, which gives $\pi_F(L_V)=L_{\pi_FV}$ (the inclusion $\subseteq$ is trivial). A ray's support is a union of nonzero atoms, so $\pi_Fs\ne0$ and $\pi_Fs$ is a ray of $\pi_FV$. Then $L_{\pi_FV}/L_S(\pi_FV)$ is a quotient of $\pi_F(L_V)/\pi_F(L_S(V))\cong L_V/L_S(V)$, so the exponent can only drop. Convention point: with the atoms of [[S0541]] (level sets of the signature, *including* the zero atom), "meets every atom" asks slightly more than needed (only the atoms inside $\bigcup\mathrm{supp}$ matter), and the Statement stays true either way. *Against [[S0586]]:* S0586 assumes $\chi(t|_F)=\chi(t)$ and concludes for one target, through rank-attaining spans. S0688 assumes atom-transversality and concludes for the whole lattice. Atom-transversality implies injectivity on $V$, which is what S0586 extracts from the rank equality. No conflict; S0688 is the span-level companion. The Description's $V_2$ example is consistent ($n_0=4\to3$ meets both odd atoms, and $a_{\max}$ drops $2\to0$). **S0688: Correct.**

### S0689 Pauli closure enlargement

General part. $|G|=2^r$ (since $-I\notin G$), so $\dim W_G\le2^r\dim V$. $gV$ is spanned by the rays $gs$, so $W_G$ is stabilizer-spanned. $W_G$ is $G$-invariant. $e^{\min}(W_G,t)\le a_{\max}(W_G)$ for $t\in L_V\subseteq L_{W_G}$ by [[S0103]]. The bound $\le2r_X+\max_\chi a_{\max}(W_\chi)$ is S0682 applied to $W_G$. For $G=\langle Z_i:i\in I\rangle$, $W_G=\bigoplus_c\pi_cV\otimes\delta_c$ (iterate $\frac12(1\pm Z_i)$), and $a_{\max}$ is the max over the $2^{|I|}$ subcube restrictions ([[S0543]] equality, iterated; $r_X=0$). Correct.

Examples (`v4`, `r3`). $V_4+Z_0V_4$ and $V_4+Z_1V_4$ have dimension $7$ and exponents all $0$. $V_4+Z_2V_4$ and $V_4+Z_3V_4$ have dimension $7$ and $a_{\max}=2$. For the tensor power, $\sum_{g\in G}g(V_4^{\otimes m})=(V_4+Z_0V_4)^{\otimes m}$ when $G$ is generated by one $Z_0$ per factor. Its $a_{\max}\le m\cdot0$ by sub-additivity [[S0104]] (the card cites "Lemma 3.0(i) of round 28 route 01", which is S0104; `uses` + S0104). Dimension $7^m<8^m=M^{3/2}$. $R_3$: $R_3+Z_0R_3=\mathbb Q(i)^8$ (dimension $8$, the whole space, so this case is trivial: S0743 item 2 already gives depth $0$ at $2^3$). $R_3+Z_1R_3$ and $R_3+Z_2R_3$ have dimension $6$ and are lattice-trivial. So "dimension $\le8$" is true but weak; the right figure is $6$ (Description note added; Statement unchanged). Missing `uses`: S0103, S0104, S0543, S0546 (data), S0681 (data; round-29 pending). **S0689: Correct after fixes.**

### S0690 two-strand chains die at dimension M+1

(i) For $s\in W_{\mathcal A}$ a ray with $F^*\subseteq\mathrm{supp}\,s$: $s$ is atom-constant with unit values, so $\mathbf 1_{F^*}=s(F^*)^{-1}\big(s-\sum_{F\subseteq\mathrm{supp}\,s,F\ne F^*}s(F)\mathbf 1_F\big)$ is an $R$-combination of rays of $W_{\mathcal A}$ (flat atoms and $s$). Hence $L_S(W_{\mathcal A})\supseteq R^{\mathcal A}=L_{W_{\mathcal A}}$, and $e^{\min}(W_{\mathcal A},t)=0$ by Nakayama [[S0101]] (missing from `uses`; added). Convention: if $\mathcal A$ includes the zero atom of [[S0541]] and that atom is not a flat, the hypothesis forces $F^*$ to be it. The statement is still true; for the intended use read $\mathcal A$ as the atoms inside $\bigcup\mathrm{supp}$ (Description note).

(ii) Checked from Definition 3.1 / [[S0662]] alone, without S0663:
- Level $0$: the pieces $u^0,u'^0,B^0_a$ are constant on $F^0_1,F^0_2$ (where $q_0=0$) and $N_0=\{q_0=1\}$.
- Level $k\ge1$: $u'^k_a=(-1)^{q^k_a}\mathbf 1_{T^k_a}$ is $e$ on $H^k_a$ and $-e$ on $N^k_a=T^k_a\setminus H^k_a$. The level-$k$ part of $B^{k-1}_a$ is $e\,\mathbf 1_{T^k_a}$. That of $B^k_a$ is $\epsilon_k(H^k_a)\mathbf 1_{H^k_a}$.
- All $4L+2$ sets other than $N_0$ are flats: $H^k_a$ is a hyperplane of the flat $T^k_a$ and $N^k_a$ its other coset.
- $\mathbf 1_{N_0\times0}=u^0-\mathbf 1_{F^0_1\times0}-\mathbf 1_{F^0_2\times0}$.
- $\dim V=4L+2$ (needed for "$=\dim V+1$"), by top-down elimination. At level $L$, $u'^L_a$ and $\mathbf 1_{T^L_a}$ are independent, which kills the coefficients of $u'^L_a$ and $B^{L-1}_a$. At level $k$, once $B^k_a$ is gone the same holds. At level $0$, $u^0,u'^0$ are independent since $q_0$ is non-constant.

This is independent of the depth claim of S0663. At $L=1$ the count is $7$ nonzero atoms, which route 04's `TS1` run reports. *Comparison.* Route 05's [[S0715]] uses the same $E$ (span of $u^0$, $\mathbf 1_{F^0_a\times0}$ and the $4L$ flats; these $4L+3$ vectors span exactly $W$). So $V+E=W$ has dimension $M+1$, and S0715's "$\le2M$" is correct but not sharp. S0715 is the same mechanism as S0714 and S0690(i). Route 07's [[S0743]](3) gives depth $\le2$ for the chain's target at dimension $\le M^2/2$, weaker and for the target only. All three are consistent. Missing `uses`: S0101, S0662 (definition, round-29 pending). `related` + S0714, S0715, S0663. **S0690: Correct after fixes.**


## 4. Scripts, commands, outputs

`scripts/r29_14_check.py` is my own code: builders, restriction, $Z_j$-closure, exact Gaussian-integer Hadamard with a ray assertion, and a ray enumerator. It reuses only `sigma_and_amax` and `is_stabilizer` of `scripts/r26_04_amax.py`. Tuples are `(a_max, exps, |Sigma|, K)`.

- `uv run --with numpy python scripts/r29_14_check.py r3`: `R3 n=3 M=4: amax=3 exps=[0,1,2,3] |Sigma|=4 K=6`; slices (dim, amax) per qubit: q0 $(4,0),(4,0)$; q1 $(4,0),(2,0)$; q2 $(3,0),(3,0)$. `R3 x V1: (4, [0,1,1,2,2,3,3,4], 8, 24)`. $Z_0$-closure dim $8$ (whole space, $1080$ rays), $Z_1$-closure dim $6$, $Z_2$-closure dim $6$, all $a_{\max}=0$.
- `... v4`: `amax=4 exps=[0,2,2,4] |Sigma|=4 K=4`; q0 $(4,0),(3,0)$; q1 $(3,0),(4,0)$; q2 and q3 $(4,2),(3,0)$. $Z_0$- and $Z_1$-closures dim $7$, $a_{\max}=0$; $Z_2$- and $Z_3$-closures dim $7$, $a_{\max}=2$.
- `... had`: $V_4$: $|S|=1$ always $2$; $|S|=2$: $0$ exactly for $\{0,3\},\{2,3\}$, else $2$; $|S|\ge3$: $0$. $R_3$: $|S|=1$: $2$; $\{0,1\}$: $1$; $\{0,2\},\{1,2\},\{0,1,2\}$: $0$. $|\Sigma|=4$ throughout (rigidity is Clifford-invariant).
- `... two_reps` ($<20$ s): reproduces route 04's histograms ($171/6$, $4815/180$).
- `uv run --with numpy python -u scripts/run_capped.py --gib 4 --floor 6 scripts/r29_14_check.py two_all > attacks/round29-depth/logs/r29_14_check.log 2>&1 &`: $60$ rays; $M=2$: `{0: 1674, 1: 96}`; $M=3$: `{0: 31572, 1: 1728}`; peak RSS $0.03$ GiB.
- `... r28`: Section 5.

Route 04's own scripts (read, not rerun except `r29_04_slice.py R3x`, which reproduced its table) certify the following. `r29_04_slice.py`: exact slices. `r29_04_r3.py`: the random search that found $R_3$. `r29_04_two.py`: $a^*(2)$ over orbit representatives. `r29_04_hadamard.py`, `r29_04_hcount.py`: $H_S$ layers, using floating complex arithmetic with a unit-ratio assertion, so the images are exact rays, and random monomials. `r29_04_glue.py`: the gluing sample. `r29_04_twostrand.py`: TS1 and the compressed $L=2$ placement. None of them is load-bearing for a card Statement beyond S0681, S0683, and those I re-ran with my own code.

## 5. Round-28 R_3 table discrepancy

`... r28` output:
- Table of $(-1)^{e_2}$, $e_2=x_0x_1+x_0x_2+x_1x_2$, in point order: `00020222`. This is exactly the second state printed in `attacks/round28-amax/logs/r28_01_beam_n3.log` (line 28: `ph00020222`).
- $\{\mathbf 1,(-1)^{e_2},i^{02130213},i^{02110031}\}$: `(3, [0,1,2,3], 4, 6)`. The other two logged families also give $[0,1,2,3]$.
- The text's reading $\{\mathbf 1,(-1)^{x_1x_2+x_3},\dots\}$ under all four bit assignments that matter: $[0,1,2,2]$, $[0,0,2,2]$, $[0,1,2,2]$, $[0,0,2,2]$, never $3$. This agrees with route 04.

**Verdict: not a bit-order issue. It is an error in the text of `attacks/round28-amax/01-adversary.md` Computation 2.1.** The tables are correct in point order ($x_k$ = bit $k$), but the second state is $(-1)^{x_0x_1+x_0x_2+x_1x_2}$, not $(-1)^{x_1x_2+x_3}$. The two are affine-equivalent ($e_2=z_0z_1+z_2$ with $z_0=x_0+x_2$, $z_1=x_1+x_2$, $z_2=x_2$), so the $M=2$ row of the table is right up to equivalence. At $M=4$ the tables were not transported along the change of coordinates. Transported, they are `02133120`, `02111300` with second state `00022220`, and the family has $[0,1,2,3]$ again. Fix for the round-28 file: in Computation 2.1 (line 59), "$\{\mathbf 1,(-1)^{x_1x_2+x_3},i^{u_3},i^{u_4}\}$ with exponent tables `02130213`, `02110031`" should read "$\{\mathbf 1,(-1)^{x_0x_1+x_0x_2+x_1x_2},\dots\}$" with the same tables, or keep $x_1x_2+x_3$ and use the transported tables. The table rows (lines 25, 27) are fine up to equivalence. Route 04's own witness `R3x` is a different, valid instance.

## 6. Frontmatter audit

All eleven cards: ASCII titles, math in `$...$`, `round: attacks/round29-depth`, `proofs` pointing at the route file for every `proved` card, admissible `kind`/`status`, no `statement_sha` (unbuilt). Changes made (frontmatter and Description only, no Statement touched):

| card | change |
|---|---|
| S0680, S0681, S0682, S0688 | status `refereed`, `referees: [attacks/round29-depth/14-referee-04.md]`, History; S0681, S0682, S0688 Description notes |
| S0683 | `uses` + S0123; `related` + S0105, S0183; refereed |
| S0684 | `proofs` + `"literature: Bravyi-Maslov ..., arXiv:2003.09412"`; refereed |
| S0685 | History note only (conjecture stays `stated`) |
| S0686 | `kind: theorem` (reduction cards are theorem-kind); refereed, conditional on S0687's fix |
| S0687 | corrected one-question Statement appended to Description (for the coordinator); stays `stated` |
| S0689 | `uses` + S0103, S0104, S0543, S0546, S0681 (S0546, S0681 moved out of `related`); refereed |
| S0690 | `uses` + S0101, S0662; `related` + S0714, S0715, S0663; refereed |

`uses` now only cite definition, proved or refereed cards. **Round-29 dependencies, pending until moved in:** S0680 (in S0681, S0682, S0689), S0681 (in S0683, S0689), S0682 (in S0689), S0684 (in S0685, S0686), S0662 (definition, route 03; in S0690). None of route 04's cards has S0663 in `uses`. S0663 appears only in `related` of S0690 and in Description text flagged "pending referee", and no card Statement depends on it. S0546 and S0541/S0543 are `proved`, not refereed (old rounds), and enter `uses` as such. `related` cites round-29 ids S0714, S0715, S0741, S0743, S0745, S0746, which must be in the ledger when it is built.

## 1'. Verdict table (filled)

| card | verdict |
|---|---|
| S0680 slicing inequality | Correct |
| S0681 slicing costs, $R_3$ | Correct (recomputed independently) |
| S0682 Pauli symmetries buy qubits | Correct |
| S0683 $a^*(1)=0$, $a^*(2)=1$, products | Correct after fixes (`uses` + S0123); $a^*(2)=1$ recomputed exhaustively |
| S0684 one Hadamard moves $a_{\max}$ by $\le2$ | Correct after fixes (literature pointer) |
| S0685 Conj Clifford trivialisation | Correct as a conjecture card (stays stated) |
| S0686 reduction S0685 $\Rightarrow$ S0687 | Correct after fixes (`kind: theorem`; needs S0687's narrowed Statement) |
| S0687 Q $a^*(n)\le2n$ | Correct after fixes: **Statement must be narrowed** to one question (stays stated) |
| S0688 atom-transversal restriction | Correct |
| S0689 Pauli closure enlargement | Correct after fixes (`uses`; $R_3$ figure is $6$, not just $\le8$) |
| S0690 atom algebra, two-strand chains at $M+1$ | Correct after fixes (`uses`); independent of S0663 |

No card is Wrong.

## 7. Hand-back

**Can enter as refereed** (`referees: [attacks/round29-depth/14-referee-04.md]`, set on the cards): S0680, S0681, S0682, S0683, S0684, S0688, S0689, S0690, and S0686. S0686 is conditional on the next item.

**Needs the coordinator before the first build:** S0687's Statement bundles "$a^*(n)\le2n$?" with "$=2n-\Theta(\log n)$?". Replace it by the single question "Is $a^*(n)\le2n$ for all $n$?" (text in its Description). Otherwise S0686's `concludes: [S0687]` overclaims and must be dropped. S0685 and S0687 stay `stated` (conjecture, question).

**Conditional dependencies.** S0681, S0682 and S0689 rest on S0680. S0683 and S0689 rest on S0681. S0685 and S0686 rest on S0684. All are passed here, so the effective status is refereed once they are moved in together. S0690 uses the definition card S0662 (route 03), not S0663: the atom-algebra statement holds for every two-strand chain whether or not route 03's depth theorem stands. Only the Description's "$a_{\max}=(M+2)/2$" quotes S0663. The Descriptions of S0683, S0687 and S0685 quote S0663's lower bound $a^*(n)\ge2n-2\lceil\log_2n\rceil-4$ as pending. No Statement does.

**Re-derivations.**
- S0680: the cost module is finite and $c_j\le a_{\max}$. The $Z_j$-invariant case costs $0$, which sharpens S0563's $+2$ in the diagonal case. It does not contradict S0563, whose $+2$ is needed only for $X$-parts.
- S0684: no $\sqrt2$ issue. $H_js=c\hat s$ with $c\in\mathbb Z[i]$, $v(c)\in\{0,1,2\}$, always a single ray. The constant $2$ is $v(2)$ from $H_j^{-1}=\frac12H_j$, and it is sharp on $V_4$.
- S0688: the lattice-level companion of S0586.
- S0690 against S0715: the same enlargement; S0715's $\le2M$ is in fact $=M+1$.

**Round 28 $R_3$ tables:** not a bit-order issue. It is a text error in `attacks/round28-amax/01-adversary.md` Computation 2.1: the second state in the beam log is $(-1)^{x_0x_1+x_0x_2+x_1x_2}$ (table `00020222`), not $(-1)^{x_1x_2+x_3}$. With it, the quoted tables give $[0,1,2,3]$; transported tables for the $x_1x_2+x_3$ reading are `02133120`, `02111300` (Section 5).

**Script:** `scripts/r29_14_check.py` (`r3`, `v4`, `had`, `two_reps`, `two_all`, `r28`); log `attacks/round29-depth/logs/r29_14_check.log`.
