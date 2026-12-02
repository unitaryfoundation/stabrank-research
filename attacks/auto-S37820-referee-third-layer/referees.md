# Referee reports

Each section below is one referee's report, moved here unchanged by `scripts/consolidate_round.py` (only the heading levels were shifted).

# 01-referee-s37820

## Referee report: S37820 (third layer $n^{32/25}$, explicit ranges)

Referee: fresh-context agent, 2026-12-02. Proof read: `attacks/round57-layer-three/02-increment-law.md` Section 1.2 and the Section 1 inputs; ranges from `05-referee-02a.md` Section 1.5 checked independently.

Inputs read: cards S37820, S37701 (deprecated), S37700, S37385, S3796, S0314, S0030, S0001, S0004; `02-increment-law.md` Sections 1.1, 1.2, 1.5; `05-referee-02a.md` (ranges only, re-derived below). No numerics. I assume the Statements of the refereed cards S37700, S37385, S3796, S0314, S0030 and nothing from their Descriptions.

Convention. "$X\ge Y\,2^{-O(\sqrt{\log m})}$ for every $m\ge1$, absolute constant" is read as: there is an absolute $C$ with $X\ge Y\,2^{-C\sqrt{\log_2 m}}$ for all $m\ge1$. At $m=1$ the factor is $1$, so the claim there is $X\ge Y$; for $m\ge2$, $\sqrt{\log_2 m}\ge1$, so any bounded range of $m$ and any constant factor can be absorbed into $C$ as long as $X\ge1$.

### 1. Hypotheses of S37700 in each application

S37700 Statement: $\Psi\ne0$ on a finite qubit set $R$, $W_m$ on a disjoint block $C$, $m\ge8$; conclusion $\chi(\Psi\otimes W_m)\ge(m^2\chi(\Psi))^{2/5}2^{-C_0\sqrt{\log(m\chi(\Psi))}}$, $C_0$ absolute.

- $\Psi=W_m\otimes W_m$ on $R=B_1\sqcup B_2$, $C=B_3$: $\Psi\ne0$ for every $m\ge1$; $|R|=2m$ finite; $C$ disjoint. Hypotheses met for $m\ge8$. A permutation of qubits maps stabilizer states to stabilizer states, so $\chi(\Psi\otimes W_m)=\gamma_3(m)$ whatever the block order.
- $\Psi=W_m^{\otimes(k-1)}$, $k\ge2$: nonzero, finite support; met for $m\ge8$. (At $k=1$ there is no application: $\gamma_1(m)=\lceil m/2\rceil$ is S0030.)
- $\Psi=D^b_2$ on $b$ qubits, block $C$ of size $a$: $D^b_2\ne0$ iff $b\ge2$; S37700 needs $a\ge8$. Both ranges are in the Statement. For $b\in\{0,1\}$ the left side is $0$ and the clause would be false, which is why S37701 was corrected; S37820 fixes this.

The form of the bound is used exactly: the exponent penalty is $\sqrt{\log(m\chi(\Psi))}$, with the true $\chi(\Psi)$, not a lower bound for it. This matters in point 2.

### 2. Monotonicity in $g$, absorption of factors, small $m$

**The monotonicity claim is not literally true, but it is not needed.** With $L=\log_2(mg)$, $\log_2$ of the bound is $\frac25\log_2m+\frac25L-C_0\sqrt L$, whose derivative in $L$ is $\frac25-\frac{C_0}{2\sqrt L}$, negative for $L<(5C_0/4)^2$. So "increasing in $g$" (card Description; also `05-referee-02a.md` 1.4, 1.5) fails for small $mg$. The correct step bounds the two factors separately, using a lower bound for $g$ in the main factor and an upper bound in the penalty:
$$(m^2g)^{2/5}2^{-C_0\sqrt{\log(mg)}}\ \ge\ (m^2g_-)^{2/5}\,2^{-C_0\sqrt{\log(mg_+)}}\qquad(g_-\le g\le g_+).$$
Third layer: $g=\gamma(m,m)$, $g_-=m^{6/5}2^{-C_1\sqrt{\log m}}$ (S37385, absolute $C_1$), $g_+=\lceil m/2\rceil^2\le m^2$ (S0030 and the tensor product of optimal decompositions). Then $\log(mg_+)\le3\log m$ and
$$\gamma_3(m)\ge m^{\frac25(2+\frac65)}\,2^{-\frac25C_1\sqrt{\log m}-C_0\sqrt3\sqrt{\log m}}=m^{32/25}2^{-C_2\sqrt{\log m}},\quad C_2=\tfrac25C_1+\sqrt3C_0,$$
for every $m\ge8$, $C_2$ absolute. The card's sentence "$\log(mg)=O(\log m)$" is exactly the upper bound used here, so the Description contains the right ingredients; only the word "increasing" is inaccurate (Minor, M1).

On S37385's range: its Statement gives no range. If it holds only for $m\ge m_0$ (absolute), then for $2\le m<m_0$ the inequality $\gamma(m,m)\ge1\ge m^{6/5}2^{-C_1\sqrt{\log_2m}}$ holds once $C_1\ge\frac65\sqrt{\log_2m_0}$, and at $m=1$ it reads $1\ge1$. So $g_-$ is valid for every $m\ge1$ with an absolute constant either way.

**Small $m$.** For $1\le m\le7$, S37700 does not apply. $\gamma_3(m)\ge1$ (nonzero vector). At $m=1$ the right side is $1$. For $2\le m\le7$, $m^{32/25}2^{-C\sqrt{\log_2m}}\le1$ as soon as $C\ge\frac{32}{25}\sqrt{\log_2 7}\approx2.15$. So $C=\max(C_2,3)$ gives the clause for every $m\ge1$, absolute. Correct.

### 3. The recursion for $e_k$

Claim $P(k)$: there is $C^{(k)}$ with $\gamma_k(m)\ge m^{e_k}2^{-C^{(k)}\sqrt{\log m}}$ for every $m\ge1$.

- $k=1$: $\gamma_1(m)=\lceil m/2\rceil\ge m/2\ge m\,2^{-\sqrt{\log_2m}}$ for $m\ge2$, and $=1$ at $m=1$. So $C^{(1)}=1$.
- $k-1\to k$ ($k\ge2$), $m\ge8$: S37700 with $\Psi=W_m^{\otimes(k-1)}$, $g=\gamma_{k-1}(m)$, $g_-=m^{e_{k-1}}2^{-C^{(k-1)}\sqrt{\log m}}$, $g_+=\lceil m/2\rceil^{k-1}$, so $mg_+\le m^k$. Point 2's splitting gives
$\gamma_k(m)\ge m^{\frac25(2+e_{k-1})}2^{-(\frac25C^{(k-1)}+\sqrt k\,C_0)\sqrt{\log m}}$. Small $m\le7$ absorbed as in point 2 (needs $C\ge e_k\sqrt{\log_27}$, and $e_k<\frac43$). So $P(k)$ holds with $e_k=\frac25(2+e_{k-1})$ and a constant depending only on $k$.

Arithmetic, by hand. Fixed point: $e=\frac25(2+e)\iff\frac35e=\frac45\iff e=\frac43$. Then $e_k-\frac43=\frac25(e_{k-1}-\frac43)$ and $e_1-\frac43=-\frac13$, so $e_k=\frac43-\frac13(\frac25)^{k-1}$.
- $e_2=\frac25\cdot3=\frac65$; closed form $\frac43-\frac13\cdot\frac25=\frac{20}{15}-\frac2{15}=\frac{18}{15}=\frac65$.
- $e_3=\frac25(2+\frac65)=\frac25\cdot\frac{16}5=\frac{32}{25}$; closed form $\frac43-\frac13\cdot\frac4{25}=\frac{100}{75}-\frac4{75}=\frac{96}{75}=\frac{32}{25}$.
- $e_4=\frac25(2+\frac{32}{25})=\frac25\cdot\frac{82}{25}=\frac{164}{125}$; closed form $\frac43-\frac13\cdot\frac8{125}=\frac{500-8}{375}=\frac{492}{375}=\frac{164}{125}$.
All agree. The sequence increases to $\frac43$.

The $k=3$ clause with an absolute constant: the card's route uses S37385 for $g_-$ (absolute $C_1$) rather than the induction from $k=1$, giving $C_2=\frac25C_1+\sqrt3C_0$ (point 2). Both routes give absolute constants at fixed $k=3$ anyway. Note $e_2$ from the recursion is S37700 at $\Psi=W_m$, consistent with S37385.

### 4. Transfer to Dicke states

**The cut (re-derived; it is the Statement of refereed S3796, $\chi(D^{km}_k)\ge\chi(W_m^{\otimes k})$ for every $k,m\ge1$).** $P_l=\frac12(I-Z^{B_l})$ with $Z^{B_l}=\prod_{i\in B_l}Z_i$ acts diagonally, keeping $|x\rangle$ iff $|x_{B_l}|$ is odd. On $\sum_{|x|=k}|x\rangle$ the product $\prod_{l=1}^kP_l$ keeps $x$ with $|x_{B_l}|\ge1$ odd for all $l$; since $\sum_l|x_{B_l}|=k$ and there are $k$ blocks, $|x_{B_l}|=1$ for every $l$. Conversely every such $x$ has weight $k$. So the image is $\sum_{x:\,|x_{B_l}|=1\,\forall l}|x\rangle=\bigotimes_l(\sum_{j\in B_l}|e_j\rangle)$, which is $W_m^{\otimes k}$ up to the normalisation of S0004 ($\chi$ is scale-invariant). Exact. Each $P_l$ is $\frac12(I-P)$ for a Hermitian Pauli $P$, which sends a stabilizer state $s$ to $s$, to $0$, or to a stabilizer state (if $\pm P$ is not in the stabilizer group of $s$, the result is a nonzero stabilizer state, the joint $+1$ eigenvector of a modified group); equivalently it multiplies the amplitude by the indicator of an affine hyperplane. So stabilizer states go to stabilizer states or $0$, and applying it to a decomposition of $D^{km}_k$ gives $\chi(W_m^{\otimes k})\le\chi(D^{km}_k)$. Correct.

**From $n$ to $m=\lfloor n/k\rfloor$.** For $n\ge k$, $m\ge1$ and $km\le n$. S0314 (for $1\le k\le n'-1$, $\chi(D^{n'}_k)\ge\chi(D^{n'-1}_k)$) applied for $n'=n,n-1,\dots,km+1$ (each has $n'-1\ge km\ge k$) gives $\chi(D^n_k)\ge\chi(D^{km}_k)\ge\gamma_k(m)$.

**Exponent in $n$.** For $n\ge k$: $m=\lfloor n/k\rfloor\ge\frac nk-\frac{k-1}k\ge\frac n{2k}$ when $n\ge2k-2$, and for $k\le n<2k-2$, $m=1\ge\frac n{2k}$ too. So $m^{e_k}\ge(2k)^{-e_k}n^{e_k}$ and $\sqrt{\log m}\le\sqrt{\log n}$. The factor $(2k)^{-e_k}\ge(2k)^{-4/3}$ is absorbed into $2^{-O_k(\sqrt{\log n})}$ for $n\ge2$; at $n=1$ ($k=1$) both sides are $1$. At $k=3$: $(6)^{-32/25}$ is an absolute constant, so $\chi(D^n_3)\ge n^{32/25}2^{-C\sqrt{\log n}}$ for every $n\ge3$ with absolute $C$ (at $n=3,4,5$, $m=1$ and the bound reads $1\ge n^{32/25}2^{-C\sqrt{\log_2n}}$, fine for $C\ge\frac{32}{25}\sqrt{\log_25}$). The ranges $n\ge3$, $n\ge k$ are exactly where $D^n_k\ne0$. Correct.

### 5. The $W_a\otimes D^b_2$ clause

S37700 with $\Psi=D^b_2$ ($b\ge2$, so $\Psi\ne0$) and block size $a\ge8$; $g=\chi(D^b_2)$.
- $g_-=b^{6/5}2^{-C_1\sqrt{\log b}}$ (S37385, absolute $C_1$; for small $b\ge2$ absorbed as in point 2, since $g\ge1$).
- $g_+=\binom b2\le b^2$ (the $\binom b2$ basis vectors are stabilizer states).
- Then $\log(ag_+)\le\log(ab^2)\le2\log(ab)$ and $\sqrt{\log b}\le\sqrt{\log(ab)}$, so
$$\chi(W_a\otimes D^b_2)\ \ge\ (a^2b^{6/5})^{2/5}\,2^{-\frac25C_1\sqrt{\log b}-C_0\sqrt{2\log(ab)}}\ \ge\ (a^2b^{6/5})^{2/5}\,2^{-C_3\sqrt{\log(ab)}},$$
$C_3=\frac25C_1+\sqrt2C_0$, absolute. Since $a\ge8$, $b\ge2$, $\log_2(ab)\ge4$ and the expression is defined. Exponent form: $(a^2b^{6/5})^{2/5}=a^{4/5}b^{12/25}$. Correct, with the ranges $a\ge8$ (needed for S37700; the Statement claims nothing for $a\le7$) and $b\ge2$ (needed, see point 1).

### 6. Does the Statement claim more than is proved

- "$\gamma_3(m)\ge\dots$ for every $m\ge1$, absolute constants": proved (points 2, 3), with small $m$ absorbed.
- "$\chi(D^n_3)\ge\dots$ for every $n\ge3$, absolute constants": proved (point 4).
- "For each fixed $k\ge1$ \dots $O_k$, every $m\ge1$, every $n\ge k$": proved by induction (point 3) and the cut (point 4); the constants depend on $k$ only, as stated.
- The closed form of $e_k$: correct (point 3).
- $W_a\otimes D^b_2$, $a\ge8$, $b\ge2$, absolute constant: proved (point 5).
- Nothing in the Statement asserts a numerical threshold, optimality, or a statement about $D^n_k$ outside $n\ge k$. The Statement does not over-claim.

Dependencies: every input is in `uses` (S0030 for $k=1$ and for the trivial upper bound $\gamma(m,m)\le\lceil m/2\rceil^2$; S37385; S37700; S3796; S0314; S0001, S0004). The trivial upper bounds $\gamma_{k-1}(m)\le\lceil m/2\rceil^{k-1}$ and $\chi(D^b_2)\le\binom b2$ need no card. The S3796 proof pointer is a `writeup/` file, which may be absent from a checkout, but S3796 is refereed and its clause is re-proved in `02-increment-law.md` 1.2 and above.

### Issues

- **M1 (Minor).** The card's Description, and `02-increment-law.md` 1.2 implicitly, justify plugging in the lower bound on $\gamma(m,m)$ by "the bound is increasing in $g$". With a fixed constant $C_0$, $g\mapsto(m^2g)^{2/5}2^{-C_0\sqrt{\log(mg)}}$ is decreasing while $\log_2(mg)<(5C_0/4)^2$. The correct step (point 2) uses the lower bound in the main factor and the upper bound $g\le\lceil m/2\rceil^{k-1}$ (resp. $\binom b2$) in the penalty; the card already states $\log(mg)=O(\log m)$, so only the wording is off. No effect on the Statement.
- **M2 (Minor).** S37385's Statement gives no range for $m$ or $n$; the absolute-constant reading for all $m\ge1$ (resp. $n\ge2$) follows by absorption since the left side is $\ge1$ (point 2). Worth making explicit, not a gap.
- **M3 (Minor).** The $k=1$ case of the layer-$k$ clause is S0030 alone, not an application of S37700; the Description's "induction with $\Psi=W_m^{\otimes(k-1)}$" starts at $k=2$. Cosmetic.

No Wrong and no Gap found.

Verdict: Correct
