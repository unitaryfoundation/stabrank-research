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

## 02 First numerics and a polynomial family (run 94, notes)

**Search** (`closed.py`, scratchpad only). It enumerates all stabilizer states (60, 1080 and 36720 for $n=2,3,4$, as expected) and checks closure by projecting every stabilizer state onto the span. It builds closed independent lists greedily, then runs a local search on $\lambda_{\min}(G)$ (four restarts, 400 single-state swaps each).

| $k$ | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|
| closed, $n=4$ | 0.317 | 0.194 | 0.132 | 0.101 | 0.070 | 0.044 | 0.027 |
| any proposal, $n=4$ | 0.191 | 0.201 | 0.107 | 0.083 | 0.055 | 0.032 | 0.027 |

At $n=3$, $k=4$: closed $0.245$ against $0.079$. At $n=4$, closure barely raises the floor, and the closed floor falls roughly geometrically (ratio about $0.63$) from $k=6$ to $9$. With $k$ close to $2^n=16$ the span fills a large part of the space, so this may be a small-$n$ effect. It is the first sign that closed lists can be ill-conditioned. The search is short.

**Small $k$ by hand.** Closed overlaps are $0$ or at most $2^{-3/2}$ ([[S43821]]). Gershgorin then gives $\lambda_{\min}\ge1-(k-1)2^{-3/2}$, which is positive only for $k\le3$ ($0.646$ for pairs, $0.293$ for triples).

**A family with $\lambda_{\min}$ about $k^{-1/2}$** (not checked for closure). Take $|0^n\rangle$ and $\phi_T=|{+}\rangle^{\otimes T}|0\rangle^{\otimes T^c}$ for the $m\approx n^2/6$ triples $T$ of a Steiner triple system.
- Overlaps: $2^{-3/2}$ with $|0^n\rangle$; $2^{-2}$ for triples sharing a point; $2^{-3}$ for disjoint triples.
- In $v=|0^n\rangle-\frac{2^{3/2}}m\sum_T\phi_T$ the $|0^n\rangle$ component cancels. What is left is $-\frac1m\sum_T\sum_{\emptyset\ne S\subseteq T}|e_S\rangle$, of squared norm $\frac1{m^2}\bigl(n r^2+4m\bigr)$ with replication $r=(n-1)/2$. That is about $\frac9n$.
- The coefficient vector has norm about $1$, so $\lambda_{\min}\lesssim9/n\approx9/\sqrt{6k}$.

Blocks of size $t$ with pairwise intersections at most one give about $t^2/n+2^t/m$. This is still polynomial in $k$. Closure of these lists needs a check that the span holds no other stabilizer ray. I have no enumeration for that at $n\ge7$.

**Next.**
1. Longer searches at $n=4$ up to $k=12$, to see whether the geometric decay continues.
2. A closure test for structured lists at $n=7,9$: stabilizer states in a small span, through the support and phase structure.
3. If the decay is geometric in $k$ at fixed $n$, look for a family that keeps it as $n$ grows. That would make closed lists an adversary for case (a) with $W=V$.

## Log

- Run 94: claim opened. Closed-list search at $n\le4$: the floor falls from $0.317$ ($k=3$) to $0.027$ ($k=9$), roughly geometrically, and closure barely helps at $n=4$. A Steiner-triple family has $\lambda_{\min}\lesssim k^{-1/2}$, closure not checked. Held for run 95.
