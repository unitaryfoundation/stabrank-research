# Referee reports

Each section below is one referee's report, moved here unchanged by `scripts/consolidate_round.py` (only the heading levels were shifted).

# 07-referee-s42099

## Referee report: S42099 (ZSP implies HALF)

Referee: fresh-context agent, 2026-12-02, not the prover. Read: the card S42099 (Statement, Description), `README.md#04-zero-sum` (sections "Definitions" and "Lemma Z"), the hypothesis card S42098, the conclusion card S42094, the card in `uses` S42260, the round `README.md`, and the dossier of S42094. The dossier `ledger/dossiers/dossier-S42099.md` does not exist in this worktree (the build has not been run since the card was added); the dossier of S42094 lists S42099 as the only reduction into it, assuming S42098, which matches the card's front matter.

### 1. Claim

Statement of S42099: if the conjecture S42098 (ZSP) holds at $\mathbf n=(1^k)$ for every $k\ge1$, then S42094 (HALF) holds, i.e. for every $k\ge0$, every postselected-Clifford image $\psi\ne0$ of $|T\rangle^{\otimes k}$ and every $g\in\mathrm{supp}\,\psi$ there is an affine $B$ with $g\in B\subseteq\mathrm{supp}\,\psi$ and $\dim P-\dim B\le\lfloor k/2\rfloor$, $P$ the affine hull of the support.

Proof (Lemma Z): (1) $\Psi_1\propto|T\rangle$, so the images coincide; (2) $\pi(1^k)\le\lfloor k/2\rfloor$; (3) combine. $k=0$ is handled in the card's Description.

### 2. Steps checked

**(a) The two cost notions agree.** S42098 and S42094 use the same words: $P$ is the affine hull of $\mathrm{supp}\,\psi\subseteq\mathbb F_2^s$, and the requirement is an affine $B$ with $g\in B\subseteq\mathrm{supp}\,\psi$ and $\dim P-\dim B\le$ (bound). The only differences are the input state ($\Psi_{n_1}\otimes\dots\otimes\Psi_{n_m}$ versus $|T\rangle^{\otimes k}$) and the bound ($\pi(\mathbf n)$ versus $\lfloor k/2\rfloor$). Both refer to S42260 for "postselected-Clifford image", S42098 with the product in place of $|T\rangle^{\otimes k}$. Agreed. The quantity $c(\mathbf n)$ of `README.md#04-zero-sum` is a max over $(\psi,g)$; the argument does not need that this max is attained, since it can be run pointwise in $(\psi,g)$ (see (e)).

**(b) $\Psi_1$ is a nonzero multiple of $|T\rangle$.** With $|\pm\rangle=(|0\rangle\pm|1\rangle)/\sqrt2$:
$\Psi_1=\tfrac{(1+\omega)+(1-\omega)}{\sqrt2}|0\rangle+\tfrac{(1+\omega)-(1-\omega)}{\sqrt2}|1\rangle=\sqrt2\,|0\rangle+\sqrt2\,\omega|1\rangle=\sqrt2\,(|0\rangle+\omega|1\rangle)$.
With unnormalized $|\pm\rangle=|0\rangle\pm|1\rangle$ one gets $2(|0\rangle+\omega|1\rangle)$. Either way a nonzero multiple of $|T\rangle=|0\rangle+e^{i\pi/4}|1\rangle$ as defined in S42260, with $\omega=e^{i\pi/4}$ in both cards. Hence $\Psi_1^{\otimes k}=\lambda|T\rangle^{\otimes k}$ with $\lambda\ne0$, and $(\langle\phi|\otimes I)C(\Psi_1^{\otimes k}\otimes|0\rangle^{\otimes a})=\lambda\,(\langle\phi|\otimes I)C(|T\rangle^{\otimes k}\otimes|0\rangle^{\otimes a})$. Since S42260 defines images up to proportionality ($\psi\propto\dots$), the two sets of images are equal as sets, not only up to scalars. Correct.

**(c) $\pi(1^k)\le\lfloor k/2\rfloor$.** A nonempty $S$ with signs and $\sum_{j\in S}\varepsilon_j=0$ has as many $+1$ as $-1$ signs, so $|S|$ is even and positive, hence $|S|\ge2$. Pairwise disjoint such sets inside $\{1,\dots,k\}$ number at most $k/2$, hence at most $\lfloor k/2\rfloor$. Correct (equality via disjoint pairs, not needed).

**(d) The case $k=0$.** S42098 is stated only for $\mathbf n\in\mathbb Z_{\ge1}^m$ (and the hypothesis of S42099 only for $k\ge1$), so $k=0$ needs its own argument, which the card gives. An image of $|T\rangle^{\otimes0}$ is $(\langle\phi|\otimes I)C|0\rangle^{\otimes a}$. $C|0\rangle^{\otimes a}$ is a stabilizer state; writing $\langle\phi|=\langle0\cdots0|V$ with $V$ Clifford, $(V\otimes I)C|0\rangle^{\otimes a}$ is a stabilizer state, and projecting part of a stabilizer state onto a computational basis outcome gives zero or (a multiple of) a stabilizer state. A nonzero stabilizer state has affine support (Dehaene and De Moor), so $\mathrm{supp}\,\psi=P$ and $B=P$ gives cost $0=\lfloor0/2\rfloor$. Correct; the two standard facts used are textbook and fine to cite without a card.

**(e) Assembly, and nothing else assumed.** Fix $k\ge1$, an image $\psi\ne0$ of $|T\rangle^{\otimes k}$ and $g\in\mathrm{supp}\,\psi$. By (b), $\psi$ is an image of $\Psi_{(1^k)}$, so ZSP at $(1^k)$ gives $B\ni g$, $B\subseteq\mathrm{supp}\,\psi$ with $\dim P-\dim B\le\pi(1^k)\le\lfloor k/2\rfloor$ by (c). With (d) this is S42094 for all $k\ge0$. The proof uses only the hypothesis at $(1^k)$, the definition from S42260, and the two standard facts in (d). The mentions of S42100 and of the pairing induction in the Description and in `README.md#04-zero-sum` are context, not premises. The front matter (`assumes: [S42098]`, `concludes: [S42094]`, `uses: [S42260]`) matches.

### 3. Issues

- None in the mathematics.
- Bookkeeping (not a gap): the `proofs` pointer and the Evidence line are `attacks/auto-S42094-half-pairing/README.md#04-zero-sum`, but `README.md` has no section with that anchor; Lemma Z is in `attacks/auto-S42094-half-pairing/README.md#04-zero-sum`, which the README names in its Run 23 entry. The coordinator may want the pointer changed to `attacks/auto-S42094-half-pairing/README.md#lemma-z-zsp-implies-half` (or similar).
- Bookkeeping: the dossier of S42099 is not built yet in this worktree; a rebuild will create it.

### 4. Verdict

The Statement of S42099 is proved by Lemma Z together with the $k=0$ remark of the card's Description.

Verdict: Correct

# 08-referee-s42100

## Referee report on S42100

Referee: fresh-context agent, 2026-12-02, not the prover. Card: `ledger/cards/S42100-ZSP-holds-for-small-products-of-fused-T-states.md`.

Read: the card; `README.md#06-zsp-computation`; `README.md#04-zero-sum` (Definitions); `half_gen.py`; `../auto-S42094-half-cost/half_cost.py`; the four logs; the cards S42095, S42260 (via the dossier of S42094; the S42260 definition is quoted there) and S42098; Lemmas 1 to 5 of `../auto-S42094-half-cost/README.md#01-half-k6`. The dossier `ledger/dossiers/dossier-S42100.md` does not exist in this worktree (no rebuild since the card was added). I did not run the script.

### Summary

The reduction (Lemmas 1', 2', 3') is sound, the script implements it correctly with exact arithmetic, `zero_sum_packing` computes $\pi$ as defined in S42098, and the logs cover exactly the three ranges of the Statement with cost $=\pi$ in every line. Two independent code paths (factor table from `psi_n_amps` versus the $T,R$ table) give identical zero-set counts and histograms on every overlapping multiset, and the $(1^k)$ rows reproduce the refereed `half_cost.log` of S42095. Only bookkeeping and wording remarks.

### Check 1: Lemmas 1-3 of S42095 for a general product vector Psi

- Lemma 1'. By S42260 an image is $\psi\propto(\langle\phi|\otimes I)C(\Psi\otimes|0\rangle^{\otimes a})$, so $\psi(z)=\sum_x\Psi(x)S(x,z)$ with $S(x,z)=(\langle\phi|\otimes\langle z|)C|x,0^a\rangle$, a stabilizer tensor. The standard-form argument of Lemma 1 (affine support of $S$, split into fibre $u$ and $z$, the $z$-only factors into $\kappa$, cross terms into $\nu$, odd part of the $\mathbb Z_4$ form into $l$, basis change $u\mapsto Au$) acts on $S$ only; $\Psi(x)$ is a fixed weight evaluated at $x=a(z)+Eu$. So $F_\Psi(a,\nu)=\sum_u\Psi(a+Eu)i^{l\cdot u}(-1)^{q(u)+\nu\cdot u}$. Correct. Values $l_j\in\{2,3\}$ and diagonal terms of $q$ are absorbed into $\nu$, as in S42095.
- Lemma 2' is about sets and affine maps only, and the hull step (intersect $B'$ with $P$) does not see $\Psi$. Correct.
- Lemma 3'. Substituting $u\mapsto u\oplus v$: $\Psi(a+E(u\oplus v))=\Psi((a+Ev)+Eu)$ because $E$ is $\mathbb F_2$-linear; the phase bookkeeping is identical to Lemma 3. So $Z$ is $\Gamma=\{(Ev,Mv)\}$-invariant, and $R=\{a_J=0\}$ meets each orbit once. Correct.
- Nondegeneracy: $\Psi_n(0),\Psi_n(1)\ne0$ (since $|1+\omega|\ne|1-\omega|$), hence by Parseval $\sum_\nu|F(a,\nu)|^2=2^d\sum_u|\Psi(a+Eu)|^2>0$, so $F_\Psi\not\equiv0$. Not needed for the bound, but it means the "1 zero set" lines really are $Z=\emptyset$, i.e. full support, as the Description says.

Conclusion: $c(\mathbf n)\le\max_{(E,l,q)}\max_{g\in G\cap R}c_g(G\cap R;R)$, the quantity computed.

### Check 2: the script half_gen.py

- `mul` is multiplication in $\mathbb Z[\omega]/(\omega^4+1)$ (sign $-1$ when $i+j\ge4$); `times_w` maps $(x_0,x_1,x_2,x_3)\mapsto(-x_3,x_0,x_1,x_2)$, multiplication by $\omega$. Correct.
- `psi_n_amps`: $p=(1+\omega)^n$, $q=(1-\omega)^n$, returns $(p+q,p-q)$, the amplitudes of $\Psi_n$ at $0,1$ up to the common factor $1/\sqrt2$ per factor (a global scalar). Checked: $n=1$ gives $(2,2\omega)\propto|T\rangle$; $n=2$ gives $(2+2i,4\omega)=2\sqrt2\omega(1,\sqrt2)\propto|R\rangle$, consistent with `R1` $=\omega-\omega^3=\sqrt2$.
- `run_factors` builds $\Psi(y)=\prod_j\Psi_{n_j}(y_j)$ with bit $j$ of $y$ = coordinate $j$, the same convention as the subspace enumeration. Overflow: coefficients at most about $2^{35}$ after the transform, far inside int64.
- `zero_masks`: $Y=$ rep $\oplus Eu$ is $a+Eu$ with $a\in R$; exponent $e=(2\,|l\wedge u|+4q(u))\bmod8$, where $|l\wedge u|$ is the integer $l\cdot u$, gives $\omega^e=i^{l\cdot u}(-1)^{q(u)}$; `Psi8[Y, e]` $=\Psi(a+Eu)\omega^e$ as a 4-vector; all $l\in\{0,1\}^d$ and all $2^{\binom d2}$ forms $q$ (XOR of chosen $u_iu_j$) are enumerated; the Walsh transform in $u$ (natural order) supplies $(-1)^{\nu\cdot u}$; a point is a zero iff all four channels vanish, exact since $1,\omega,\omega^2,\omega^3$ are $\mathbb Q$-independent. The quotient index $r\mid\nu\ll(k-d)$ is a linear coordinate system on $R$. This mirrors the refereed `half_cost.zero_masks` line by line, with $\omega^{|a+Eu|}$ replaced by the table lookup. Case $d=0$ handled.
- `rref_subspaces` (one basis per subspace, all $d$), `pivots`, `wht`, `make_tables`, `cost_mask` (complete functional search, Lemma 4) are reused unchanged from S42095. Cap `cmax=4`: a cost above $4$ would print as $5\ne\pi$ and be flagged; in `half_gen_TR6.log` all maxima are $\le3$.
- Mode `--psi m nmax` loops over `combinations_with_replacement(range(1, nmax+1), m)`, all multisets; the factor order does not matter (a qubit permutation is Clifford, and all subspaces are enumerated without symmetry reduction). Mode `mmax` runs `run(m-b, b)` for all $b\le m\le6$, i.e. all of $\{1,2\}^m$ up to order.

### Check 3: zero_sum_packing

`zs` = nonempty bitmasks $S$ for which some sign vector gives $\sum_{j\in S}\pm n_j=0$; `best(avail)` is the exhaustive maximum of $1+$`best(avail \ S)` over $S\in$ `zs` inside `avail`, or $0$. This is exactly $\pi(\mathbf n)$ of S42098 / `README.md#04-zero-sum`. Spot checks against the logs: $(1,2,4)\to0$, $(2,3,5)\to1$, $(1,1,1,3)\to1$, $(1,1,1,2,4)\to1$, $(1,1,1,2,3)\to2$ ($\{1,1\},\{1,2,3\}$), $(1,2,2,3,4)\to2$, $(1,2,3,4,5)\to1$, $(2,3,4,4,5)\to2$; all agree.

### Check 4: logs and hand values

- Coverage: `half_gen_psi3.log` has $165=\binom{11}3$ lines, $(1,1,1)$ to $(9,9,9)$; `half_gen_psi4.log` $70=\binom84$; `half_gen_psi5.log` $126=\binom95$; `half_gen_TR6.log` all $(a,b)$ with $1\le a+b\le6$ (27 lines). These are exactly ranges 1, 2, 3 of the Statement. Each run ends with `exit 0`.
- No line in the three `--psi` logs carries a flag; in each, max cost $=$ zero-sum packing.
- Cross-checks: the $(1^k)$ lines reproduce `half_cost.log` of S42095 ($k=4$: 55 sets, $\{0{:}1,1{:}36,2{:}18\}$; $k=5$: 348; $k=6$: 10323, $\{1{:}3206,2{:}6250,3{:}866\}$). Every $\{1,2\}$-multiset in the psi logs matches the TR6 line with the same $(a,b)$ in count and histogram: $(1,1,2)$ 9; $(1^3,2)$ 27; $(1^2,2^2)$ 39; $(1,2^3)$ 6; $(2^4)$ 14; $(1^4,2)$ 385; $(1^3,2^2)$ 252; $(1^2,2^3)$ 220; $(1,2^4)$ 43; $(2^5)$ 89. This independently confirms `psi_n_amps` against the hand-built $T,R$ table.
- Range 3, by hand, with $a$ ones and $b$ twos: a zero-sum set has size $\ge2$; $\{1,2\}$ is not zero-sum; $\{1,1,2\}$ is. Values: $(1),(2),(1,2)$: 0. $(1^2),(2^2)$: 1. Every $m=3$ case: 1. $(1^4),(1^2,2^2),(2^4)$: 2; $(1^3,2),(1,2^3)$: 1. $m=5$: 2 in all six cases (three sets would need six elements). $m=6$: 3 iff $a,b$ both even (only all-pairs packings reach 3), else 2. TR6 maxima line by line: 0,0,1,0,1,1,1,1,1,2,1,2,1,2,2,2,2,2,2,2,3,2,3,2,3,2,3. All 27 agree.
- The hand list in `README.md#06-zsp-computation` agrees with this except that it omits the two $m=2$ cases $(1^2)$ and $(2^2)$, where $\pi=1$ and the log shows cost 1 (omission, no disagreement).

### Issues

None major. Minor:
1. The `proofs` pointer and Evidence cite `attacks/auto-S42094-half-pairing/README.md#06-zsp-computation`, but that README has no such section; the material is in `README.md#06-zsp-computation` (same remark as in `referees.md#07-referee-s42099`). Point to the file, or fold it into the README.
2. The hand list in `README.md#06-zsp-computation` omits $(1^2)$ and $(2^2)$ ($\pi=1$).
3. Wording of the "Moreover" sentence: "the cost of the support in the quotient" means $c_g(G\cap R;R)$, relative to the ambient $R$, not to the hull of $G\cap R$. The computed maximum is in this sense; it is an upper bound for $c(\mathbf n)$, and the card does not claim $c(\mathbf n)=\pi(\mathbf n)$. Saying "relative to the quotient $R$" in the Description would remove the ambiguity.
4. `half_gen.py` imports via the relative path `attacks/auto-S42094-half-cost`, so it must be run from the repository root (as the logs indicate it was).

### Verdict

The Statement (ZSP for the three ranges, and the computed maximum equal to $\pi(\mathbf n)$ in each case) is established by Lemmas 1' to 3' and the logged computation.

Verdict: Correct
