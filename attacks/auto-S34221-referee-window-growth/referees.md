# Referee reports

Each section below is one referee's report, moved here unchanged by `scripts/consolidate_round.py` (only the heading levels were shifted).

# 01-referee-s34221

## Referee: S34221 (window growth implies quadratic third layer)

Referee: independent agent, 2026-12-02. Only the `## Statement` of S34221 is judged.

### 1. Statement under review

If [[S34220]] holds with constants $\epsilon,n_1$, then $\chi(D^n_3)\ge\frac\epsilon{10}n^2-O(n)$ and $\chi(T^{\otimes M})\ge\frac\epsilon{160}M^2-O(M)$, with $T=|0\rangle+e^{i\pi/4}|1\rangle$ and the $O$-constants depending only on $\epsilon$ and $n_1$.

### 2. Hypothesis W_eps (S34220), exact quantifiers

There are $\epsilon>0$ and $n_1$ such that for every $n\ge n_1$:
$$\chi(D^n_3)-\chi(D^{n-5}_3)\ge\epsilon(n-1),$$
with the convention $\chi(D^k_3)=0$ for $k<3$. It is pointwise (every $n\ge n_1$), one fixed pair $(\epsilon,n_1)$. Write $f(n)=\chi(D^n_3)$ for $n\ge3$ and $f(n)=0$ for $n<3$ (all integers $n$, including negative ones, so that $f(n-5)$ is always defined). In the notation of the proof files, $\iota(m)=f(m+1)-f(m)$ and $\Delta_5(m+1)=f(m+1)-f(m-4)$, so W$_\epsilon$ at $n=m+1$ reads $\Delta_5(m+1)\ge\epsilon m$ for $m\ge n_1-1$. This matches the indexing used in the proof (`51-referee-46.md`, Section 1.3: "$\Delta_5(m+1)\ge\epsilon m$").

### 3. Cards used and their status

| card | content used | status |
|---|---|---|
| [[S0004]] | definition of $D^n_k$ | stated (definition; Lean `dickeVec`) |
| [[S0314]] | $f(n)\ge f(n-1)$ for $n\ge4$ ($k=3$, needs $1\le3\le n-1$) | refereed (Lean, `stabRankP_dickeVec_ge_max`) |
| [[S0302]] | $\chi(D^n_k)\le\chi(T^{\otimes(4n-4)})$ for $n\ge1$, $0\le k\le n$ | refereed (Lean, `dicke_transfer_linear`) |
| [[S34220]] | hypothesis W$_\epsilon$ (in `assumes`, not `uses`) | stated (conjecture) |

Not carded in `uses`, proved inline: monotonicity $\chi(T^{\otimes M})\le\chi(T^{\otimes(M+1)})$. Proof: $(\langle0|\otimes I)\,T^{\otimes(M+1)}=\langle0|T\rangle\,T^{\otimes M}=T^{\otimes M}$, and a partial inner product with $\langle0|$ maps a stabilizer state to a multiple of a stabilizer state or to $0$, so any decomposition of $T^{\otimes(M+1)}$ with $r$ terms gives one of $T^{\otimes M}$ with $\le r$ terms. Standard and correct; the same lemma is in the Lean library (`stabRankP_powVecP_mono`, cited in the Description of [[S0302]], whose second inequality is an instance of it). Also used: $f(3)=\chi(|111\rangle)=1\ge f(2)=0$, and $f\ge0$; trivial.

So $f$ is nondecreasing on all of $\mathbb Z$ ($f=0$ below $3$, $f(3)=1$, then [[S0314]]).

### 4. Step 1: from W_eps to the bound on chi(D^n_3)

Fix $N\ge n_1$. Sum W$_\epsilon$ over $n_1\le n\le N$. The left side telescopes with step $5$:
$$\sum_{n=n_1}^{N}\big(f(n)-f(n-5)\big)=\sum_{n=N-4}^{N}f(n)-\sum_{n=n_1-5}^{n_1-1}f(n).$$
(Identity: both sums $\sum_{n=n_1}^N f(n)$ and $\sum_{n=n_1-5}^{N-5}f(n)$ share the range $[n_1,N-5]$; if $N<n_1+4$ the shared range is empty and the identity still holds term by term, since the two remainders are then overlapping windows and the overlap cancels.) Using $f\ge0$ on the subtracted window and $f(n)\le f(N)$ for $n\le N$ (monotonicity, Section 3):
$$5f(N)\ \ge\ \sum_{n=N-4}^{N}f(n)\ \ge\ \epsilon\sum_{n=n_1}^{N}(n-1)=\epsilon\Big[\binom N2-\binom{n_1-1}2\Big].$$
(For $n_1\le1$ read $\binom{n_1-1}2$ as the sum $\sum_{n=n_1}^{0}(n-1)\le0$ added back; in every case the subtracted quantity is a constant depending only on $n_1$, and W$_\epsilon$ with $n_1$ replaced by $\max(n_1,2)$ is weaker, so one may assume $n_1\ge2$.)

Hence, for $N\ge n_1$,
$$f(N)\ \ge\ \frac\epsilon{10}N(N-1)-\frac\epsilon{10}(n_1-1)(n_1-2)=\frac\epsilon{10}N^2-\frac\epsilon{10}N-C_0,\qquad C_0=\tfrac\epsilon{10}(n_1-1)(n_1-2).$$
For $N<n_1$ the bound $f(N)\ge\frac\epsilon{10}N^2-C_1$ holds with $C_1=\frac\epsilon{10}n_1^2$ since $f\ge0$. So $\chi(D^N_3)\ge\frac\epsilon{10}N^2-\frac\epsilon{10}N-\max(C_0,C_1)$ for all $N\ge3$, an $O(N)$ error (in fact $\frac\epsilon{10}N+O(1)$) with constants depending only on $\epsilon,n_1$.

The constant $\frac1{10}$: the factor $5$ is the window length (each increment $\iota(l)$ lies in at most $5$ windows, equivalently $\sum_{j=0}^4 f(N-j)\le5f(N)$), and the factor $\frac12$ is $\sum_{n\le N}(n-1)\sim N^2/2$. So $\frac\epsilon{2\cdot5}=\frac\epsilon{10}$, exact. This is the same computation as the card's Description and `51-referee-46.md` Section 1.3 (there summed over $m=n-1$, $n_1-1\le m\le N-1$, giving $\epsilon(\binom N2-\binom{n_1-1}2)$; identical). Monotonicity is genuinely used (to replace $\sum_{j=0}^4f(N-j)$ by $5f(N)$, equivalently $\iota\ge0$), and [[S0314]] supplies it.

Remark: the constant cannot be improved by this summation alone (if $f$ grows like $cN^2$ smoothly, $\Delta_5(n)\approx10cn$, so W$_\epsilon$ is consistent with $c=\epsilon/10$); not needed for the verdict.

### 5. Step 2: transfer to chi(T^{\otimes M})

Given $M\ge8$, put $n=\lfloor M/4\rfloor+1$. Then $n\ge3$, so $k=3\le n$ and [[S0302]] applies: $\chi(D^n_3)\le\chi(T^{\otimes(4n-4)})$. Also $4n-4=4\lfloor M/4\rfloor\le M$, so by monotonicity in $M$ (Section 3) $\chi(T^{\otimes(4n-4)})\le\chi(T^{\otimes M})$. Monotonicity is needed exactly for $M\not\equiv0\pmod4$ (for $M\equiv0$ it is not needed: $4n-4=M$). And $n>M/4$.

The function $x\mapsto x(x-1)$ is increasing for $x\ge\frac12$, and $n>M/4\ge2$, so by Section 4
$$\chi(T^{\otimes M})\ \ge\ f(n)\ \ge\ \frac\epsilon{10}\cdot\frac M4\Big(\frac M4-1\Big)-C=\frac\epsilon{160}M^2-\frac\epsilon{40}M-C,$$
with $C=\max(C_0,C_1)$ depending only on $\epsilon,n_1$. For $M<8$ the bound holds after enlarging the constant by $\frac\epsilon{160}\cdot64$, since $\chi\ge0$. So $\chi(T^{\otimes M})\ge\frac\epsilon{160}M^2-O(M)$ with $O$ depending only on $\epsilon,n_1$. The factor $160=10\cdot16$ comes from $n\ge M/4$, i.e. $n^2\ge M^2/16$: exact.

The state. [[S0302]] is stated for $|T\rangle$ and its Lean proof identifies the library's $H$-type state with $|T\rangle$ in every tensor power (`Dicke.Bridge`). The card's $T=|0\rangle+e^{i\pi/4}|1\rangle$ is the standard $T$-state; in any case $\chi$ is scale invariant and invariant under local Cliffords, and the $H$-type state is Clifford-equivalent to it, so there is no convention issue. The monotonicity step uses $\langle0|T\rangle=1\ne0$, true for this $T$.

### 6. Comparison with the proof in round 52 (files 46 and 51)

`51-referee-46.md` Section 1.3 proves S34102 (TD$^\star$ implies the quadratic third layer) by first deriving $\Delta_5(m+1)\ge\epsilon m$ for $m\ge m_1$ (that is W$_\epsilon$) and then summing; the summation and transfer paragraph uses only W$_\epsilon$, [[S0314]] (for $\iota\ge0$), [[S0302]] and the monotonicity of $\chi(T^{\otimes M})$. So it is a complete proof of S34221 as factored, and it matches Sections 4 and 5 above line by line: window multiplicity $5$, right side $\epsilon(\binom n2-\binom{m_1}2)$, $n=\lfloor M/4\rfloor+1$, $4n-4\le M$, $n\ge M/4$, constants $\frac\epsilon{10}$ and $\frac\epsilon{160}$. One cosmetic difference: 51 writes $\binom{m_1}2$ with $m_1$ the first $m$; in the card's indexing $m_1=n_1-1$, and my count gives $\binom{n_1-1}2$, the same thing. The error term is $O(1)$ in the $f$ bound written as $\frac\epsilon{10}n(n-1)-O(1)$, which is $\frac\epsilon{10}n^2-O(n)$ as stated.

`46-skip-states-and-TD.md` (notation paragraph, Section 0/1) fixes $\Delta_j(n)=\sum_{l=0}^{j-1}\iota(n-1-l)$ and $f_3(k)=0$ for $k<3$, consistent with [[S34220]]'s convention. Nothing else from 46 is used by S34221; Theorem 1 of 46 and S34101 feed only the other half [[S34222]] (TD$^\star\Rightarrow$W$_\epsilon$), which is not under review.

### Notes

- The statement is a correct and complete conditional: from W$_\epsilon$ (any fixed $\epsilon>0$, $n_1$) one gets $\chi(D^n_3)\ge\frac\epsilon{10}n^2-\frac\epsilon{10}n-O_{\epsilon,n_1}(1)$ and $\chi(T^{\otimes M})\ge\frac\epsilon{160}M^2-\frac\epsilon{40}M-O_{\epsilon,n_1}(1)$. Both constants are exactly the stated ones; the $O$-terms depend only on $\epsilon,n_1$.
- Every card relied on is refereed ([[S0302]], [[S0314]], both Lean-checked) or a definition ([[S0004]]); the hypothesis [[S34220]] is correctly in `assumes`.
- Minor bookkeeping (no effect on correctness): monotonicity of $\chi(T^{\otimes M})$ in $M$ is used but not cited as a card; it is proved inline in one line in the Description and is in the Lean library (`stabRankP_powVecP_mono`). If a ledger card for it exists, it could be added to `uses`. [[S0004]] in `uses` is only the definition.
- `concludes: [S33281]` is right ($\frac\epsilon{10}n^2-O(n)\ge n^{1+\delta}$ for large $n$, any $\delta<1$); the Description's density variant with $\frac{\epsilon\rho}{20}$ is not part of the Statement and was not checked.

Verdict: Correct
