# auto-S42120-in-span-fidelity

Agent B, claim on S42120 (Q: is the optimal rank-extent function polynomial, $\mathcal S_{\rm opt}(k)\le Ak^C$). Opened 2026-12-03. Reserved ids S44540-S44579 (the open pull requests reserve up to S44539, PR 140).

## Card and why

S42120 reaches the goal S41800 through S42121 (refereed). It is implied by IN-SPAN S43822 (S43823, degree $C+1$) and by HF S43742 (S43743). Both ask for a well-conditioned *basis* or *frame*. This round asks for less: one good stabilizer state per vector, inside the span.

## Method

Question IN-FID: is there $(A,C)$ such that every unit vector $u$ in a span $W$ of $k$ stabilizer states has a stabilizer state $s\in W$ with $|\langle s|u\rangle|^2\ge A^{-1}k^{-C}$?

Planned steps:
1. IN-FID $\Rightarrow$ S42120 with the same $(A,C)$, by the dual form of the extent (atomic-norm duality) and $\langle s|\omega\rangle=\langle s|P_W\omega\rangle$ for $s\in W$. NORM-BASED.
2. IN-SPAN $\Rightarrow$ IN-FID with degree $C+1$: $\sum_i|\langle b_i|u\rangle|^2=c^*G^2c\ge\lambda_{\min}(G)$.
3. IN-FID is equivalent to polynomial *in-span* extent ($\ell^1$ decompositions using only stabilizer states of $W$).
4. Test IN-FID on closed lists: there it is an $\ell^1$ conditioning of the unique list coefficients.

## Log

- Run 41: claim opened (PR 141). Proofs in `01-in-span-fidelity.md`: Lemma 1 (duality), Theorem 2 (IN-FID iff polynomial in-span extent), Theorem 3 (IN-FID implies S42120, same degree), Theorem 4 (IN-SPAN implies IN-FID, degree +1), Theorem 5 (closed lists: in-span extent is the $\ell^1$ conditioning, between $1/\lambda$ and $k/\lambda$).
  - Cards: S44540 (question IN-FID), S44541 (Theorems 2 and 3), S44542 (Theorem 4), S44543 (Theorem 5). The build is clean.
  - Fresh-context referees launched: `02-referee-S44541.md`, and `03-`/`04-` for S44542 and S44543.
- Verdicts: S44541, S44542 and S44543 are all Correct, with optional fixes only. Their readings are recorded in each card's History, and the proof file now has $\subseteq$ in Theorem 5. The three cards are refereed.
- For a later claim: then attack IN-FID on spans with many in-span states (code spaces, where IN-SPAN and IN-FID may differ), or look for a converse from S42120.
