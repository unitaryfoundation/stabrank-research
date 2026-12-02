# 02 What a target must achieve, and Koszul bounds on the candidates

## 1. The gain factor and the threshold for 0.07

Let $W$ be a semidirect sum along $A$ of $S$ *full* pieces on a $b$-qubit block, $d=2^b$. A full piece is $E_{AB}(2^j)\otimes E_{AC}(2^{b-j})$, with the $j$ qubits of a set $J$ going to $B$ and the others to $C$. Assume the pieces come in $B\leftrightarrow C$ symmetric pairs, as the layers below do. Then:
- Li's inequality [[S43100]] and AM-GM on each pair give $\log_2\phi(W)\ge t_A\log_2S+b\frac{t_B+t_C}2$.
- Proposition 1 of `01-configuration.md` gives the rate
$$\tfrac{t_B+t_C}2-1+c\,t_A,\qquad c=1-\tfrac1b\log_2\rho,\quad\rho=|G|/S.$$
- For $\mathcal L_1$, $\rho=\frac32$ at $b=1$, so $c=a=0.41504$.
- Inserting [[S43101]] with $k=2c\in(\frac12,1]$, as in S43103, gives the rate $c-\frac12+\frac1{16c}$.
- This is $\ge0.07$ iff $c\ge c^*\approx0.4219$. The required ratios are
$$\rho\le2^{b(1-c^*)}=2^{0.5781b}:\qquad b=2:\ 2.229,\quad b=3:\ 3.33,\quad b=4:\ 4.96 .$$

**Constraint.** The bar is low (from $a=0.4150$ to $0.4219$), but $|G|\ge\underline R(W)$. So a target needs $\underline R(W)\le\rho S$.

## 2. Candidates and bounds

The script is `koszul.py`. A piece is given by its set $J$ of qubits sent to $B$. The script prints Koszul-flattening lower bounds $\operatorname{rank}T_{A'}^{\wedge p}/\binom{n-1}{p}$, with $A'$ a random $n=2p+1$-dimensional restriction of $A$; the full-$A$ bound is at $p=1$. All pieces use the natural identification of $A$ that $W^{\otimes b}$ induces ("untwisted"); one twisted case is marked.

| $b$ | pieces | $S$ | $B=C$ dim | Koszul $\underline R\ge$ | $\rho\ge$ | needed $\rho\le$ | $\mathcal L_1^{\otimes b}$ ratio |
|---|---|---|---|---|---|---|---|
| 1 | $\{0\},\emptyset$ ($\mathcal L_1$ target) | 2 | 3 | 3 | 1.5 | - | 1.5 |
| 2 | all four ($W\otimes W$) | 4 | 9 | 9 | 2.25 | 2.229 | 2.25 |
| 2 | $\{0\},\{1\}$ (middle layer) | 2 | 4 | 6 | 3 | 2.229 | 2.25 |
| 2 | five $\{0\}$ (= $\langle2,2,5\rangle$), $\{01\},\emptyset$ | 7 | 15 | 18 | 2.571 | 2.229 | 2.25 |
| 2 | same, three $\{0\}$ and two $\{1\}$ (twisted) | 7 | 15 | 18 | 2.571 | 2.229 | 2.25 |
| 3 | layers 1 and 2 | 6 | 18 | 21 | 3.5 | 3.33 | 3.375 |
| 4 | layer 2 | 6 | 24 | 40 | 6.67 | 4.96 | 5.06 |
| 4 | layers 1 to 3 | 14 | 64 | 70 ($p=3$) | 5.0 | 4.96 | 5.06 |

Reading the table:
- **Two qubits.** With $|G|\le16$, the only piece multisets whose flattening ratio stays below 2.229 contain $\langle2,2,5\rangle$-type parts plus at most one $E_{AB}(4)$ and one $E_{AC}(4)$ (count in `01`, Section 2(b)). This needs $|G|=15$ and $\underline R(W)=15$. Both identifications tested have border rank at least 18. For an arbitrary identification of the five pieces, Strassen's equations give only $15$, one short of excluding the case. So $b=2$ is closed only for the two identifications tested.
- **Middle layers lose.** They have border rank well above their flattening rank, so they are worse than $\mathcal L_1^{\otimes b}$.
- **Four qubits, layers 1 to 3.** The bound $70$ gives $\rho\ge5.0$, between the needed $4.96$ and $\mathcal L_1^{\otimes4}$'s $5.0625$. If $\underline R=70$ were attained it would give $c=0.4195>a$, a rate of $0.0685$: above 0.0656, below 0.07.

At $p=4$ ($n=9$) the four-qubit row gives only $67.2$ (rank 4704). The best lower bound stays $70$, and the trivial upper bound is $81$ (restriction of $W^{\otimes4}$).
- The row beats $\mathcal L_1$ only if $\underline R=70$ exactly, since $71/14>(\frac32)^4$.
- It cannot reach 0.07, since $70/14=5.0>4.96$.

**Five qubits, layers 1 to 4** ($S=30$, $B=C=210$):
- Koszul gives $150$, $166.7$ and $175$ at $p=1,2,3$ ($n=3,5,7$), all below the flattening rank $210$. The full-$A$ $p=1$ step exceeded the 6 GiB cap and was killed by `run_capped`.
- So the best lower bound is $210$, ratio $7.0$, against $7.41$ needed for 0.07 and $(\frac32)^5=7.59$ for $\mathcal L_1$. The trivial upper bound is $243$.
- The row is undecided: Koszul flattenings are too weak at this size.

## 3. A pattern

In every row, the Koszul bound is at least $(\frac32)^bS$, the value at which $\rho$ equals $\mathcal L_1$'s:
- $b=2$: middle layer $6\ge4.5$; $\langle2,2,5\rangle$ mixture $18\ge15.75$;
- $b=3$: $21\ge20.25$;
- $b=4$: $40\ge30.4$, and $70$ against $70.9$ (the one row still open).

**Conjecture (method barrier, not carded).** Every semidirect sum of $S$ full pieces on $b$ qubits has $\underline R\ge(\frac32)^bS$.

The conjecture would mean the configuration method with Li's inequality cannot beat $\mathcal L_1$.

**Cannot be unconditional.** For pieces $\langle2^{b/2},2^{b/2},R\rangle$ with $R\to\infty$, the asymptotic rank per piece is about $2^{b(\omega-1)/2}$. So the conjecture asymptotically needs $\omega\ge1+2\log_2\frac32\approx2.17$. Under S43101 itself, $\omega\ge2.25$ (Section 7 of the S41810 notes: $2^\Sigma\le2^{\omega}$, $\Sigma\ge2.25$ at $k=1$). The two effects are tied: a spectral point good enough for the bound also makes matrix-multiplication pieces expensive.
