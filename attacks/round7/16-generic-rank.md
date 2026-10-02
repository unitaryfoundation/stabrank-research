# Route R16: the generic stabilizer rank $\chi_m=S(m)$ --- pushing the exponent below $1/2$

**Summary (updated continuously).**

*Status: complete for round 7. Record: $c_{\mathrm{sym}}\le0.4426837$.*

0. **NEW RECORD (Proved, machine-certified). $S(13)\le54$, hence**
   $$c_{\mathrm{sym}}\ \le\ \tfrac1{13}\log_2 54\ =\ 0.4426837,$$
   i.e. $\chi_m\le54^{\lceil m/13\rceil}\le54\cdot2^{0.44269m}$ for every $m$, so
   $$\chi(\phi^{\otimes m})\le54\cdot2^{0.44269m}\ \text{ for every single-qubit }\phi,\qquad
   \chi(D^n_k)\le54\cdot2^{0.44269n}\ \text{ for every }k,$$
   and the same for every permutation-symmetric state. This improves the exponent $1/2$ of
   Lovitz--Steffan Prop. 5.2 and round 6's $0.49542$ ($S(10)\le31$); the brief's $0.49812$ was
   not the round-6 record (see item 1).
   The certificate is $54$ stabilizer states on $13$ qubits all invariant under one fixed
   $S_5\times S_5\times S_3$ (`data/r16_g5-5-3.npz`), i.e. $54$ kernels on the $6\times6\times4$
   block-weight grid.

0b. **The winning family and the full table (all machine-certified).** Fix a partition of
   $[m]$ into blocks and search only $S_{B_1}\times\dots\times S_{B_t}$-invariant stabilizer
   states, i.e. work on the block-weight **grid** $\prod_j(b_j+1)$ instead of $\mathbb C^{2^m}$
   (\S1.9). Blocks of size $\le5$ are the "complete" ones. Best profile found per $m$:

   | $m$ | $7$ | $8$ | $9$ | $10$ | $11$ | $12$ | $13$ | $14$ | $15$ |
   |---|---|---|---|---|---|---|---|---|---|
   | $S(m)\le$ | $12$ | $15$ | $18$ | $\mathbf{24}$ | $36$ | $45$ | $\mathbf{54}$ | $86$ | $(147)$ |
   | profile | --- | $(5,3)$ | $(5,4)$ | $(5,3,2)$ | $(5,5,1)$ | $(5,5,2)$ | $(5,5,3)$ | $(5,5,4)$ | $(5,5,5)$ |
   | $\frac1m\log_2S(m)$ | $.5121$ | $.4884$ | $.4633$ | $\mathbf{.4585}$ | $.4700$ | $.4577$ | $\mathbf{.44268}$ | $.4590$ | $(.4800)$ |

   (round 5/6 had $13,18,24,31$ at $m=7,8,9,10$ and $63$ at $m=12$.) The $m=14,15$ entries are
   clearly search-limited (greedy starts $\sim110$ and $\sim149$; at $m=15$ the search was still
   improving when stopped and its certificate is **unverified**), so the table is *not* evidence
   that the exponent turns around after $m=13$. The envelope
   $\min_{m'\le m}\frac1{m'}\log_2S(m')$ is $.5000,.4884,.4633,.4585,.4585,.4577,\mathbf{.44268}$
   for $m=7,\dots,13$.

1. **Bookkeeping correction (Proved, from round 6's own files).** The round-7 brief states the
   record exponent as $0.49812$ (from $S(12)\le63$). That is not the record: round 6's
   `05-computation.md` already has $S(10)\le31$, and $\tfrac1{10}\log_2 31=0.495420<0.498124$.
   Since $S$ is genuinely submultiplicative ($S(a+b)\le S(a)S(b)$, see Fact SM below), the
   record exponent entering round 7 is
   $$c_{\mathrm{sym}}\ \le\ \tfrac1{10}\log_2 31\ =\ 0.4954200,$$
   i.e. $\chi(\phi^{\otimes m})\le 31^{m/10}=2^{0.49542m}$ for every single-qubit $\phi$ and
   $\chi(D^n_k)\le2^{0.49542n}$ for every $k$. The $m=12$ value $63$ is *worse* than what
   $S(10)\le31$ already gives at $m=12$ in the limit sense; it only matters if it can be pushed
   below $2^{0.49542\cdot12}=61.63$, i.e. to $S(12)\le61$.

(Everything below is labelled Proved / Sketch / Conjecture / Refuted; every computation names a
script under `scripts/r16_*.py` and a log under `attacks/round7/logs/`.)

## 0. Notation and standing facts

$\mathcal S_m$ = stabilizer states on $m$ qubits up to scalar. $\mathrm{Sym}_m=\mathrm{span}(D^m_0,\dots,D^m_m)$,
$\dim=m+1$. $S(m)=\chi_m$ = least $r$ with $\mathrm{Sym}_m\subseteq\mathrm{span}(s_1,\dots,s_r)$,
$s_i\in\mathcal S_m$ (Lovitz--Steffan, arXiv:2110.07781, Prop. 5.3 + Fact 5.1).
$\phi_z=\ket0+z\ket1$, $\phi_z^{\otimes m}(x)=z^{|x|}$.

**Fact SM (Proved; folklore, LS Prop. 5.3 + BSS).** $S(a+b)\le S(a)S(b)$.
*Proof.* $\mathrm{Sym}_{a+b}\subseteq\mathrm{Sym}_a\otimes\mathrm{Sym}_b$ (a fully symmetric state is in
particular $S_a\times S_b$-invariant); if $\mathrm{Sym}_a\subseteq\mathrm{span}(s_i)$ and
$\mathrm{Sym}_b\subseteq\mathrm{span}(t_j)$ then $\mathrm{Sym}_a\otimes\mathrm{Sym}_b\subseteq\mathrm{span}(s_i\otimes t_j)$
and $s_i\otimes t_j$ is a stabilizer state. $\square$
Hence by Fekete $c_{\mathrm{sym}}:=\lim_m\frac1m\log_2S(m)=\inf_m\frac1m\log_2S(m)$, and **every**
single $m$ with a good construction improves the asymptotic exponent. (The brief's worry that
"$S(m_1+m_2)\le S(m_1)S(m_2)$ is FALSE in general" is unfounded: it is true, and it is the
inequality that matters. What is *not* available is a reverse inequality.)

**Fact LB (Proved, LS §5 + Mehraban--Tahmasbi).** $S(m)\ge m+1$ and $S(m)\ge\chi(\ket T^{\otimes m})=\tilde\Omega(m^2)$.

**Attribution (round 6 C7--C9).** $S(m)$ is LS's generic stabilizer rank $\chi_m$; $\chi_m=O(2^{m/2})$
is LS Prop. 5.2 (from QPG Thm. 2 on equatorial states); the spanning characterisation is LS Prop. 5.3;
$\chi_m\ge m+1$ is LS §5; $\chi^{\mathbb R}_m\le2\chi_m$ is LS Prop. 5.4; $\chi_m\le r(m+1)$ from $m+1$
non-collinear $\psi_i$ with $\chi(\psi_i^{\otimes m})\le r$ is LS Prop. 5.5. Any record claim must be
phrased as *improving the exponent $1/2$ of LS Prop. 5.2*, not as a first uniform bound. For
$\ket T$ alone QPG already have $2^{0.3963m}$ ($\alpha=\log_2 3/4$), far better.

## 1. Log of work

### 1.1 The dictionary (Proved that every atom is a stabilizer state)

`scripts/r16_symstab.py` computes the **symmetric stabilizer states on $b$ qubits** exhaustively.
An $S_b$-invariant stabilizer state has $S_b$-invariant affine support, and the $S_b$-invariant
affine subspaces of $\mathbb F_2^b$ are exactly $\{0\},\{1^b\},\{0,1^b\},E$ (even weight),
$O$ (odd weight), $\mathbb F_2^b$ (the $S_b$-submodules of $\mathbb F_2^b$ are $0,\langle1^b\rangle,E,V$,
and an invariant coset $v+U$ needs $v+\sigma v\in U$ for all $\sigma$). Enumerating all
$\mu_4$-valued functions constant on the weight levels of each support and testing with
`dicke_common.is_stabilizer` gives, for every $b\ge3$,
$$|F_b|=18,\qquad \dim\mathrm{span}(F_b)=\min(b+1,6)$$
(log `logs/r16_symstab.log`; cross-checked against the full stabilizer enumeration for $b\le4$,
where it returns $6,15,18,18$ --- exactly the counts obtained by filtering `dtop_common.all_stab`).
This re-derives round 6's $\dim V_b=6$ for $b\ge5$.

**The atoms.** For $B\subseteq[m]$, $|B|=b_1$, $b_2=m-b_1$, $n_1=|x\wedge B|$, $n_2=|x\wedge B^c|$,
$$a_{B,K}(x)=K(n_1,n_2),\qquad K(n_1,n_2)=f(n_1)\,g(n_2)\,(-1)^{e\,n_1n_2}\,\mathbf 1[n_1+n_2\equiv\epsilon],$$
$f\in F_{b_1}$, $g\in F_{b_2}$, $e\in\{0,1\}$, parity condition optional.
**(Proved)** every $a_{B,K}$ is a stabilizer state: the support is the intersection of the affine
sets $\mathrm{supp}(f)\times\mathrm{supp}(g)$ and $\{|x|\equiv\epsilon\}$, hence affine; the phase is
$i^{\mathrm{linear}}(-1)^{\mathrm{quadratic}}$ because $n_1n_2=\sum_{i\in B,j\notin B}x_ix_j$ and
$\binom{n_1}2=e_2(x_B)$ are $\mathbb F_2$-quadratic. Spot-checked with `is_stabilizer` on random
samples (`scripts/r16_test.py`, log `logs/r16_test8.log`, $0$ failures in $300$), and **every term
of every certificate below is checked individually**.
This dictionary strictly contains round 5/6's (products $f\otimes g$ of symmetric stabilizer states
over a bipartition); the cross term $(-1)^{n_1n_2}$ and the global parity restriction are new here.

**Fast correlation (the reason the search is $100\times$ faster than round 6's).** With
$z_j=e^{2\pi i/(b_j+1)}$,
$$\langle a_{B,K},v\rangle=\frac1{(b_1{+}1)(b_2{+}1)}\sum_{a_1,a_2}\hat K(a_1,a_2)\,\Psi_{a_1,a_2}(B),
\qquad \Psi_{a_1,a_2}(B)=\sum_x v(x)z_1^{a_1|x\wedge B|}z_2^{a_2|x\wedge B^c|},$$
and $\Psi_{a_1,a_2}$ is a tensor-product (butterfly) transform of $v$, computable for **all** $2^m$
subsets $B$ at once in $O(m2^m)$. All factors have modulus $1$, so there is no cancellation.
Total: all $\sim2.4\cdot10^5$ atoms at $m=10$ correlated with one vector in $<0.01$ s
(verified against brute force to $8\cdot10^{-15}$, `logs/r16_test8.log`).

### 1.2 The parity decomposition (Proved)

$P_\epsilon=\tfrac12(I+(-1)^\epsilon Z^{\otimes m})$ is the projector onto the weight-parity-$\epsilon$
subspace; it is $\tfrac12(I\pm g)$ for the Pauli $g=Z^{\otimes m}$, so it maps every stabilizer state
to a stabilizer state or to $0$. Writing $\mathrm{Sym}^\epsilon_m=P_\epsilon\mathrm{Sym}_m=
\mathrm{span}\{D^m_k:k\equiv\epsilon\}$ and $S^\epsilon(m)$ for its spanning number:
$$\max\big(S^{0}(m),S^{1}(m)\big)\ \le\ S(m)\ \le\ S^{0}(m)+S^{1}(m).$$
*Proof.* If $\mathrm{Sym}_m\subseteq\mathrm{span}(s_i)$ then $\mathrm{Sym}^\epsilon_m=P_\epsilon\mathrm{Sym}_m
\subseteq\mathrm{span}(P_\epsilon s_i)$ and each $P_\epsilon s_i$ is a stabilizer state or $0$; conversely
the union of spanning sets for the two parts spans $\mathrm{Sym}_m$. $\square$
The two sub-problems have targets of dimension $\lfloor m/2\rfloor+1$ and $\lceil m/2\rceil$ instead
of $m+1$, which makes them much easier to search (`scripts/r16_span4.py`).

### 1.3 What the search is

By LS Prop. 5.3 / round 6 Theorem A the task is: **minimise the number of stabilizer states whose
span contains the $(m{+}1)$-dimensional $\mathrm{Sym}_m$.** The greedy criterion used is the exact
"subspace" one: with $\Sigma=\mathrm{span}(S)$ and $W$ an orthonormal basis of
$P_{\Sigma^\perp}\mathrm{Sym}_m$, the gain of an atom $a$ is $\|W^*a\|^2/\|a\|^2\in[0,1]$; it is $0$
exactly when $a\in\Sigma$ and $1$ exactly when the residual of $a$ lies in the missing symmetric
directions, and the missing dimension drops by one precisely when the gain is $1$.
Local search: ruin-and-recreate (drop $k$ atoms, jittered greedy re-completion, prune), accepting
non-worsening moves and one-worse moves with probability $1/4$, kicking back to the global best on
stagnation (`scripts/r16_span3.py`).

### 1.4 Validation against the known values

$S(3)=4$, $S(4)=5$, $S(5)=6$ and $S(6)=8$ (the only exactly known values, round 5/6) are all
reproduced by the new search in under a second, and $S(6)=8$ is matched exactly by the $(3,3)$
grid --- which is the validation that the machinery is correct. Every improved value is in the
table in the summary block above.

### 1.5 The $X^{\otimes m}$ refinement (Proved)

For **even** $m$ the two Paulis $Z^{\otimes m}$ and $X^{\otimes m}$ commute and both preserve
$\mathrm{Sym}_m$: $Z^{\otimes m}D^m_k=(-1)^kD^m_k$ and $X^{\otimes m}D^m_k=D^m_{m-k}$. Projecting a
stabilizer state onto a Pauli eigenspace gives a stabilizer state or $0$ (it is a postselected
Pauli measurement; concretely, $\tfrac12(1+Z^{\otimes m})$ restricts the affine support to the
even-weight coset and keeps the quadratic phase). Hence $\mathrm{Sym}_m$ splits into the four joint
eigenspaces
$$\mathrm{Sym}_m^{\epsilon,s}=\mathrm{span}\{D^m_k+sD^m_{m-k}:k\equiv\epsilon\ (2)\},\qquad
\epsilon,s\in\{0,1\}\times\{\pm\},$$
of dimensions summing to $m+1$ and each about $(m+1)/4$, and
$$S(m)\ \le\ \sum_{\epsilon,s}S\big(\mathrm{Sym}_m^{\epsilon,s}\big).$$
(`scripts/r16_span5.py`, spec `zx:eps,s`.) **Caveat found in practice:** splitting forces each part
to pay for its *own* garbage directions, and the garbage is the dominant cost, so the split is a
useful *alternative* search landscape rather than an automatic win --- see the data below.

### 1.6 Why the enriched dictionary wins (Proved; this is the mechanism)

Fix a bipartition and let $\{f_i\}$, $\{g_j\}$ be bases of $\mathrm{Sym}_{b_1},\mathrm{Sym}_{b_2}$ made of
*symmetric* stabilizer states (these exist for $b\le5$, where $S(b)=b+1$). Round 5/6's 2-block
dictionary was $\{f_i\otimes g_j\}$; the target $\mathrm{Sym}_m$ generically has all
$(b_1{+}1)(b_2{+}1)$ coordinates nonzero in that basis, so **no proper subset of the products can
work** --- the plain tensor bound $S(a+b)\le S(a)S(b)$ is exactly what products give. The two new
kernel features are each a *several-products-for-one* trade:
$$\mathbf 1[n_1+n_2\equiv\epsilon]\,f(n_1)g(n_2)=\tfrac12\big(f\otimes g\pm(\sigma f)\otimes(\sigma g)\big),
\qquad \sigma h:=(-1)^{n}h,$$
a **rank-$2$** element of the product dictionary that is a *single* stabilizer state, and
$$(-1)^{n_1n_2}f(n_1)g(n_2)=\tfrac12\big[(1+\sigma)f\big]\otimes g+\tfrac12\big[(1-\sigma)f\big]\otimes(\sigma g),$$
a **rank-$\le4$** element that is again a single stabilizer state. Round 6's $S(6)=8$ identity
$u_A+u_B=2(D^6_1-D^6_5)$ is the $\epsilon$-trick with $b_1=b_2=3$. So the dictionary used here
contains, for every bipartition, single stabilizer states that are nontrivial combinations of
$2$ resp. up to $4$ products, and that is exactly where the improvement over $S(a)S(b)$ comes from.
The same trade is available for every pair of blocks of a $t$-block partition
(`scripts/r16_mb.py`). One warning about the $t$-block case: turning **all** cross terms on is
*cheap*, not expensive, because
$$\sum_{j<l}n_jn_l=\binom{|x|}2-\sum_j\binom{n_j}2 \pmod 2,\qquad
(-1)^{\binom w2}=\tfrac{1-i}2 i^{w}+\tfrac{1+i}2(-i)^{w},$$
so the all-cross state is only a combination of $2$ products (the global mod-$4$ sieve times block
sieves). It is the *partial* cross patterns (e.g. a perfect matching of blocks) that are genuinely
high product-rank, which is why the multi-block dictionary must range over all $e_{jl}$.


### 1.7 Parity split at $m=10$: tested, NOT a win (machine)

`scripts/r16_span4.py` / `scripts/r16_span5.py` (same algorithm, general target spec) on the two $Z^{\otimes10}$ parity parts of
$\mathrm{Sym}_{10}$, over the same 2-block dictionary:
$$S(\mathrm{Sym}^{\mathrm{even}}_{10})\le14\quad(\text{target dim }6),\qquad
S(\mathrm{Sym}^{\mathrm{odd}}_{10})\le17\quad(\text{target dim }5),$$
(logs `logs/r16_m10_even.log`, `logs/r16_m10_odd.log`; certificates
`data/r16_m10_even.npz`, `data/r16_m10_odd.npz`). Their union has $31>27$ states, so the
parity decomposition is **worse** than searching $\mathrm{Sym}_{10}$ directly.
**Reason (Conjecture, but strongly indicated):** in $S(m)=(m+1)+\mathcal D(m)$ the cost is
dominated by the garbage dimension $\mathcal D$, and splitting forces each part to buy its own
garbage; at $m=10$, $\mathcal D(10)\le16$ for the whole space but $\mathcal D^{\rm ev}\le8$ and
$\mathcal D^{\rm od}\le12$ separately, i.e. $8+12>16$. The same objection applies a fortiori to
the four-way $ZX$ split, which is therefore not pursued.

### 1.8 A practical floor to respect (Proved)

$S(m)\ge\chi(\ket T^{\otimes m})$ (LS §5). Qassim--Pashayan--Gosset's best magic-state
construction gives $\chi(\ket T^{\otimes m})\le2^{0.3963m}$. Hence **any proof of
$c_{\mathrm{sym}}<0.3963$ would automatically beat the best published magic-state upper bound**,
so $0.3963$ is the level below which this route should not be expected to go without a genuinely
new idea. Everything between $0.3963$ and $1/2$ is, a priori, available; round 6 stood at
$0.49542$ and R16 reaches $0.44269$ --- **four fifths of the way** from $0.5$ to the magic-state
exponent $0.3963$.

### 1.9 The block-grid reduction --- the right way to run this search (Proved)

**Lemma (Proved; round 6's encoding, used systematically here).** Fix a partition
$[m]=B_1\sqcup\dots\sqcup B_t$ and let $\mathcal G$ be the space of
$S_{B_1}\times\dots\times S_{B_t}$-invariant functions on $\mathbb F_2^m$. Evaluation at the block
weights is a linear isomorphism $\mathcal G\to\mathbb C^{\prod_j(b_j+1)}$, and $\mathrm{Sym}_m\subseteq\mathcal G$
with $D^m_k\mapsto\mathbf 1[\sum_jn_j=k]$. Hence a family of invariant stabilizer states spans
$\mathrm{Sym}_m$ **iff** their grid vectors span the grid image of $\mathrm{Sym}_m$. Weighting the grid by
$\sqrt{\mu(\vec n)}$, $\mu(\vec n)=\prod_j\binom{b_j}{n_j}$, makes the grid geometry agree with that
of $\mathbb C^{2^m}$ exactly.

So for blocks of size $5$ the whole problem lives in dimension $6^t$, not $2^{5t}$:
$36$ instead of $2^{10}$, $216$ instead of $2^{15}$, $1296$ instead of $2^{20}$
(`scripts/r16_grid.py`; `scripts/r16_gridexpand.py` expands a grid certificate back to
$\mathbb C^{2^m}$ for the two certifiers).

**Result (machine).** The single bipartition $(5,5)$ at $m=10$ has only $540$ kernels; greedy
finds $27$ immediately and $8000$ ruin-and-recreate iterations never improve on it
(`logs/r16_g55.log`); the full multi-bipartition search in $\mathbb C^{2^{10}}$ (a $2.4\cdot10^5$-atom
dictionary, hours of local search) also stops at $27$. So $27$ is almost certainly the optimum of
the **two-block** class at $m=10$. But **three blocks do much better**: the single partition
$(5,3,2)$ reaches $24$ in seconds, twice from independent seeds (`logs/r16_gs89.log`,
`logs/r16_gs2.log`), and $(5,5,3)$ at $m=13$ reaches $54$. *The number of blocks, not the size of
the search, was the binding constraint on rounds 5 and 6.*


### 1.10a Four blocks: blocked by the kernel count, not by mathematics (machine, Refuted as run)

With $t=4$ the kernel family has $18^4\cdot2^{\binom42}\cdot3\approx2\cdot10^7$ members, so
`r16_mb.mb_kernels` falls back on a **random sample of $60\,000$** (a $0.3\%$ sample). Under that
handicap every four-block profile tried is *worse* than the three-block one at the same $m$
(`logs/r16_gs4.log`, `logs/r16_h4.log`):
$(5,3,2,1)$ at $m=11$ gives $42$ vs $36$ for $(5,5,1)$; $(5,5,1,1)$ at $m=12$ gives $45$, exactly
tying $(5,5,2)$; $(5,3,2,2)$ at $m=12$ gives $103$ vs $45$.
`scripts/r16_grid2.py` adds a **resampled** dictionary (redraw the $60\,000$ kernels periodically
and carry the current solution across) to widen the effective coverage; it does not rescue the
$t=4$ case in the time available. So: **four blocks are untested, not refuted** --- the obstacle
is purely the enumeration, and fixing it is item O1 of \S4. All records come from the *complete*
three-block families.

**Convergence checks (machine).** Seeded re-runs confirm the two key values are local optima of
their profiles: $(5,5,3)$ at $m=13$ stays at $54$ through $4206$ ruin-and-recreate iterations
seeded from the $54$-term solution (`logs/r16_h553.log`), and $(5,5,4)$ at $m=14$ stays at $86$
through a $600$ s seeded run (`logs/r16_h554.log`). $(5,3,2)$ at $m=10$ reached $24$ twice from
independent seeds.

### 1.10 $m=15$ with blocks $(5,5,5)$ (machine, `logs/r16_g555.log`)

The grid is $6^3=216$ and the **complete** deduped kernel set has $23\,544$ atoms (the full
$18^3\cdot2^3\cdot3$ family up to rays). Greedy alone gives $149$ and the local search reached
$143$ before being stopped, but only the $147$-term state was saved and exactly checked, so the
claim recorded is $S(15)\le147$ (**unverified**, $\tfrac1{15}\log_2147=0.47998$). This beats the tensor
bounds $S(10)S(5)$ and $S(5)^3=216$ but is far from the $m=13$ point --- and it was still
improving, so it is a *search* limit, not a mathematical one: the solution has $\sim147$ terms in a
$216$-dimensional grid, which is a much harder combinatorial optimisation than the $54$-term one at
$m=13$.

## 2. Certificates and how to check them

Every certificate is an `.npz` in `attacks/round7/data/` with a `vecs` array of shape
$(r,2^m)$ (the terms as dense vectors) and an `ids` array (dictionary coordinates).
Two independent checkers:

* `scripts/r16_verify.py m file.npz` --- floating point: `dicke_common.is_stabilizer` on every
  term, an **independent full** affine-support / $\mu_4$-amplitude check (`is_stabilizer` only
  samples $64$ support points), the singular values of the term matrix (linear independence), the
  least-squares residual of every Dicke layer, plus two controls (a random symmetric state must be
  in the span; a random vector of $\mathbb C^{2^m}$ must not).
* `scripts/r16_exact.py m file.npz` --- **exact over $\mathbb Q(i)$**: all entries are Gaussian
  integers and the Dicke layers are $0/1$, so "is $D^m_k$ in the span?" is a linear system over
  $\mathbb Q(i)$; solved by Gaussian elimination with `fractions.Fraction` pairs, with no floating
  point anywhere. The stabilizer property of each term is re-checked exactly (affine support by a
  full pairwise test, phase by GF(2) elimination for $\ell+2q$).

## 3. Verdict and open questions

**(a) What is proved.**

**Theorem R16 (Proved, machine-certified, checked exactly over $\mathbb Q(i)$).** There is an
explicit set of $54$ stabilizer states on $13$ qubits whose span contains $\mathrm{Sym}_{13}$.
Consequently, for the generic stabilizer rank $\chi_m=S(m)$ of Lovitz--Steffan,
$$\chi_m\ \le\ 54^{\lceil m/13\rceil}\ \le\ 54\cdot2^{0.4426837\,m}\qquad\text{for every }m,$$
hence for **every** single-qubit state $\phi$, every permutation-symmetric $m$-qubit $\psi$ and
every Dicke state,
$$\chi(\phi^{\otimes m})\le54\cdot2^{0.44269m},\qquad \chi(\psi)\le54\cdot2^{0.44269m},
\qquad \chi(D^n_k)\le54\cdot2^{0.44269n}.$$
*Ingredients:* $S(a+b)\le S(a)S(b)$ (Fact SM) gives the iteration; $S(m)\le S(m')$ for $m\le m'$
(contract with $\bra0$ on one qubit --- it maps $\mathrm{Sym}_{m'}$ onto $\mathrm{Sym}_{m'-1}$ and
stabilizer states to stabilizer states or $0$) covers the non-multiples of $13$.

This improves the exponent $1/2$ of \cite{LS} Prop. 5.2 (= \cite{QPG} Thm. 2 via \cite{LS}
Fact 5.1) and round 6's $0.49542$. For $\ket T$ alone it is **not** a record: \cite{QPG} have
$\chi(\ket T^{\otimes m})\le2^{0.3963m}$. The point of $\chi_m$ is uniformity over all $\phi$
and all symmetric states, and $0.44269$ is now within $0.047$ of the best magic-state exponent.

Secondary certified values: $S(10)\le24$ (exact over $\mathbb Q(i)$), $S(12)\le45$, $S(9)\le18$,
$S(8)\le15$, $S(7)\le12$, $S(14)\le86$ (all exact over $\mathbb Q(i)$ or $\mathbb Z[i]$).
$S(15)\le147$ is found but **not certified** and is not claimed.

**(b) Which side the evidence falls on (brief's sub-target 4).** The honest reading is *more
cautious than round 6's*. Round 6 recorded the envelope $\min_{m'\le m}\log_2S(m')/m'$ as "still
decreasing with no sign of a floor", and read that as weak evidence for $S(m)=2^{o(m)}$, i.e. for a
refutation of the magic-state conjecture. R16 shows that a large part of that decrease is
**search quality, not mathematics**: at the *same* $m=10$, enlarging the dictionary by two
elementary kernel features (a global parity restriction and a cross term) and using a
ruin-and-recreate local search took the value from round 6's $31$ (found in $4700$ s) to $27$
(found in $90$ s), and then simply allowing a **third block** took it to $24$ (found in seconds).
The exponent fell from $0.49542$ to $0.44269$ in one round with no new mathematics --- only a
richer dictionary and a cheaper encoding. Since every published number of this kind is a heuristic
upper bound over a block-structured dictionary, the decrease of the envelope carries **no**
information about $c_{\mathrm{sym}}$ until the per-$m$ searches are demonstrably converged.
Nothing here moves the needle on whether $c_{\mathrm{sym}}>0$; if anything it shows that round 6's
"the envelope is still decreasing, so maybe $S(m)=2^{o(m)}$" reasoning is not usable evidence.

**(c) The structural lesson.** A block of size $b$ is "complete" (its symmetric stabilizer states
span $\mathrm{Sym}_b$) **iff $b\le5$**: $|F_b|=18$ for every $b\ge3$ but $\dim\mathrm{span}F_b=6$
for $b\ge5$ (round 6's lemma, re-derived exhaustively here). Rounds 5 and 6 therefore worked with
*two* complete blocks, which caps $m$ at $10$. The decisive step in R16 is that **more blocks are
strictly better even at the same $m$**: at $m=10$, two blocks give $27$ and three give $24$; the
record comes from three blocks $(5,5,3)$ at $m=13$. The reason is \S1.6: each pair of blocks
contributes an independent cross term $(-1)^{n_jn_l}$, and each such term is a single stabilizer
state worth several products, so the number of "several-for-one" trades grows like $\binom t2$
while the grid only grows like $\prod(b_j+1)$. Four and five blocks are the obvious next step and
are *not* properly searched yet (the kernel count $18^t2^{\binom t2}3$ forced random sampling).

## 4. What a future round should do (concrete, in order of expected value)

**O1. More blocks, bigger $m$.** The single lesson of this route is that the number of blocks is
what matters: two blocks give $27$ at $m=10$, three give $24$ at $m=10$, $45$ at $m=12$ and $54$ at
$m=13$. Four and five blocks are *not yet properly searched* --- `r16_mb.mb_kernels` has to fall
back on random sampling there because the kernel count is $18^t\cdot2^{\binom t2}\cdot3$
($2\cdot10^7$ at $t=4$). A smarter enumeration (dedup the $18$ block states by their action rather
than by ray, or restrict the cross patterns to representatives of the $\mathrm{GL}$-orbit of
quadratic forms on $\mathbb F_2^t$) would make $t=4,5$ searchable, and the trend says that is where
the next factor is. Profiles to hit first: $(5,5,3,b)$ for $m=16,17,18$, $(5,5,5,3)$ at $m=18$.

**O2. Finish the search at $m=14,15$.** The entries $86$ and $147$ are greedy-limited: the grid is
$180$ and $216$ and the solutions have $86$/$147$ terms, so drop-$k$ local search with
$k\le\lceil r/6\rceil$ is too weak. Either seed from the $m=13$ solution tensored with $F_1,F_2$,
or use a better combinatorial optimiser (large-neighbourhood search, or an ILP on a pool of
candidate atoms harvested from many greedy runs).

**O3. Decide $S(10)$.** With three blocks $(5,3,2)$ the problem is $17\,316$ atoms in
$\mathbb C^{72}$ with an $11$-dimensional target, and $24$ is reached instantly and never beaten. A
matching **lower** bound would be the first exact value of $\chi_m$ above $m=6$. Dual form:
maximise $\dim U$ over $U\subseteq T^\perp$ such that $\{a_i:a_i\perp U\}$ spans $U^\perp$.

**O4. A provable family.** Everything here is a finite certificate. The paper-level question is
whether the $(5,5,3)$ solution has a description that generalises, with a provable count
$c\lambda^m$, $\lambda<2^{0.44269}$. The two structural features to look for are the parity masks
and the cross terms (\S1.6); `scripts/r16_analyse.py` and the saved kernels are the raw material.

**O5. Lower bounds.** Nothing in this route touches them. The only unconditional lower bound
remains $\max(m+1,\ \chi(\ket T^{\otimes m}))=\tilde\Omega(m^2)$.

## 5. Final certification log

**Everything reported is certified by an *independent, exact* structural test**, not a numerical
one (`scripts/r16_exact.py`): for each term, the support is checked to be affine by building the
span of a basis and comparing sets, the amplitudes are checked to have equal modulus and to be
$4$th roots of unity after dividing by the first, and the $\mu_4$ exponent is checked to be
$\ell(x)+2q(x)$ with $\ell$ affine-linear and $q$ quadratic by GF(2) elimination. Membership of
every Dicke layer is then checked **exactly**: for $m\le13$ by Gaussian elimination over
$\mathbb Q(i)$ with `fractions.Fraction`; for $m\ge14$ by solving an $r\times r$ subsystem exactly
over $\mathbb Q(i)$ and verifying the resulting coefficient vector against **all** $2^m$
coordinates by exact integer arithmetic in $\mathbb Z[i]$ (no floating point in the verdict).
`scripts/r16_verify.py` additionally reports the numerical residuals and the control.

| $m$ | certificate (invariance group) | terms | $\frac1m\log_2$ | exact check |
|---|---|---|---|---|
| $8$ | `data/r16_g5-3.npz` ($S_5\times S_3$) | $15$ | $.48836$ | `r16_exact_m8_5-3.log` |
| $9$ | `data/r16_g5-4.npz` ($S_5\times S_4$) | $18$ | $.46333$ | `r16_exact_m9_5-4.log` |
| $10$ | `data/r16_g5-3-2.npz` ($S_5\times S_3\times S_2$) | $24$ | $.45850$ | `r16_exact_m10_24.log` |
| $11$ | `data/r16_g5-5-1.npz` ($S_5\times S_5$) | $36$ | $.46999$ | `r16_exact_m11_5-5-1.log` |
| $12$ | `data/r16_g5-5-2.npz` ($S_5\times S_5\times S_2$) | $45$ | $.45765$ | `r16_exact_m12_45.log` |
| $\mathbf{13}$ | `data/r16_g5-5-3.npz` ($S_5\times S_5\times S_3$) | $\mathbf{54}$ | $\mathbf{.442684}$ | `r16_exact_m13_54.log` |
| $14$ | `data/r16_g5-5-4.npz` ($S_5\times S_5\times S_4$) | $86$ | $.45902$ | `r16_exact_m14_86.log` |
| $15$ | `data/r16_g555.npz` ($S_5^{\times3}$) | $147$ | $.47998$ | **not completed** --- see below |

Each also passes `r16_verify.py`: $0$ non-stabilizer terms, $0$ failures of the independent full
affine/$\mu_4$ test, full rank, max Dicke-layer residual $\le1.6\cdot10^{-13}$, and a **control**
random vector of $\mathbb C^{2^m}$ with residual $\ge0.98$.

**$S(15)\le147$ is NOT certified and is not claimed.** The terms all pass the exact stabilizer
test, but the exact span check was not completed within this round (the first attempt used a
rationalisation with denominator $2^{20}$, which is too coarse for a $147$-term representation;
the correct $r\times r$ exact solve is implemented but was not run to completion). It does not
matter: $\tfrac1{15}\log_2147=0.47998$ is far above the envelope, so the $m=15$ entry moves
nothing. Treat it as "found, unverified".

### Scripts

`r16_symstab.py` (exhaustive symmetric stabilizer states), `r16_common.py` (2-block dictionary +
butterfly correlation transform), `r16_test.py` (self-test), `r16_span.py` / `r16_span2.py` /
`r16_span3.py` (searches in $\mathbb C^{2^m}$), `r16_span4.py` / `r16_span5.py` (sub-target
specs), `r16_mb.py` (multi-block kernels), `r16_span6.py` (combined dictionary),
`r16_grid.py` / `r16_gridsweep.py` (**the block-grid search --- this is what produced the record**),
`r16_gridexpand.py`, `r16_verify.py`, `r16_exact.py`, `r16_analyse.py`, `r16_merge.py`,
`r16_final_checks.sh`.
