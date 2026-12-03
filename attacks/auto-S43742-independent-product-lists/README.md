# auto-S43742-independent-product-lists (agent E, run 33, 2026-12-03)

**Card.** S43742 (Conj HF). Route to the goal: S43743 (refereed) -> S42120 -> S41800 via S42121 (refereed).

**Reserved ids.** S44580-S44619.

**Question (PIL).** Let $s_1,\dots,s_k$ be linearly independent $n$-qubit product stabilizer states (each a tensor product of single-qubit stabilizer states, any of the six rays on any qubit). Is $\lambda_{\min}$ of their Gram matrix at least $k^{-C}$, with $C$ absolute?

**Why it matters.** If yes, every product stabilizer list has a polynomial in-span frame: any maximal linearly independent sublist. That gives HF and IN-SPAN for all product lists with $A=1$ and a fixed $C$, improving the quasi-polynomial frames of pull request 130 (S44100, pending, named only). If no, it is a barrier: frames for product lists cannot be sublists, so they need vectors outside the list.

**Known so far** (pull requests 137 and 139, pending, named only).
- Two rays per qubit: yes, with $C=\log_2(2+\sqrt2)$.
- Linearly independent rays per block: yes.
- What is left is three or more rays on a qubit, where the letters are dependent.

**Observations.**
- A linear relation among stabilizer letters on one qubit has unit-modulus coefficients in the cases checked: $|0\rangle=\frac{1-i}{\sqrt2}|{+}\rangle+\frac{1+i}{\sqrt2}|{+}i\rangle$. The exception is that $|{-}i\rangle=(1-i)|{+}\rangle+i|{+}i\rangle$ has a coefficient of modulus $\sqrt2$.
- Replacing one element of the grid $\{+,+i\}^m$ by $(-i)^{\otimes m}$ gives $\lambda_{\min}\le3^{-m}=k^{-\log_23}$. This is polynomial in $k$.
- Exponential ill-conditioning needs few elements and many qubits.

## Log

- Claim opened. Next: a numerical search for independent product lists with small $\lambda_{\min}$, by growth in $k$.
- The search was not needed. A construction answers PIL in the negative (S44580, proof in `01-sublist-barrier.md`):
  - Short bidiagonal chains give only constant conditioning when the free end carries the large coefficients.
  - A square triangular chain $e_j=if_j+(1-i)f_{j+1}$, closed by $e_{N-1}=f_{N-1}$, puts the free end at $f_0$. That gives $\lambda_{\min}\le1/(2^N-1)$, the non-normal Toeplitz effect.
- The span in the construction is well conditioned: it has the basis $(f_j)$, a KMS Toeplitz list with $\lambda_{\min}\ge3-2\sqrt2$. So this is a barrier for sublist frames only, not a counterexample to HF or IN-SPAN.
- Open: is there a polynomial in-span frame for every product list, with arbitrary rays? The construction suggests choosing two "basis" rays per qubit and re-expanding. Pull request 130's analysis shows that a global choice of basis per qubit can blow up exponentially, so the choice must depend on the list.
- Novelty: the phase analogue is the compressed chain S40641. The product version is elementary and was not searched for in the literature.
