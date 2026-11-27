# Liu–Zhou and the exact stabilizer-rank goal

**Source check, 27 November 2026.** Theorem 1 of Liu–Zhou gives an absolute $c>0$ with $\chi(T^{\otimes n})\ge 2^{cn}$ for every $n\ge1$. Round 64 had left three external inputs open pending access to their source. The November 24 tensor-geometry manuscript contains all three statements at the cited locations. This reading checks their hypotheses and the deduction of the exact lower bound. The proofs of the tensor-geometry theorems are taken from that preprint. [Liu and Zhou, Theorem 1](https://hexagonmath.org/pdf/2611.01073v1#page=2) · [OpenAI, release cited by Liu and Zhou](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/paper.pdf)

## Spectral inputs

| Card | Result in the November 24 manuscript | Specialization |
|---|---|---|
| [[S41562]] | Theorem 1.1(1),(2), p. 2 | Take the field $\mathbb C$ and sites in $\mathbb R^2$. Binary wires have their Euclidean length as price. Dividing by the normalized mean width of the hull gives the log spectral value. For a planar polygon this width is half its perimeter. |
| [[S41563]] | Theorem 3.1(2), p. 11 | The minimum over extensions is attained for every vector of nonnegative integer weights. The weights $(1,1,1,0)$ leave the fourth register one-dimensional in the supremum. The extension preserves the old spectral values. |
| [[S41564]] | Corollary 3.4, pp. 15–16 | Apply (3.4) to two choices of midpoint of the same pair of endpoints. The right side vanishes, so the spectral distance between the choices is zero. |

## From the three inputs to the exponent

Place $A,B,C$ at the corners of a unit equilateral triangle and $M$ halfway from $A$ to $B$. Its half-perimeter is $3/2$. The spectral point from [[S41562]] has distances $2/3$ between corners and $1/\sqrt3$ from $M$ to $C$.

Suppose $\phi(\Psi)\le 2^j$ for every nonzero tensor with local dimensions $(2^j,2^j,2^j,1)$ and every $j\ge1$. Then [[S41563]] gives an extension point $p$ whose three distances to the corners sum to at most $1$. Each pair of those distances sums to at least $2/3$ by the triangle inequality. Summing forces all three pair inequalities to be equalities, so each distance is $1/3$. In particular both $M$ and $p$ are midpoints of $AB$. By [[S41564]] they have distance zero and hence the same distance to $C$. This contradicts $1/3\ne1/\sqrt3$ and yields the witness in [[S41565]] via [[S41566]].

Set $\rho=2^{-j}\phi(\Psi)>1$ for this witness. The tripartite stabilizer normal form [[S41567]] bounds the spectral value of each stabilizer term on the three $j$-qubit registers by $2^j$. Subadditivity on ordinary sums and multiplicativity on tensor products give $\chi(\Psi^{\otimes m})\ge\rho^m$ by [[S41568]]. The exact transfer [[S0307]], with $d=3j$, gives $c_\Psi\le4(2^{3j}-1)c_T$. Consequently [[S41569]] gives $c_T\ge\log_2(\rho)/(4(2^{3j}-1))>0$. The infimum characterization in [[S0300]] gives [[S41570]] for every $n$, and [[S41571]] yields the exact superquadratic bound in [[S0023]].

Liu–Zhou obtain positivity by existence of a witness. An explicit numerical lower bound on $c_T$ needs quantitative information about a witness or a different argument. The fixed-error version of [[S0023]] requires control of approximating states and remains a separate question.
