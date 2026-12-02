# Claim: orthogonal Pauli splitting for the capture of T powers (S42900)

Agent C, 2026-12-02 (run 19). Card ids reserved: S43500 to S43539 (PR 113 holds S43460-S43499).

## Card and link to the goals

S42900 (CAP$_\gamma$, live; refereed chain S42901 to S41800) asks for $\gamma<\frac12$ and $C$ with
$\log_2f^*(d)\le Cd^\gamma$, where $f^*(d)=\sup_n\sup_W\mathrm{cap}_W(T^{\otimes n})/F^n$ over
$d$-dimensional stabilizer spans $W$, $F=\cos^2(\pi/8)$, $\xi=1/F$. Known: $f^*(2)=2$ (S41819),
$\log_2f^*(d)\le12\sqrt{d\log_2(2d)}$ (S2305(1)), and EXT$_\gamma$ implies CAP$_\gamma$ (S42902).
No attempt is recorded on S42900.

## Why capture, not extent

Capture is exactly additive over orthogonal sums: if $W\subseteq V_+\oplus V_-$ with
$V_+\perp V_-$, then $\mathrm{cap}_W\le\mathrm{cap}_{V_+}+\mathrm{cap}_{V_-}$. For a signed Pauli
$P$ with projectors $\Pi_\pm$, $W\subseteq\Pi_+W\oplus\Pi_-W$, and each $\Pi_\pm W$ is again a
stabilizer span. The extent recursions lose a factor 2 per level (S2301, S40761); a split of the
capture loses nothing. And the T-specific factor appears at the leaves: for $P=Z_1$,
$\Pi_+T^{\otimes n}=2^{-1/2}|0\rangle\otimes T^{\otimes(n-1)}$, so the $+$ side is measured
against $\frac12F^{n-1}=\frac\xi2F^n$, a gain of $\xi/2<1$.

## Method

1. Split lemma: $\mathrm{cap}_W(\psi)\le\sum_\sigma\mathrm{cap}_{\Pi_\sigma W}(\Pi_\sigma\psi)$
   over the sign patterns of a commuting Pauli set, with
   $\sum_\sigma\dim\Pi_\sigma W\le\sum_i2^{q-r_i}$.
2. Leaf values for $\psi=T^{\otimes n}$: the stabilizer fidelity of $\Pi_\sigma T^{\otimes n}$ for
   $Z$-type and $\{X,Y\}$-type groups (single-qubit gains $\xi/2$ and $1$).
3. Recursion: which spans close at $\log_2f\le Cd^\gamma$ ($\gamma<\frac12$), and the exact class
   left over (expected: spans with no heavy Pauli, as in the extent attempts on S39565).
4. Before each card: search the capture and T-state object indexes.

## Log

- 2026-12-02: claim opened (PR 114).
- 2026-12-02 (run 19): `#01-split-lemma` proves the split lemma and the single-qubit leaf
  factors. Single-qubit splits alone cannot even reprove $f^*(2)\le2$ (the pair
  $|+\rangle^{\otimes k},|{+i}\rangle^{\otimes k}$ never shrinks), so the next step combines the
  splits with the product dictionary bound S41670 and the fidelity gap of S41819.
- 2026-12-02 (run 20): one-sided absorptions (a Pauli fixing all but $b$ states, all with the
  same sign) cost an additive $f^*(b)$ each, but up to $n$ of them are needed and $n$ is not
  bounded by $d$; the code masses $F^j$ of S4550 on the orthogonal flag pieces only restate S4550.
  Stalled. `#02-sector-lemma` instead extends the sector proof of S41670 from the
  $\{|+\rangle,|{+i}\rangle\}$ dictionary to every subspace: capture is controlled by a
  Euclidean capture $g_U$ in dictionary coordinates, averaged over a random qubit set $U$.
- 2026-12-02 (run 21): `#03-sector-numerics`: exact comparison of the sector bound with the
  true capture at $n=3,4$ (`sector_test.py`). At the spans of largest capture the bound is
  within a factor $1.3$; it is loose (factor up to $14$) only on spans that capture almost
  nothing. Coordinates of the six one-qubit states and one entangled example computed: $g_U(s)$
  can exceed $1$ for entangled $s$, so no termwise bound $g_U(W)\le\sum_ig_U(s_i)$ with
  $g_U(s_i)\le1$ is available.
- 2026-12-02 (run 22): Lemma 4 carded as S43500 (proved; novelty: only S41670 in the ledger
  uses the sector expansion). Fresh referee started (`referees.md#01-referee-s43500`).
- 2026-12-02: referee verdict Correct, no required fixes; S43500 set refereed. Optional fixes
  applied (heuristic-search wording on the card; the scalar $\sqrt2e^{i\pi/4}$ in note 03).

# 01-split-lemma

Notation as in S42900: $\psi=T^{\otimes n}$, $F=\cos^2\frac\pi8$, $\xi=1/F=4-2\sqrt2$,
$\mathrm{cap}_V(\phi)=\|P_V\phi\|^2$. For a signed Hermitian Pauli $P$, $\Pi_\pm=\frac12(I\pm P)$.

**Lemma 1 (split).** For every subspace $W$, every vector $\phi$ and every $P$,
$\mathrm{cap}_W(\phi)\le\mathrm{cap}_{\Pi_+W}(\phi)+\mathrm{cap}_{\Pi_-W}(\phi)$. If
$W=\mathrm{span}(s_1,\dots,s_d)$ with stabilizer states $s_i$, then each $\Pi_\pm W$ is spanned by
the nonzero $\Pi_\pm s_i$, which are multiples of stabilizer states, and
$\dim\Pi_\pm W\le d_\pm:=\#\{i:\Pi_\pm s_i\ne0\}$. Here $d_++d_-=d+b$, with $b$ the number of
$s_i$ that are not eigenvectors of $P$.

*Proof.* $w=\Pi_+w+\Pi_-w$, so $W\subseteq\Pi_+W\oplus\Pi_-W$, and the two summands are
orthogonal, so the projector onto their sum is $P_{\Pi_+W}+P_{\Pi_-W}$; capture is monotone in
the subspace. If $\pm P\in G_i$ (the stabilizer group of $s_i$), $\Pi_\pm s_i\in\{0,s_i\}$.
Otherwise $P$ anticommutes with some $g\in G_i$, so $\|\Pi_\pm s_i\|^2=\frac12$ and
$\sqrt2\,\Pi_\pm s_i$ is the stabilizer state of $\langle\pm P,\{h\in G_i:hP=Ph\}\rangle$. $\square$

No factor is lost: the extent recursions pay a factor 2 per split (S2301, S40761).

**Lemma 2 (single-qubit leaves).** Let $P=\sigma_j$ be a one-qubit Pauli on qubit $j$ with
eigenvectors $e_\pm$. Then $\Pi_\pm W=e_\pm\otimes W'_\pm$ with $W'_\pm$ an $(n-1)$-qubit
stabilizer span of dimension at most $d_\pm$, $\Pi_\pm\psi=\langle e_\pm|T\rangle\,e_\pm\otimes
T^{\otimes(n-1)}$, and
$$\frac{\mathrm{cap}_W(\psi)}{F^n}\le\begin{cases}f^*(d_+)+(\xi-1)f^*(d_-),&\sigma\in\{X,Y\}\ (e_+\in\{|+\rangle,|{+i}\rangle\}),\\[2pt]\frac\xi2\big(f^*(d_+)+f^*(d_-)\big),&\sigma=Z.\end{cases}$$

*Proof.* $(\langle e_\pm|\otimes I)s_i$ is a multiple of a stabilizer state or $0$. Then
$\mathrm{cap}_{\Pi_\pm W}(\psi)=|\langle e_\pm|T\rangle|^2\,\mathrm{cap}_{W'_\pm}(T^{\otimes(n-1)})
\le|\langle e_\pm|T\rangle|^2f^*(d_\pm)F^{n-1}$. The weights are
$|\langle+|T\rangle|^2=|\langle{+i}|T\rangle|^2=F$, $|\langle-|T\rangle|^2=|\langle{-i}|T\rangle|^2
=1-F$ and $|\langle0|T\rangle|^2=|\langle1|T\rangle|^2=\frac12$; divide by $F^n$ and use
$(1-F)/F=\xi-1$, $1/(2F)=\xi/2$. $\square$

Numerics: $\xi-1=0.1716$, $\xi/2=0.5858$. A $Z$ split gains when both sides are smaller than
$d$; an $X$ or $Y$ split is free on the $+$ side.

**Remark 3 (what single-qubit splits cannot do).** Take $W=\mathrm{span}(|+\rangle^{\otimes k},
|{+i}\rangle^{\otimes k})$, the span that gives $f^*(2)=2$ (S41819, S42900). On every qubit an
$X$ split gives $(d_+,d_-)=(2,1)$, a $Y$ split $(2,1)$, a $Z$ split $(2,2)$, so Lemma 2 gives
at best $f^*(2)+(\xi-1)f^*(1)$: the recursion never closes. Every one-qubit split keeps the
two optimal product states on the same side or loses $\xi$. So the core of S42900 for this
method is the product dictionary $\{|+\rangle,|{+i}\rangle\}^{\otimes n}$, where S41670 already
proves subadditive capture by a Gram argument. Next: split down to spans whose states have
fidelity near $F^n$, use the gap $F_2(n)=\frac12F^{n-2}$ (S41819) for the rest.

# 02-sector-lemma

Notation of S41670: $\rho=2^{-1/2}$, $u'_0,u'_1$ the vectors $|+\rangle,|{+i}\rangle$ with the
phases of S41670, so that $\langle u'_a,u'_b\rangle=\rho^{[a\ne b]}$ and $\langle u'_a,T\rangle=\beta$
with $|\beta|^2=F$; $u'_A=\bigotimes_ju'_{A_j}$ for $A\in\{0,1\}^n$. These $2^n$ vectors are a
basis, so every $w$ has unique *dictionary coordinates* $\mu_w\in\mathbb C^{2^n}$,
$w=\sum_A\mu_w(A)u'_A$. For $U\subseteq[n]$ let $\pi_U\mu(A_U)=\sum_{A_{U^c}}\mu(A)$ (marginal) and
$\mathbf 1_U$ the all-ones vector on $\{0,1\}^U$; $\|\cdot\|_2$ is the Euclidean norm of coordinates.

**Lemma 4 (sector lemma).** Let $W$ be any subspace, $V=\{\mu_w:w\in W\}$, and
$g_U=\|P_{\pi_UV}\mathbf 1_U\|_2^2$ (Euclidean projection onto $\pi_UV\subseteq\mathbb C^{2^{|U|}}$).
Let $U$ contain each qubit independently with probability $1-\rho$. Then
$$\mathrm{cap}_W(T^{\otimes n})\ \le\ \frac{F^n}{\mathbb E_U\,[g_U^{-1}]}\ \le\ F^n\,\mathbb E_U[g_U],$$
with $0^{-1}=\infty$. For $\dim W=1$ the first inequality is an equality.

*Proof.* $\langle T^{\otimes n},w\rangle=\bar\beta^n\sum_A\mu_w(A)$, so
$|\langle T^{\otimes n},w\rangle|^2=F^n|\Sigma|^2$ with $\Sigma=\sum_A\mu_w(A)=\langle\mathbf 1_U,
\pi_U\mu_w\rangle$ for every $U$. The Gram matrix is $\bigotimes_j(\rho J+(1-\rho)I)=\sum_U
(1-\rho)^{|U|}\rho^{n-|U|}I_U\otimes J_{U^c}$, hence $\|w\|^2=\mathbb E_U\|\pi_U\mu_w\|_2^2$
(S41670). Since $\pi_U\mu_w\in\pi_UV$, Cauchy-Schwarz gives $|\Sigma|^2\le g_U\|\pi_U\mu_w\|_2^2$.
Average: $\|w\|^2\ge|\Sigma|^2\,\mathbb E_U[g_U^{-1}]$. The second inequality is
harmonic $\le$ arithmetic mean. If $\dim W=1$, $\pi_UV$ is the line of $\pi_U\mu_w$ and
Cauchy-Schwarz is an equality for each $U$. $\square$

*Checks.*
- Top dictionary: if $W$ is spanned by $R$ of the $u'_A$, $\pi_UV$ is spanned by at most
  $\min(R,2^{|U|})$ coordinate vectors, so $g_U\le\min(R,2^{|U|})$: this is S41670.
- Trivial bound: $g_U\le\|\mathbf 1_U\|^2=2^{|U|}$ and $\mathbb E\,2^{-|U|}=F^n$ give $\mathrm{cap}\le1$.
- $\dim W=1$, $W=\mathbb Cs$ with $s$ a stabilizer state: the equality and
  $|\langle s,T^{\otimes n}\rangle|^2\le F^n$ (S4550) say $\mathbb E_U[g_U(s)^{-1}]\ge1$.

**What the marginals are.** The functional $\mu\mapsto\sum_a\mu(a)$ on one qubit is
$x\mapsto\langle T,x\rangle/\bar\beta$. Hence $\pi_U\mu_w$ is the coordinate vector, in the
dictionary on $U$, of the partial contraction $\bar\beta^{-|U^c|}(\langle T|^{\otimes U^c}\otimes
I_U)w$: the qubits outside $U$ are contracted against $T$. So $g_U$ is a Euclidean capture of
$\mathbf 1_U$ (the coordinate vector of $T^{\otimes U}$, up to a scalar) by the $|U|$-qubit
space $(\langle T|^{\otimes U^c}\otimes I)W$, of dimension at most $d$.

**Reduction.** CAP$_\gamma$ follows if, for every stabilizer span of dimension $d$,
$\mathbb E_U[g_U^{-1}]\ge2^{-Cd^\gamma}$; SA$_T$ (S41673) follows from $\mathbb E_U[g_U^{-1}]\ge1/d$.
The proof of S41670 is the case where $\pi_UV$ is spanned by coordinate vectors. In
coordinates the top dictionary is orthonormal although its Gram matrix is ill-conditioned. Next:
compute the coordinates of stabilizer states (product states:
$\mu_s=\bigotimes_j\mu_{s_j}$; the six one-qubit states), and test whether stabilizer spans are
well-conditioned in coordinates, which with $g_U(s)$ would bound $g_U$ by the sum over the terms.

# 03-sector-numerics

**One-qubit coordinates** ($u'_0=|+\rangle$, $u'_1=e^{-i\pi/4}|{+i}\rangle$, Gram
$\begin{pmatrix}1&\rho\\\rho&1\end{pmatrix}$, so $\mu=2\begin{pmatrix}1&-\rho\\-\rho&1\end{pmatrix}
(\langle u'_a,x\rangle)_a$):

| state | $\mu$ | $\|\mu\|_2^2$ | $\lvert\sum\mu\rvert^2=\lvert\langle T,x\rangle\rvert^2/F$ | $r=\lvert\sum\mu\rvert^2/\|\mu\|_2^2$ |
|---|---|---|---|---|
| $\lvert+\rangle$ | $(1,0)$ | $1$ | $1$ | $1$ |
| $\lvert{+i}\rangle$ | $(0,e^{i\pi/4})$ | $1$ | $1$ | $1$ |
| $\lvert0\rangle$ | $(\frac{1-i}{\sqrt2},i)$ | $2$ | $\xi/2$ | $\xi/4=0.293$ |
| $\lvert1\rangle$ | $(\frac{1+i}{\sqrt2},-i)$ | $2$ | $\xi/2$ | $0.293$ |
| $\lvert-\rangle$ | $(-i,\sqrt2i)$ | $3$ | $\xi-1$ | $(\xi-1)/3=0.057$ |
| $\lvert{-i}\rangle$ | $(\sqrt2e^{-i\pi/4},-e^{-i\pi/4})$ | $3$ | $\xi-1$ | $0.057$ |

For a product state $s=\bigotimes_js_j$, $\pi_U\mu_s=\prod_{j\notin U}\sum\mu_{s_j}\cdot
\bigotimes_{j\in U}\mu_{s_j}$, so $g_U(s)=\prod_{j\in U}r_j\le1$ and Lemma 4 gives back
$\prod_j|\langle s_j,T\rangle|^2/F$. For the entangled state $(|00\rangle+i|11\rangle)/\sqrt2$
(fidelity $\frac12=\frac{\xi^2}2F^2$, the second level of S41819) the coordinates are
$\sqrt2e^{i\pi/4}(-\rho,1,1,-\rho)$, and $g_{\{1\}}=2$, $g_{\{1,2\}}=0.114$: an entangled term can have
$g_U>1$, so the sum over $U$ must be kept whole.

**Exact comparison** (`sector_test.py n d_max starts steps seed`, local search over spans of
$d$ distinct stabilizer states; true $=\mathrm{cap}_W/F^n$, bound $=1/\mathbb E_U[g_U^{-1}]$):

| $n$ | $d$ | largest true found (its bound) | largest bound found (its true) | largest bound/true |
|---|---|---|---|---|
| 3 | 2 | 1.478 (1.478) | 1.577 (1.432) | 4.1 at true 0.059 |
| 3 | 3 | 1.549 (1.604) | 1.602 (1.537) | 6.8 at true 0.060 |
| 3 | 5 | 1.596 (1.607) | 1.608 (1.608) | 9.4 at true 0.097 |
| 4 | 2 | 1.195 (1.531) | 1.500 (1.188) | 3.3 at true 0.091 |
| 4 | 3 | 1.266 (1.622) | 1.733 (1.463) | 5.7 at true 0.014 |
| 4 | 4 | 1.486 (1.791) | 1.829 (1.417) | 7.3 at true 0.088 |

The search is heuristic: it missed the top states at $n=4$, $d=1$ in one target. At these
sizes $F^{-n}\le1.88$, so every $d\ge2$ is near the trivial ceiling, and the table only says
that Lemma 4 loses a constant factor where the capture is large. Small $n$ cannot test the
exponent in $d$.
