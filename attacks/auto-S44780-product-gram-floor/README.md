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
- 2026-12-03 `01-product-floor.md`: restriction lemma (S45020) and the block-product floor $e^{-1}2^{-b(k-1)^2}$ (S45021). A fresh-context referee found both Correct (`02-referee-s45020.md`, `03-referee-s45021.md`).
- 2026-12-03 **Novelty search changed the picture.**
  - Mehraban–Tahmasbi (arXiv:2410.24202, Lemma 4.1) prove only $\lambda_k^*>0$, and conjecture $2^{-k}/C$.
  - Kalra–Sinha (arXiv:2503.04101, Theorem 1, accepted in Quantum, 2026) bound $\|c\|_1\le\sqrt e(2k)^{(2k+1)/2}$ for unit vectors in the span of $k$ independent stabilizer states. That gives $\lambda_{\min}\ge e^{-1}(2k)^{-(2k+1)}$ for *every* list, uniformly in $n$: EXPFLOOR holds, by Minkowski on the Barnes–Wall lattice.
  - So S44780 is answered in the literature, and the ledger did not know it.
- 2026-12-03 `04-barnes-wall-floor.md`: a self-contained proof (S45022).
  - The Barnes–Wall lattice is built by the $(u,u+\varphi v)$ recursion, with minimum 1.
  - Pauli invariance and the congruence $(P-I)L_n\subseteq\varphi L_n$ are proved by induction, and so is the containment of the phase-corrected stabilizer states.
  - Minkowski then gives $\det G\ge\pi^k/(4^kk!)$ and $\lambda_{\min}\ge\pi^k/(e4^kk!)$.
  - The product floor S45021 is weaker from $k=3$ on. It is kept as a refereed side result, with S45020 as a general lemma.
- **Link to the goal, reassessed.** The floor is exponential in $k\log k$, so it feeds no polynomial statement ([[S43822]], [[S42120]]) directly. It closes the conditioning question S44780 and removes the doubly exponential loss of [[S44621]] wherever that card is used.
- **Next.** The lattice gives $n$-independent integrality. Whether it gives short integrality certificates for [[S44741]] (E2) is a question for a later claim.
