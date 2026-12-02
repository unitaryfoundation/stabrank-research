# Referee report: S41808

Date: 2026-12-02. Referee: fresh-context subagent (agent B round), not the prover.

## Card and statement

S41808 (computation), "A weighted RM(2,7) block on 225 pairs certifies more than 13109/500 bits". For $C=\mathrm{RM}(2,7)$ (length $128$, dimension $29$, weights divisible by $8$) there is a $31$-set $D$ of coordinates such that, with $b_i=1$ on $D$ and $b_i=2$ elsewhere, the weighted information of [[S41803]] satisfies $I=-\log_2\mathbb E_{x\in C}2^{-\lambda\sum_ib_ix_i}>13109/500$ at $\lambda=882/3431$; also $\sum_ib_i=225$, cost $2\cdot225+128=578$, and $\lambda=2(1-v)/(u+v)$ for $u=1407/2465$, $v=2024/2465$.

## What I read

- `ledger/cards/S41808-reed-muller-weighted-moment.md` (statement, description, evidence).
- `ledger/cards/S41803-random-linear-subcode-for-weighted-partial-swaps.md` (the only card in `uses`; definition of $I_0$).
- `attacks/round65-exponent/exponent-proof.md`, all sections, with section S41808 (lines 136-184) in detail.
- `attacks/round65-exponent/verify-exponent.py` (whole script).
- The coordinator's output of one run (weight counts and certified exponent), quoted in the brief. I could not run code.

## Step-by-step check

**1. Parameters.** $1407^2+2024^2=1979649+4096576=6076225=2465^2$, so $v=\sqrt{1-u^2}$ exactly. $1-v=441/2465$, $u+v=3431/2465$, so $\lambda=882/3431$. Also $\gcd(882,3431)=1$ ($882=2\cdot3^2\cdot7^2$, $3431=47\cdot73$), so in the script `decay.numerator` is $882$ and `decay.denominator` is $3431$. $K_0=31\cdot1+97\cdot2=225$ and $T_0=2\cdot225+128=578$. All correct.

**2. Weight distribution of RM(2,7).** I checked it against the classical Sloane–Berlekamp formula $A_{2^{m-1}\pm2^{m-1-h}}=2^{h(h+1)}\prod_{i=m-2h+1}^{m}(2^i-1)\big/\prod_{i=1}^{h}(4^i-1)$ with $m=7$:
- $h=1$: $4\cdot63\cdot127/3=10668$ (weights $32,96$).
- $h=2$: $64\cdot15\cdot31\cdot63\cdot127/(3\cdot15)=64\cdot31\cdot21\cdot127=5291328$ (weights $48,80$).
- $h=3$: $4096\cdot(3\cdot7\cdot15\cdot31\cdot63\cdot127)/(3\cdot15\cdot63)=4096\cdot27559=112881664$ (weights $56,72$).
- $A_{64}=2^{29}-2-2(10668+5291328+112881664)=536870912-236367322=300503590$.

The total is $2^{29}$ and every weight is divisible by $8$. This agrees with the table in the proof and with the coordinator's printed counts.

**3. The note's derivation of the table.** The $\mathbb F_2$-alternating forms of rank $2j$ on $\mathbb F_2^7$ are counted by choosing the radical and then a nondegenerate form on the quotient: $N_j=\binom{7}{2j}_2|\mathrm{GL}(2j,2)|/|\mathrm{Sp}(2j,2)|$. For example $N_1=2667\cdot6/6$, and $4N_1=10668$. Squarefree quadratic parts correspond bijectively to alternating forms. For a fixed quadratic part, a linear form that is nonzero on the radical gives a character sum of $0$. The other $2^{2j}$ linear forms give $\pm2^{7-j}$, and the constant term flips the sign. That gives $2^{2j}$ words of each weight $64\pm2^{6-j}$ and $2(128-2^{2j})$ words of weight $64$. So $A_{64\pm2^{6-j}}=2^{2j}N_j$. The note leaves this product implicit (minor).

**4. Script: weight counts.** `alternating_rank_counts` borders an alternating $d\times d$ matrix $A$ by a column $b$. If $b=Ac$ lies in the column space, then row and column operations clear it: the corner entry becomes $c^{T}Ac=0$, so the rank is unchanged. There are $2^{\mathrm{rank}}$ such $b$. Otherwise the rank rises by exactly $2$, since alternating rank is even. The recursion is therefore correct, and its total is $2^{\binom72}=2^{21}$. `rm_weights` uses bias $2^{7-\mathrm{rank}/2}$, which gives weights $64\pm2^{6-j}$ with multiplicity $2^{\mathrm{rank}}$ each and $2(128-2^{\mathrm{rank}})$ at weight $64$, as in step 3. The script asserts the total $2^{29}$ and divisibility by $8$.

**5. Averaging over $D$.** For a word $z$ of weight $w$ with $j=|\mathrm{supp}\,z\cap D|$, the weighted support is $\sum_ib_iz_i=2w-j$. For a uniform $31$-subset $D$, $j$ is hypergeometric with probability $\binom wj\binom{128-w}{31-j}/\binom{128}{31}$ on $\max(0,w-97)\le j\le\min(w,31)$. So $M(q)$ is the average over $D$ of the unnormalized enumerator $E_D(q)=\sum_{z\in C}q^{2|z|-|z\cap D|}$. The script's range `max(0, singles+w-length)` equals $\max(0,w-97)$, and it divides by `comb(128,31)`. At the true $q=2^{-\lambda}$, some $D$ has $E_D(q)\le M(q)$, and for that $D$ we have $I=29-\log_2E_D(q)\ge29-\log_2M(q)$. This is the definition of $I_0$ in [[S41803]] with $|C_0|=2^{29}$, and each $b_i\ge1$ as S41803 requires.

**6. $q<q_0$.** The script asserts $q_0^{3431}>2^{-882}$ in exact `Fraction` arithmetic. This is equivalent to $q_0>2^{-882/3431}=q$, so the direction is correct. By hand, $\ln q_0=\ln(21/25)+\ln(0.83679/0.84)=-0.1743534-0.0038287=-0.1781821$. Then $-\log_2q_0=0.2570625<\lambda=0.2570679$. The margin is about $5\times10^{-6}$, well above my rounding error of about $10^{-8}$.

**7. $M(q_0)<6877/1000$.** The quantity $M(q)$ is a polynomial in $q$ with nonnegative coefficients, so $q<q_0$ gives $M(q)\le M(q_0)$. The script evaluates $M(q_0)$ exactly: `q**power` on a `Fraction` with an integer exponent, exact binomials, and `Fraction/int`. It then compares with `Fraction(6877,1000)`. No floating-point step enters any assertion; `float` appears only in the final print.

I cannot reproduce $M(q_0)\approx6.8768$ exactly by hand. I estimated it independently with a cumulant expansion of the hypergeometric moment generating function, to third order, with $s=-\ln q_0=0.17818$. The contributions are: $w=0$ gives $1$, $w=32$ gives $\approx0.509$, $w=48$ gives $\approx1.710$, $w=56$ gives $\approx2.989$, $w=64$ gives $\approx0.650$, $w=72$ gives $\approx0.020$, and the rest $<10^{-3}$. The total is $\approx6.878$. This agrees with the note's $6.8768$–$6.8769$ to within the accuracy of my estimate. The certificate rests on the exact assertion, which the coordinator's run passed: the print comes after every `assert`.

**8. Final step.** $6877^{500}<2^{1391}1000^{500}$ is equivalent to $\log_26.877<2.782$. By hand, $\ln6.877=\ln7-\ln(7/6.877)=1.945910-0.017728=1.928182$, so $\log_26.877=2.78178<2.782$. The script checks this exactly (`upper**500 < 2**1391`, a `Fraction` compared with an `int`). Hence $I\ge29-\log_2M(q_0)>29-1391/500=13109/500$, with strict inequality, and $13109/500=26.218$.

## Issues

- (minor) Section S41808 of the note does not state $A_{64\pm2^{6-j}}=2^{2j}N_j$ explicitly. It follows from the two sentences given, and the script computes exactly this.
- (minor) The certificate relies on `assert` statements. A run under `python -O` would skip them and still print. The brief's run printed the expected output, and I assume a normal run. A future verifier could raise exceptions instead of using `assert`.
- (minor) The slack is small but positive. In $\log_2$ the margin is about $2\times10^{-4}$ in step 8, and $q_0$ exceeds $q$ by about $5\times10^{-6}$ in exponent. Both are certified exactly, so this does not affect truth.

Verdict: Correct
