# Referee reports

Each section below is one referee's report, moved here unchanged by `scripts/consolidate_round.py` (only the heading levels were shifted).

# 02-referee-s42134-s42133

## 02: referee report on S42134 and S42133

Referee: independent agent (not the prover), 2026-12-02. Proof file: `README.md#01-proof`, Sections 0-3.
Cards read: S0001, S0040, S42200, S42205, S42206, S42132, S42133, S42134.

### 02 referee S42134

Verdict: Correct

Definitions. The card's $\Sigma_{k,d}=\sum_{s\in S_n}\Pi_{s^{d+1}\cdot\mathrm{Sym}^{k-d-1}}$ on $\mathrm{Sym}^k(\mathbb C^{2^n})$, sum over stabilizer states one per ray, and $\lambda_{k,d}$ its least nonzero eigenvalue, agree word for word with S42205. $V_s=s^{d+1}\cdot\mathrm{Sym}^{k-d-1}$ and $J=\sum_sV_s$ agree with $J_{k,d}$ of S42200 ($V_s$ depends only on the ray of $s$, so taking one state per ray gives the same $J$). $F(\phi)=\max_s|\langle s|\phi\rangle|^2$ is $\mathrm{cap}_1$ of S0040. The rank hypothesis $\chi(\phi)\le\lfloor(k-1)/d\rfloor$ is that of the proof.

Steps checked (Section 1, lines 17-38; Section 2, lines 42-45).
- L1 (line 17-18). $\Sigma\succeq0$; $\langle v|\Sigma|v\rangle=\sum_s\|\Pi_sv\|^2$, so $\ker\Sigma=\bigcap_s\ker\Pi_s=(\sum_sV_s)^\perp=J^\perp$ (complement taken in $\mathrm{Sym}^k$) and the range is $J$. On $J$ the restriction is positive definite with least eigenvalue $\lambda$, giving the Rayleigh bound. $J\ne0$ since $k\ge d+1$. Correct.
- L2 (lines 20-24). With $r=\chi(\phi)$, $rd\le k-1$. $P_{\rm sym}$ of a product tensor is the symmetric product, which is commutative and associative on symmetric tensors ($P_{\rm sym}(P_{\rm sym}(a\otimes b)\otimes c)=P_{\rm sym}(a\otimes b\otimes c)$). If every index value occurred at most $d$ times then $k\le rd\le k-1$. The leftover factor lies in $\mathrm{Sym}^{k-d-1}$. Correct.
- L3 (lines 26-34). Symmetric monomials in an orthonormal basis are pairwise orthogonal and span $\mathrm{Sym}^k$; $s^{d+1}\cdot e^\beta=e^{\beta+(d+1)\delta_0}$, so $V_s=\mathrm{span}\{e^\alpha:\alpha_0\ge d+1\}$ and $\Pi_s$ keeps exactly those components. $(ae_0+be_1)^{\otimes k}=\sum_j\binom kja^jb^{k-j}e_0^je_1^{k-j}$ and $\|e_0^je_1^{k-j}\|^2=\binom kj^{-1}$ (average of $\binom kj$ orthonormal words), so the weight is $\sum_{j\ge d+1}\binom kjp^j(1-p)^{k-j}$. Union bound over $(d+1)$-subsets of trials gives $\binom k{d+1}p^{d+1}$. Correct (the case $b=0$ is trivial; $N\ge2$ so $e_1$ exists).
- L4 (lines 36-38). Paulis permute stabilizer rays, so $\sum_s|s\rangle\langle s|$ commutes with the Pauli group, which acts irreducibly (it spans all $N\times N$ matrices); by Schur it is $(|S_n|/N)I$. Correct. Note L4 needs only the trace $|S_n|$, not the product formula.
- Theorem A. $v=\phi^{\otimes k}$ is a unit vector in $J$ (L2); L1 and L3 give the first inequality; $\sum_sp_s^{d+1}\le F^d\sum_sp_s=F^d|S_n|/2^n$ by L4. Correct.

Remarks (verdict unaffected).
- Line 7 and the card's Statement assert $|S_n|=2^n\prod_{j=1}^n(2^j+1)$ without a citation. It is the standard count (Aaronson-Gottesman 2004; Gross 2006; $n=1$ gives 6). Theorem A does not depend on it; S42133 uses it. A literature pointer would be good.
- `uses` lists S42200 but not S42205, whose definition of $\lambda_{k,d}$ the Statement invokes ("as in [[S42205]]"); S42205 is under `related`. Harmless.

### 02 referee S42133

Verdict: Correct

Quantifiers. S42205 (DD'): there are $C>3$, $0<\epsilon<C-3$, $c<\theta$ such that for all large $n$, with $k=\lceil n^C\rceil$, $d=\lfloor k/n^{2+\epsilon}\rfloor$, $\lambda_{k,d}\ge2^{-cn(d+1)}$. S42132 (FLR): there are $\epsilon_0>0$, $c_0<\theta$ such that for all large $n$, every unit $\phi$ with $\chi(\phi)\le n^{2+\epsilon_0}$ has $F(\phi)\ge2^{-c_0n}$. S42133 takes the DD' constants as hypothesis and outputs $\epsilon_0=\epsilon/2>0$ and any $c'=c_0\in(c,\theta)$, so $c_0<\theta$. This is exactly the conclusion of S42132, and the Statement matches Section 3 (lines 52-64).

Steps checked (Section 3).
- Line 55. $\epsilon<C-3$ gives $C-2-\epsilon>1$, so $k/n^{2+\epsilon}\ge n^{C-2-\epsilon}\to\infty$ and $d\ge1$ for large $n$; $d\le k/n^{2+\epsilon}<k$. So S42134 applies.
- Lines 56-57. $(k-1)/d\ge n^{2+\epsilon}(k-1)/k=n^{2+\epsilon}-n^{2+\epsilon}/k\ge n^{2+\epsilon}-1$ because $k\ge n^C\ge n^{2+\epsilon}$; then $\lfloor(k-1)/d\rfloor>n^{2+\epsilon}-2\ge n^{2+\epsilon/2}$ for large $n$. So $\chi(\phi)\le n^{2+\epsilon/2}$ implies $\chi(\phi)\le\lfloor(k-1)/d\rfloor$. Correct.
- Lines 58-59. DD' and S42134 chain to $2^{-cn(d+1)}\le\binom k{d+1}\frac{|S_n|}{2^n}F^d$ (this also forces $F>0$); taking $\log_2$ gives the displayed inequality. Correct.
- Line 60. $\binom k{d+1}\le(ek/(d+1))^{d+1}$ and $d+1>k/n^{2+\epsilon}$ (floor), so $\log_2\binom k{d+1}<(d+1)\log_2(en^{2+\epsilon})$. Correct.
- Line 61. $\log_2(|S_n|/2^n)=\sum_j\log_2(2^j+1)=n(n+1)/2+\sum_j\log_2(1+2^{-j})<n(n+1)/2+1/\ln2<n(n+1)/2+2$ (using $\log_2(1+x)\le x/\ln2$). Correct, given the standard count of $|S_n|$.
- Line 62. Dividing by $d$ gives the displayed bound. Correct.
- Lines 63-64. $d\ge n^{C-2-\epsilon}-1$, with exponent $>1$, so $n/d\to0$: the terms $cn/d$ and $(1+1/d)\log_2(en^{2+\epsilon})=O(\log n)$ are $o(n)$. $n^2/d=O(n^{4+\epsilon-C})$ and $4+\epsilon-C<1$ is exactly $\epsilon<C-3$, so $n^2/d=o(n)$. Hence $\log_2(1/F)<cn+o(n)<c'n$ for large $n$ (the threshold depends on $C,\epsilon,c,c'$, which the "for all sufficiently large $n$" allows). Correct.

Remarks (verdict unaffected).
- If DD' held with $c\le0$ the argument still runs, and a $c'<0$ would give $F>1$; that only shows DD' with $c<0$ is false (indeed $\lambda\le|S_n|$). The implication as stated is valid in all cases.
- The barrier form (proof lines 66-69, card Description) is also correct: under DD' at $(C,\epsilon,c)$ with $\epsilon\ge2\epsilon_0$, $c<c_0<\theta$, apply the theorem with $c'=c_0$. It is not part of the Statement.
- The count $|S_n|=2^n\prod_j(2^j+1)$ used at line 61 is standard but uncited in `README.md#01-proof`; any bound $\log_2|S_n|\le n^2/2+O(n)$ would do (S42206 uses $|S|\le2^{n^2/2+3n/2+2}$).

# 03-referee-s42135

### 03 referee S42135

Verdict: Correct

Referee: independent agent, 2026-12-02. Card `ledger/cards/S42135-reduction-EXT-gamma-implies-FLR.md`; proof `README.md#01-proof`, Section 4 (lines 71-80), notation Section 0 (lines 5-13). Checked against [[S0001]], [[S0040]], [[S2300]], [[S2301]], [[S39565]], [[S42132]].

#### 1. Statement versus proof
The card says: if EXT_gamma holds with $\gamma<\frac12$ and constant $C_E$, then FLR holds with $\epsilon=\frac1{2\gamma'}-1$, $\gamma'=\max(\gamma,\frac14)$, and with every $c\in(0,\theta)$. The claim of Section 4 (lines 73-74) is the same, with the same $\gamma'$, the same $\epsilon_0$ and every $c_0\in(0,\theta)$. "Holds with every $c$" means: for each fixed $c\in(0,\theta)$ the FLR property with the pair $(\epsilon,c)$ holds, with a threshold $n_0$ depending on $c,C_E,\gamma$. The proof gives exactly that. Since $\theta=\log_2(1/\cos^2\frac\pi8)\approx0.228>0$, the interval is nonempty, so the existential FLR follows.

#### 2. The inequality $F\ge1/\xi$ (line 77-78)
- $F(\phi)=\mathrm{cap}_1(\phi)=\max_s|\langle s|\phi\rangle|^2$ over normalized stabilizer states ([[S0040]]; Section 0 line 12). 
- $\xi=\Lambda_S^2$ with $\Lambda_S(v)$ the least $\sum_i|c_i|$ over decompositions $v=\sum_ic_is_i$ into normalized stabilizer states. No card writes this definition out, but [[S2300]](1) and its proof (round 31, `01-sinha-lovitz-mod3-lit.md` Lemma 1.1, an expansion in an orthonormal stabilizer basis bounded by $\sum|b_j|$) fix the normalization: unit stabilizer states, $\ell_1$ norm, and $\xi$ is the square. [[S2301]] and [[S39565]] use the same $\xi$ ([[S39565]] cites [[S2301]] for it).
- For unit $\phi$ and any such decomposition, $1=\langle\phi|\phi\rangle=\sum_ic_i\langle\phi|s_i\rangle\le\sum_i|c_i|\,|\langle\phi|s_i\rangle|\le\sqrt{F(\phi)}\sum_i|c_i|$. The left side is real, so the first $\le$ is the triangle inequality applied to a sum equal to 1. Taking the infimum over decompositions, $1\le\sqrt F\,\Lambda_S$, so $F\ge1/\Lambda_S^2=1/\xi$. Squared versus unsquared is handled correctly: the unsquared $\Lambda_S$ pairs with $\sqrt F$. (Also $F>0$ follows from the same line.)

#### 3. From rank to extent through [[S39565]] (lines 78-79)
[[S39565]] defines $\mathcal S_{\rm opt}(k)=\sup\{\xi(v)/\|v\|^2:\ n\ge1,\ v\ne0,\ \chi(v)\le k\}$. This is a supremum over all vectors of rank at most $k$, on any number of qubits, so it bounds the extent of every such vector, not only of some of them. It is also nondecreasing in $k$.
If $\chi(\phi)\le n^{2+\epsilon_0}$ then $\chi(\phi)\le k:=\lfloor n^{2+\epsilon_0}\rfloor\ge1$, since $\chi$ is an integer. So $\xi(\phi)=\xi(\phi)/\|\phi\|^2\le\mathcal S_{\rm opt}(k)\le2^{C_Ek^{\gamma}}$.
The step $C_Ek^\gamma\le C_Ek^{\gamma'}\le C_En^{\gamma'(2+\epsilon_0)}$ needs $C_E\ge0$, $k\ge1$ and $\gamma\le\gamma'$. Here $C_E\ge0$ is forced by the hypothesis itself: a rank-1 vector is $c\,s$ with $\xi=|c|^2=\|v\|^2$, so $\mathcal S_{\rm opt}(1)=1$ and $0\le C_E\cdot1^\gamma$. The proof leaves this implicit; see Remarks.

#### 4. Exponent arithmetic (lines 76, 79-80)
$\gamma'=\max(\gamma,\frac14)\in[\frac14,\frac12)$, so $\frac1{2\gamma'}\in(1,2]$ and $\epsilon_0=\frac1{2\gamma'}-1\in(0,1]$. Then $\gamma'(2+\epsilon_0)=2\gamma'+\frac12-\gamma'=\gamma'+\frac12<1$. All correct. The floor $\frac14$ is not needed for $\gamma\in(0,\frac12)$, but it keeps $\epsilon_0$ defined and positive when $\gamma\le0$, where $\frac1{2\gamma}-1$ would be meaningless. EXT with $\gamma$ implies EXT with $\gamma'$ because $k^\gamma\le k^{\gamma'}$ for $k\ge1$ (line 76).

#### 5. The conclusion of [[S42132]] (line 80)
$\log_2(1/F(\phi))\le\log_2\xi(\phi)\le C_En^{\gamma'+1/2}$. As $\gamma'+\frac12<1$, $C_En^{\gamma'+1/2}<c_0n$ once $n^{1/2-\gamma'}>C_E/c_0$ (and for all $n$ if $C_E=0$). So for all large $n$, every unit $\phi$ with $\chi(\phi)\le n^{2+\epsilon_0}$ has $F(\phi)\ge2^{-c_0n}$, with $0<c_0<\theta$. This is [[S42132]] with $\epsilon=\epsilon_0>0$ and $c=c_0<\theta$. The proof in fact gives the stronger $F\ge2^{-o(n)}$.

#### Remarks
1. Lines 78-79 use $C_E\ge0$ without saying so. It follows from the hypothesis at $k=1$ (Section 3 above). This is a missing sentence, not a gap; the verdict stands.
2. No ledger card writes out the definition of $\Lambda_S$; it is used in [[S2300]], [[S2301]] and [[S39565]] with the standard normalization (unit stabilizer states, $\ell_1$ norm, $\xi=\Lambda_S^2$), which is the one Section 4 uses. A definition card for $\Lambda_S$ and $\xi$ would help, but this does not affect S42135.
3. The card's `uses` should arguably include [[S2300]], where the normalization of $\Lambda_S$ is visible; optional.
