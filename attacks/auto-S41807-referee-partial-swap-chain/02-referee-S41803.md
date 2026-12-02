# Referee report: S41803

## Card and statement summary

S41803 (lemma, "Random outer linear codes suppress the total weight of competing partial swaps"). For a binary linear code $C_0\le\mathbb F_2^L$, integers $b_i\ge1$, $d_b(z)=\sum_ib_iz_i$, $\lambda>0$ and $I_0=-\log_2(|C_0|^{-1}\sum_{z\in C_0}2^{-\lambda d_b(z)})$: for every $0<I'<I_0$ and every sufficiently large $m$ there is $H\le C_0^m$ of dimension $r=\lfloor mI'\rfloor$ with $\sum_{0\ne h\in H}2^{-\lambda d_b^{(m)}(h)}\le(2^r-1)2^{-mI_0}<2^{-m(I_0-I')}$; and if every word of $C_0$ has Hamming weight divisible by $8$, so does every word of $H$.

## What I read

- `ledger/cards/S41803-random-linear-subcode-for-weighted-partial-swaps.md` (Statement, Description). Its `uses` list is empty.
- `attacks/round65-exponent/exponent-proof.md`, preamble (lines 1-12) and section "S41803" (lines 44-61).
- The related card S41802, to confirm that $d_b^{(m)}$ is the expanded swap weight used there.

## Step-by-step check

1. **Range of $I'$.** The $z=0$ term contributes $1$, so the average is at least $|C_0|^{-1}$ and $I_0\le\dim C_0$. If $C_0=\{0\}$ then $I_0=0$ and the Statement is vacuous. If $C_0\ne\{0\}$, every nonzero word has $d_b(z)\ge1$, its term is below $1$, so the average is below $1$ and $I_0>0$. No hidden hypothesis is needed.

2. **Random map.** Let $g_1,\dots,g_r$ be independent uniform in $C_0^m$ and $G a=\sum_ia_ig_i$. For fixed $a\ne0$ pick $i$ with $a_i=1$; then $Ga=g_i+(\text{independent of }g_i)$ is uniform in $C_0^m$. Verified.

3. **Factorization.** A uniform element of $C_0^m=C_0\times\dots\times C_0$ has independent uniform blocks, and $2^{-\lambda d_b^{(m)}(h)}=\prod_j2^{-\lambda d_b(h^{(j)})}$. So $\mathbb E\,2^{-\lambda d_b^{(m)}(Ga)}=\big(|C_0|^{-1}\sum_{z}2^{-\lambda d_b(z)}\big)^m=2^{-mI_0}$, and by linearity $\mathbb E\sum_{a\ne0}2^{-\lambda d_b^{(m)}(Ga)}=(2^r-1)2^{-mI_0}$. Matches the displayed expectation in the proof note. Verified.

4. **Existence.** The sample space is finite, so some $G$ has $\Sigma_G:=\sum_{a\ne0}2^{-\lambda d_b^{(m)}(Ga)}\le(2^r-1)2^{-mI_0}$. Verified.

5. **Injectivity.** $(2^r-1)2^{-mI_0}<2^{r-mI_0}\le2^{m(I'-I_0)}<1$, using $r\le mI'$ and $I'<I_0$. If $Ga=0$ for some $a\ne0$, that term equals $2^0=1$ and $\Sigma_G\ge1$, a contradiction. So $G$ is injective and $H=G(\mathbb F_2^r)$ has dimension $r$. This holds for every $m\ge1$ (for $r=0$, $H=\{0\}$ and the sum is empty), so "every sufficiently large $m$" is satisfied a fortiori. Verified.

6. **The bound on $H$.** $G$ is a bijection from $\mathbb F_2^r\setminus\{0\}$ onto $H\setminus\{0\}$, so $\sum_{0\ne h\in H}2^{-\lambda d_b^{(m)}(h)}=\Sigma_G\le(2^r-1)2^{-mI_0}$. The strict inequality $(2^r-1)2^{-mI_0}<2^{-m(I_0-I')}$ is $2^r-1<2^{mI'}$, true since $2^r\le2^{mI'}$. Verified.

7. **Divisibility.** $H\le C_0^m$; the Hamming weight of $h$ in the $mL$ control coordinates is $\sum_j|h^{(j)}|$, a sum of multiples of $8$. Verified.

## Issues

- (minor) The proof note says injectivity holds "for large $m$"; it holds for every $m$ by step 5. This makes the note's claim weaker than necessary, not wrong.
- (minor) The proof section does not spell out the block factorization of step 3, the existence-below-the-mean step, or the divisibility clause; the card's Description gives all three and each is immediate.
- (minor) The proof note uses $d$ both for $\dim C_0$ and for the swap weight $d(h)$. No effect on correctness.

## Verdict

Every essential step checked, with the quantifiers on $I'$, $m$ and $r$ exactly as stated.

Verdict: Correct
