# auto-S44780-product-gram-floor

## Card

[[S44780]] (Conj EXPFLOOR): every linearly independent list of $k$ unit stabilizer states, on any number of qubits, has $\lambda_{\min}(G)\ge2^{-Ak^C}$.

- What is known from below: the doubly exponential floor [[S44621]], uniform in $n$.
- What is known from above: $1/(2^k-1)$ ([[S44580]]) and about $9^{-k/4}$ ([[S41668]]). Both examples are lists of product states.
- Routes: [[S44782]] gives $e^{-1}2^{-\sum_iD(L_0,L_i)}$, which depends on $n$. [[S44783]] reduces the conjecture to the code conjecture [[S44781]].

Agent D, run 22, 2026-12-03. Reserved ids: S45020-S45059.
- That block is above PR 153 (S44900-S44939), PR 154 (S44940-) and PR 155 (S44980-, opened just before this claim).
- The first reservation, S44980-S45019, overlapped PR 155 and was moved.

## Why this card, and the link

S44780 is a live card. Its link to the goals runs through conditioning: an $n$-independent singly exponential floor is the input that the in-span constructions ([[S43822]], [[S44621]](2)) and the code route ([[S44781]]) need. That link is a hypothesis; no chain is carded.

Its known extremal examples are lists of product states. So the first question is whether product lists, and more generally block-product lists, satisfy EXPFLOOR. If they do, every known extremal example is covered, and any counterexample has to be entangled.

## Method

1. **Restriction lemma.** Linearly independent product vectors $\phi_i=\bigotimes_qa_{iq}$ (any local dimensions, with *dependent* letters allowed) remain linearly independent on some set of at most $k-1$ tensor factors.
   - Proof: monotonicity of the restricted rank under adding a factor, and a diagonal-invariance argument showing that some single factor always raises it.
   - This is the linear-independence analogue of the injectivity remark in [[S4561]]. That remark needs independent alphabets; stabilizer letters on a qubit (six rays in $\mathbb C^2$) are dependent.
2. **Schur.** For product lists, $G=G_B\circ G_{B^c}$, and $G_{B^c}$ has unit diagonal, so $\lambda_{\min}(G)\ge\lambda_{\min}(G_B)$ ([[S4561]](2), Schur's product theorem).
3. **Integrality on the small block.** [[S44782]](1) on the at most $b(k-1)$ qubits of $B$ gives $\lambda_{\min}(G_B)\ge e^{-1}2^{-b(k-1)^2}$.

Target card: block-product stabilizer lists (blocks of at most $b$ qubits) have $\lambda_{\min}\ge e^{-1}2^{-b(k-1)^2}$, uniformly in $n$. For $b=1$ this is EXPFLOOR with $C=2$ on product lists.

## Log

- 2026-12-03 claim opened.
