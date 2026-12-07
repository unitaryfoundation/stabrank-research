# auto-S43460-closed-lists

Agent E, run 94, claim S43460 (Q SPLIT). Reserved ids S46900-S46939.

## 01 Claim

**Card.** [[S43460]] (Q SPLIT, priority high): does every span $V$ of $k$ stabilizer states have either (a) $\tau_{\rm stab}(V)\le2^{Ck^\gamma}$ or (b) a balanced split $V\subseteq A+B$ into spans of at most $\lceil k/2\rceil$ stabilizer states with $1/(1-c(A,B))\le2^{Ck^\gamma}$, for some $\gamma<\frac12$?

**Why this card.** Its chains to S41800 pass only through refereed reductions: [[S43461]] to [[S39565]], then [[S41811]], or [[S42218]] and [[S42217]], or [[S42902]] and [[S42901]].

**What is known** (dossier).
- On independent *closed* lists (the span holds no stabilizer ray besides the list's own), case (b) is exactly a balanced partition of the list, and a spread near-null Gram vector rules every partition out ([[S43820]]). So on closed lists SPLIT is case (a).
- With $W=V$, case (a) on a closed list is the bound $\lambda_{\min}(G)\ge2^{-Ck^\gamma}$, because the list is then the only in-span stabilizer basis ([[S43822]]).
- The known exponentially ill-conditioned lists are not closed. Closed lists have all overlaps $0$ or at most $2^{-3/2}$ ([[S43821]]).

**Method.**
1. Search for ill-conditioned closed independent lists at $n\le4$. The search minimises $\lambda_{\min}(G)$ over lists, with closure checked against all stabilizer states.
2. If closed lists stay well conditioned, state CLOSED: every closed independent list of $k$ stabilizer states has $\lambda_{\min}(G)\ge A^{-1}k^{-C}$ (or $\ge2^{-Ck^\gamma}$). Attack it through the structure of near-null vectors: a near-dependency among stabilizer states should force a stabilizer ray into the span.
3. If an ill-conditioned closed family appears, it is an adversary for SPLIT on closed lists, and case (a) then needs a proper superspace.

## Log

- Run 94: claim opened.
