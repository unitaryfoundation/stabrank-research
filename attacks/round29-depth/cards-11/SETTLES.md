# Route 11: cards settled

- **S0751** (route 07, Question 6.2: is the sieve target shallow in a poly(n) span?) is answered **yes** by S0824: $e^{(K)}(t_2)=0$ for $K\ge\lfloor\frac{n+1}2\rfloor$, and $e^{(K)}(t_2)\ge1$ for $K<\lfloor\frac{n-1}2\rfloor$ (optimal up to one state). Suggested: status `proved` with `proofs: [attacks/round29-depth/11-enlargement.md]`; History line "2026-10-10 answered yes by S0824 (route 11): ladder identity, integral rank $r$ or $r+1$, $r=\lfloor(n-1)/2\rfloor$." (If the ledger convention keeps answered questions `stated`, add the History line only.)

Suggested History lines (no status change):
- **S0743**: "Sharpened for route 03's two-strand chains by S0690(ii)/S0826: all of $L_V$ is relaxed-depth $0$ at dimension $M+1$. In item 3 each cell term $\epsilon_L\mathbf 1_{Z_L\cap C}$ is a quadric level set on the flat $C$, so the ladder S0822 makes the chain target depth $0$ (not only $\le2$) at $\le\lfloor\dim C/2\rfloor+1$ states per cell, dimension $\le\frac{M^2}4(\frac n2+1)$."
- **S0746**: "Two-parameter form S0829 ($C_0n^aM^b$, $a+2b<1$) suffices (S0830); log form S0828 gives superpolynomial (S0831)."
- **S0663**: "Relaxed exponent of $L_V$ is $0$ at dimension $M+1$ (S0690(ii), S0826); the universal $a_{\max}$ laws die, the enlargement law does not."

Referee (route 18, `attacks/round29-depth/18-referee-11.md` Section 11): the S0751 answer is correct (yes to both parts, $K=\lfloor\frac{n+1}2\rfloor$); the S0743 line was made precise (cells of item 3 are quadric level sets) and the S0663 line no longer says "when refereed" (S0663 is refereed) and cites S0690, which proved the same dimension first.
