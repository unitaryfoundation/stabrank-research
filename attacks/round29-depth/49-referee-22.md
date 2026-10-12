# Route 49 (round 29): referee of route 22 (A_01(4), the sieve square)

Status: IN PROGRESS. Done so far: own ray enumeration (6, 60, 1080, 36720 rays), |G| = 72, 323 H-orbits / 309 meeting supp a (`scripts/r29_49_prep.py`); S1043 reproduced (`scripts/r29_49_single.py 8`). Running: own C enumeration `scripts/r29_49_u4.c` on the box.

Referee of: attacks/round29-depth/22-A01-four.md and cards-22/S1040 to S1045, SETTLES.md.

## 1. Verdict table

(to fill)

## 2. Re-derivations

### 2.1 Odd-hyperplane reduction (route §1.1)

Not used by the proof of S1040 (Lemma 4.1 passes from $w_6\otimes w_6$ to $T^{(7)}$ directly, and the depth is read off the unique span), but the claim $e^{\min}(T)=e^{\min}(w_N\otimes w_N)$ is true, both directions:
- $\ge$: $F=O\times O$ is an affine flat with $\chi(T|_F)=\chi(T)=4$ (extension by zero preserves $\chi$), so S0586 gives $e^{\min}(w_N\otimes w_N)\le e^{\min}(T)$.
- $\le$ (the direction S0586 does not give): let $V'$ be a rank-attaining span of $T|_F$ and $\iota$ extension by zero. A stabilizer state on $F$ extends by zero to a stabilizer state ($\tau\mathbf 1_A$ with $A\subseteq F$ a flat), so $\iota V'$ is stabilizer-spanned, contains $T$, has dimension $4=\chi(T)$: rank-attaining. Every vector of $\iota V'$ vanishes off $F$, so a stabilizer state $s\in\iota V'$ has support in $F$ and $s|_F$ is a stabilizer state of $V'$; hence $\Sigma(\iota V')=\iota\Sigma(V')$, $L_S(\iota V')=\iota L_S(V')$, $L_{\iota V'}=\iota L_{V'}$, and the coefficients of $T$ in any stabilizer basis are those of $T|_F$. So $e^{\min}(\iota V',T)=e^{\min}(V',T|_F)$ and $e^{\min}(T)\le e^{\min}(w_N\otimes w_N)$.
- The identification $t_2^{(n_0)}|_O=w_{n_0-1}$ in the coordinates $x_1..x_{n_0-1}$: for $|x'|$ even $x_{n_0}=1$ and $|x|=|x'|+1\equiv1$ iff $|x'|\equiv0$; for $|x'|$ odd $x_{n_0}=0$ and $|x|\equiv1$ iff $|x'|\equiv1$ (mod 4). Correct.

### 2.2 Lift chain and slice-lemma completeness (route §1.3, §3)

Each level $(k,l)\to(k,l+1)$ (or in $x$) slices the new qubit: $w_k\otimes w_{l+1}=|0\rangle(w_k\otimes w_l)+|1\rangle(w_k\otimes w'_l)$, $w'_l=\mathbf 1_{\{|y|\bmod4\in\{0,3\}\}}$ (checked: $(|y|+1)\bmod4\in\{0,1\}$). $\chi=4$ on every level from $(2,3)$ up: $\le4$ by products ($\chi(w_k)\le2$), $\ge\chi(u'\otimes u)=4$ (S0580) by restriction to the flat {new qubits $=0$} (S0378 monotonicity). So S0373(4) applies at every step with $r=\chi(a)=4$: every 4-term decomposition of the upper level restricts on the 0-slice to a 4-term decomposition of the lower level with all $u_j\ne0$, and its 1-slice parts are $v_j\in\{0\}\cup\mu_4P_ju_j$ with $\sum c_jv_j=b$. Iterating, every 4-term decomposition of $w_6\otimes w_6$ is obtained by exhaustive lifting from the complete list at $(2,3)$, along any monotone path. The base level $(2,3)$ itself is NOT a slice-lemma lift ($\chi(u'\otimes u')=3<4$), hence the separate case analysis A1/A2/A3 (S1042); it is exhaustive: the 0-slices of a 4-term decomposition of $[a|b]$ with $\chi(a)=3$ are $\ge3$ nonzero $u_j$ (S0373(1),(2)) summing to $a$; three nonzero ones are independent, so form an optimal decomposition (A1); four nonzero span a space of dimension 3 (A2) or 4 (A3) containing $a$. In A2 the 3-space is rank-attaining, hence one of the two spans of S0583, each with exactly 3 rays, so one ray is repeated; in A3 the coefficients of $a$ in the basis $u_j$ are the $c_j$, all nonzero.

### 2.3 Lemma 4.1 (parity lifts), re-derived

Coordinates $(x_1..x_6,p)$, $p=\sum_{i\le7}x_i$, are a linear change of variables (permutes the stabilizer states, preserves $R$-integrality). $t_2^{(7)}=\mathbf 1_{\{p=1\}}w_6$, so $T^{(7)}=|1\rangle_{p_1}f$, $f=|1\rangle_{p_2}(w_6\otimes w_6)$ (13 qubits). S0373(4) exchanged ($\chi$ of the nonzero slice $=4=r$) twice: a 4-term decomposition of $T^{(7)}$ has 1-slices forming a 4-term decomposition of $f$, and those of $f$ form one of $w_6\otimes w_6$, which is unique: $\frac14\sum_j(-1)^{Q_j}$, $Q_j\in\{0,e_2(x),e_2(y),e_2(x)+e_2(y)\}$ (all $c_j=\frac14$). The 0-slice parts satisfy $\sum_jc_ju_j=0$ with $u_j\in\{0\}\cup\mu_4P_j(\text{1-slice}_j)$. A Pauli image of $(-1)^{Q}$ (full support) is $\pm(-1)^{Q+L}$, $L$ affine; one level up, the Pauli may also flip the $p_2$ bit, so a nonzero $u_j$ lives on one 12-qubit half-cube as $\mu_j(-1)^{Q_j+L_j}$. On a half-cube with $J\ne\emptyset$ terms: multiply $\sum_J\mu_j(-1)^{Q_j+L_j}=0$ by $(-1)^{Q_{j_0}+L_{j_0}}$ and sum over the $2^{12}$ points: $2^{12}\le\sum_{j\ne j_0}|S_j|$, $S_j=\sum(-1)^{(Q_j-Q_{j_0})+\text{affine}}$. The differences are the three nonzero elements of $\{0,e_2(x),e_2(y),e_2(x)+e_2(y)\}$, each at most once. The polar form of $e_2$ on $\mathbb F_2^6$ is $J-I$, and $(J-I)^2=6J+I\equiv I$, so it has rank 6; hence $|S|\le2^{12-3}$ for $e_2(x)$ or $e_2(y)$ and $|S|=2^{12-6}$ for the sum (rank 12). $2^9+2^9+2^6<2^{12}$: contradiction, so all $u_j=0$ on both levels. The step uses the equal moduli of the coefficients ($\frac14$), which holds. **Lemma 4.1: Correct.**

### 2.4 Extension to $n_0\ge8$ (Corollary 4.2)

$T^{(n_0)}$ restricted to the flat $\{x_8=\dots=x_{n_0}=0=y_8=\dots=y_{n_0}\}$ is $T^{(7)}$, and $\chi(T^{(n_0)})=4=\chi(T^{(7)})$ (S0581), so S0586 gives $4=e^{\min}(T^{(7)})\le e^{\min}(T^{(n_0)})$; the direction is right (restriction never raises $e^{\min}$, so the larger target is at least as deep). Upper bound: $V_2^{\otimes2}$ at $n_0$ is rank-attaining with $e^{\min}(V_2^{\otimes2},t_2^{\otimes2})=4$ (S0125, $n_0\ge4$). The exponent list $[0,2,2,4]$ of $L_V/L_S$ is S0124 (additivity for rigid products, $V_2$ has $(0,2)$), which S1040 should cite: added to `uses`. At $n_0=7$ uniqueness of the decomposition gives uniqueness of the rank-attaining span (a rank-attaining span has a stabilizer basis, and the coefficients of $T$ in it are all nonzero since $\chi=4$). **Correct.**
### 2.5 S1042: completeness of route 22's C enumeration, group order

- $H$: own brute force over $AGL(4,2)$ (`r29_49_prep.py`): exactly 72 affine maps fix $\mathrm{supp}\,a=A\times A$, $A=\{00,01,10\}$ (this is $(S_3\times S_3)\rtimes C_2$). Diagonal Clifford phases $i^{l}(-1)^{q}$ equal to $1$ on $\mathrm{supp}\,a$: evaluating at the 9 points forces $l\equiv0$ and $q\in\mathrm{span}(x_0x_1,x_2x_3)$, so $|D|=4$; $G$ normalises $D$ (it maps $x_0x_1=\mathbf 1_{11}$ of a block to the same function of a block), $|H|=288$. Completeness only needs $H$ to be a group of symmetries of $a$ permuting rays, which it is. Own orbit count: 323 $H$-orbits on the 36720 rays, 309 meeting $\mathrm{supp}\,a$ (matches).
- Logic of `r29_22_u4.c` (read in full): a decomposition $a=\sum_{j\le4}c_ju_j$ (independent, $c_j\ne0$) has some $u_j$ meeting $\mathrm{supp}\,a$; move it to its representative $s_1$ by $H$; with $s_2$ any other term, $W=\mathrm{span}(a,s_1,s_2)$ is 3-dimensional ($s_2\notin\mathrm{span}(a,s_1)$, else the $u_j$ are dependent) and the other two terms $q,q'$ have proportional nonzero images mod $W$ (neither lies in $W$, else a coefficient vanishes) with $q'\notin\mathrm{span}(s_1,s_2,q)$, which is exactly "$\kappa/\nu$ differs" (writing $q\equiv\nu n+\kappa\hat a$ mod $\mathrm{span}(s_1,s_2)$). The $s_2$-dedupe skips only $s_2'$ giving the same $W$. The three linear hashes never split a true class (proportional vectors have proportional hashes and vanish together, so the normalising index agrees); merged classes are split on full normalised vectors; all-zero-hash rays are formed explicitly. The `tdist` flag of a hash class is $0$ only if all members share one ratio, so no true class with two ratios is dropped. Printed sets are (rays with zero image) $\cup$ (class) $=\Sigma(U)$. **The argument is complete.**
- Exactness: §2.6.

### 2.6 S1044 (mod-$p$ ranks), re-derived

$\mathbb Z[i]/(p,i-256)\cong\mathbb F_{65537}$ since $256^2=65536\equiv-1$. Reduction never raises rank. If the rank over $\mathbb Q(i)$ is $\ge r$, $r\le k$, a nonzero $r\times r$ minor $\Delta\in\mathbb Z[i]$ exists; by Hadamard (columns of Euclidean length $\le\sqrt r$) $|\Delta|\le r^{r/2}$, so $0<N(\Delta)\le r^r\le k^k<p$; if $\mathfrak p\mid\Delta$ then $p=N(\mathfrak p)\mid N(\Delta)$, impossible. Hence $\min(\mathrm{rank}_{\mathbb F_p},k)=\min(\mathrm{rank}_{\mathbb Q(i)},k)$; $6^6=46656<65537$. Every decision of the enumeration is a rank statement on $\le5$ of the vectors $a$ (entries $0,1$) and rays (entries $0,\pm1,\pm i$): membership in $W$ (4 vectors), same class ($\{a,s_1,s_2,q,q'\}$, 5), different ratio ($\{s_1,s_2,q,q'\}$, 4), dedupe (4); derived quantities ($\kappa,\nu$, normalised images) are computed in a field where $a,s_1,s_2$ are independent, which is again exact. My own enumeration uses the same lemma (5 vectors) and my lift/dedupe code uses two primes near $2^{31}$ ($9^9<p$, so span equality of two 4-sets, 8 vectors, is exact). **S1044: Correct.** (Statement: the vectors must have Gaussian-integer entries, as stated: "$v_j\in\mathbb Z[i]^N$".)
### 2.7 S1043

Independent re-run (`uv run --with numpy python scripts/r29_49_single.py 8`, laptop, 2 s): brute force over the 60 two-qubit rays gives 6 two-term decompositions of $u'$ in 4 spans (by hand: $\{\mathbf 1,\delta_{11}\},\{\mathbf 1,(-1)^{x_0x_1}\},\{\delta_{11},(-1)^{x_0x_1}\}$ in one span, and $\{\mathbf 1_{x_0=0},\delta_{10}\},\{\mathbf 1_{x_1=0},\delta_{01}\},\{\delta_{00},\mathbf 1_{x_0\ne x_1}\}$); own lifts give $k=3$: 15 (15 spans), $k=4$: 36 (36), $k=5$: 36 (36), $k=6,7,8$: 1 (1), the last equal to $\{\mathbf 1,(-1)^{e_2}\}$ with coefficients $\frac12,\frac12$; 0 hash false matches. The parity lift with zero slice ($w_k\to t_2^{(k+1)}$, own lift with $B=0$) has exactly one solution (all 0-slice parts zero) for $k=6,7,8$. All counts match.

Consistency with S0403: S0403 allows $\tau\,(\beta_1\mathbf 1_O+\beta_2\rho_0(-1)^{e_2}\mathbf 1_O)$ with a Clifford phase $\tau$; S1043 says only $\tau\in\{1,(-1)^{e_2}\}$ (which give the same pair of rays) occur, so "unique" is literal (as a set of rays with coefficients), and it sharpens S0403 for $n=7,8,9$. Two frontmatter/wording fixes: the title said "all 2-term decompositions of t_2^(n) for n <= 9", but the counts $6,15,36,36$ are for $w_k$ (the odd-hyperplane restriction), and the parity lift was only run for $k=6,7,8$; title changed to "all 2-term decompositions of w_k for k <= 8; for n = 7, 8, 9 the sieve pair is the unique optimal decomposition of t_2^(n)". `related` gains S0403.

### 2.8 S1045

Logic: the case split A1/A2/A3 holds for every $b$ (it uses only $\chi(a)=3$ and the complete lists of 3- and 4-spans through $a$, both independent of $b$), so the complete decomposition list of every $t_b$ is computable; correct. Own checks (`scripts/r29_49_fam.py`; laptop for the counts with the S0583 decompositions, `scripts/r29_49_w3.py`, log `attacks/round29-depth/logs/r29_49_fam_classes.log`; box for the sample, `python3 -u scripts/r29_49_fam.py logs/r29_49_prep.npz logs/r29_49_base.pkl 6 13 4949 7 19 22 31 55 857 891 13807 15838`, log `logs/r29_49_fam.log`): **1512 classes** of $b$ under $G$; **40** with $\chi(t_b)=3$ (exact 3-term lifts, all classes). Sample of 22 classes with $\chi=4$ (9 chosen from route 22's pickle, read as data with `scripts/r29_49_readfam.py`, to include depth-4 and $e^{\min}=2$ classes; 13 random), each with all its 4-term decompositions (own A1/A2/A3), all spans, $\Sigma(V)$ on 5 qubits, own DVR Smith form, $e^{\min}(V,t)=\ell(L_V/L_S)-\ell(L_V/(L_S+Rt))$:

| $b$ | dec | spans | $e^{\min}(t)$ | $\max_V e^{\min}(V,t)$ | $\max a_{\max}$ |
|---|---|---|---|---|---|
| 7 ($u'\otimes u$) | 11208 | 10572 | 0 | 4 | 4 |
| 19 / 22 / 31 / 55 | 6586 / 11752 / 2740 / 1968 | 6518 / 11302 / 2630 / 1906 | 0 | 4 | 4 |
| 857 / 891 / 34719 / 14493 | 2 / 3 / 1 / 1 | 2 / 3 / 1 / 1 | 2 | 2 | 2 |
| 13807 / 38846 / 15838 | 18 / 18 / 130 | 18 / 18 / 126 | 2 | 4 | 4 |
| 63675 / 39869 | 317 / 284 | 293 / 250 | 0 | 4 | 4 |
| 12686 / 35839 / 38794 / 39662 / 4156 / 5758 / 45516 / 33676 | 542 / 2 / 70 / 35 / 2762 / 234 / 5 / 87 | 532 / 2 / 66 / 33 / 2712 / 230 / 5 / 83 | 0 | 2 | 2 |

Every entry equals route 22's record for that class. A2 is empty for all sampled $b$ (asserted). **S1045: Correct** (spot-checked; the statement's totals 1127/345/221 rest on route 22's full run).

## 3. Independent re-runs (commands, outputs)

All code is mine (`scripts/r29_49_*`), written without importing or copying route 22's scripts: own ray enumeration (Dehaene-De Moor form, counts 6, 60, 1080, 36720), own C enumeration with a different organisation (full normalised vectors as class keys instead of linear hashes, ratio test on full vectors), own Pauli-orbit hashing (one Walsh-Hadamard transform over all $(\alpha,z)$, projective dedupe, exactly $2^m$ rays asserted), own meet-in-the-middle lift on two primes $2146435069$, $2146435013$ with exact re-verification, own A1/A2 code, own DVR Smith form.

**3.1 Bottleneck (box, 24 processes, 8298 s wall under load 24 to 48).** `python3 -u scripts/r29_49_prep.py logs/r29_49_u4_input.txt logs/r29_49_prep.npz` ($|G|=72$, 323 orbits, 309 reps); `gcc -O3 -march=native -o scripts/r29_49_u4 scripts/r29_49_u4.c`; `python3 -u scripts/r29_49_run.py logs/r29_49_u4_input.txt 24 full` (logs `logs/r29_49_u4_full_{0..23}.{out,log}`, `logs/r29_49_run_full.log`; rep $s_1=$ ray 0 takes 158 s alone, test `logs/r29_49_u4_test_0.*`). All 24 logs end `DONE`, no rank anomaly. Then `python3 -u scripts/r29_49_base.py logs/r29_49_prep.npz logs/r29_49_base.pkl logs/r29_49_u4_full 24` (log `logs/r29_49_base.log`):
```
lines 43239 distinct U 36633 distinct W 1
W H-orbits 1 spans 2           (exactly the two spans of S0583, 3 rays each, 2 decompositions)
U H-orbits 589 spans 77876     (all orbit representatives verified exactly)
U orbits WITHOUT a decomposition with all coefficients nonzero: 421 (66462 spans), |Sigma| = 4 for all
U decompositions of a (all spans) 16080
```
So 589 / 77876 is reproduced, but these are **all** 4-dim stabilizer-spanned $U\ni a$; only 168 orbits (11414 spans) contain a full 4-term decomposition (16080 decompositions, the number route 22 quotes in §6). The other 421 orbits are $W\oplus\langle s\rangle$ ($W$ a 3-span of S0583, $|\Sigma|=4$; a zero coefficient in a stabilizer basis forces a 3-term decomposition, hence $W\subseteq U$). Harmless for the base list (such spans contribute no A3 decomposition), but S1042's Statement was wrong on this point: corrected (§5).

**3.2 Base list (box, 16 processes).** `python3 -u scripts/r29_49_base2.py logs/r29_49_prep.npz logs/r29_49_base.pkl logs/r29_49_base23.pkl 16` (log `logs/r29_49_base2.log`):
```
3-spans containing a: 2 [3, 3] 3-term decompositions: 2
A1: 114  A2 (ordered (v',v'') solutions): 0
A3: decompositions of a in 4-spans 16080, lifting 2976, lifts 11094, false hash matches 0, 8 s
TOTAL 4-term decompositions of u' x u: 11208 (distinct 11208): A1 114, A2 0, A3 11094
```
**Reproduced exactly.**

**3.3 Lift chain, order 1 (box, 16 processes).** `python3 -u scripts/r29_49_chain.py logs/r29_49_base23.pkl logs/r29_49_o1 16 yyyxxxx` (log `logs/r29_49_o1.log`; no symmetry reduction, every decomposition lifted):
```
level (2,4): decompositions 8856 distinct 8856 spans 8136 | hash false matches 0, 20 s
level (2,5): decompositions 8856 distinct 8856 spans 8136 | hash false matches 0, 46 s
```
(continued in §3.4)

Validation of the lift code against route 22's product preview (laptop, `scripts/r29_49_prod.py 2 3`, then `r29_49_chain.py ... yyyx` and `... x`, logs `attacks/round29-depth/logs/r29_49_pc.log`, `r29_49_pc46.log`): 90 products give 720 (648 spans), 720 (648), 6 (4), 45 (45), 366 (366) at (2,4), (2,5), (2,6), (3,6), (4,6), equal to route 22 §3.4.

## 4. SETTLES.md

- **S0588.** The proposed `status: proved` is not allowed: the builder refuses a proved question, and the ledger convention for an answered question (S0187 -> S0421, S0209 -> S0402) is `status: deprecated`, `superseded_by: S1040`, `proofs: [attacks/round29-depth/22-A01-four.md]`, Statement untouched, the answer in Evidence and History. Recommend exactly that, with History line: `- 2026-10-10 answered yes by round 29 route 22 ([[S1040]], refereed by route 49): t_2^(7) tensor t_2^(7) has a unique 4-term decomposition, the sieve square, so e_min = 4 for n0 >= 7 and A_01(4) >= 4 ([[S1041]]); status deprecated with superseded_by S1040 (answered question).` Before deprecating, the coordinator should check that no card lists S0588 in `uses` (it would turn tainted); S1040, S1041, S0925 have it only in `related`. The SETTLES fallback ("stays stated, History only") is not the convention either.
- **S0386.** Line is right: first question (polynomial law) unaffected; second question advanced, not settled: $A_{01}(4)\ge4$, and $A_{01}(4)=A(4)$ follows if $A(4)=4$. The phrase "so A_01 = A holds on all known values for M <= 4" should read "A_01 reaches the best known lower bound of A for M <= 4" (A(4) is not known). Corrected line: `- 2026-10-10 second question advanced by round 29 route 22 (refereed route 49): A_01(4) >= 4 ([[S1041]]), equal to the best known lower bound of A(4) (S0940); A_01(4) = A(4) if A(4) = 4. First question (polynomial law) untouched.` (SETTLES.md itself left unedited.)
- **S0585.** Fine: `- 2026-10-10 A_01(4) >= 4 by [[S1041]] (round 29 route 22; refereed route 49).`
- **S0925.** Partly redundant: S0925's Description already notes that the single span $V_2^{\otimes2}$ forces $C\ge2$ for the every-span form. What S1040 adds is that $C\ge2$ is forced even for the weaker exchange-minimal form $A_{01}(M)\le C\log_2M$. Suggested line: `- 2026-10-10 evidence (round 29 route 22, refereed route 49): [[S1040]] e_min(t_2 tensor t_2) = 4 = 2 log2 M, so even the exchange-minimal form A_01(M) <= C log2 M needs C >= 2; [[S1045]] on the 1472 classes [u' tensor u' | b] with chi = 4, every rank-attaining span has e_min(V,t) <= 4 (attained for 221 classes), e_min(t) <= 2.`
- **S0627.** No change (agreed).
- **S0182.** Line fine: `- 2026-10-10 round 29 route 22 ([[S1043]], refereed route 49): for n = 7, 8, 9 the depth-2 decomposition is the unique optimal decomposition (consistent with S0403).`
- Frontmatter hygiene: ids S1040 to S1045 are free in `ledger/cards/` (listing checked: the ledger jumps from S0991 to S1000, S1060 ...); kinds computation/theorem/lemma and priorities high/normal are accepted values; all `uses` ids exist.

## 5. Edits applied to cards-22

## 6. Hand-back
