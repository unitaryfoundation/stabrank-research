# gamma(4,5) = 6: the last open cell of the small W-product table

Agent: vprusso, run of 2026-12-02 (requested by the owner in chat, on the archived
$W$-product route). Branch `auto/S0324-gamma45`. Reserved card ids: S43980 to S44019
(above S43861 on `main` and S43979, the highest block reserved in an open pull
request on 2026-12-02).

## Card

S0324 (computation, `proved`, archived): $\gamma(4,5)\ge5$, hence
$\gamma(4,5)\in\{5,6\}$; its Description names deciding $5$ against $6$ as the next
cell. The new card S43980 states $\gamma(4,5)=\chi(W_4\otimes W_5)=6$. Related:
S0372 ($\gamma(3,4)=\gamma(4,4)=4$), S0339 (conjecture $\gamma\ge ab/4$, which gives
$5$ here), S34161 (refereed: the product rank $P_0(4,5)=6$), S0326 (reduction to
$g_3\otimes g_4$), S0373 (slice lemma).

## Method

1. By S0326, $\gamma(4,5)=\chi(g_3\otimes g_4)$ with $g_\ell=|0^\ell\rangle+\delta_{\ell,1}$,
   a seven-qubit vector; the product bound gives $\le6$, so the question is whether a
   five-term decomposition exists.
2. The structured-rank design of October needed the five-term list of $g_2\otimes g_3$
   on five qubits (no-go, 340 to 650 node-hours). Instead: a Clifford-rotated
   four-qubit slice $\phi_4$ of $t_6=g_2\otimes g_4$ with $\chi(\phi_4)=5$ is found
   (certified by lifting the complete four-term list of its rank-4 three-qubit slice
   $A$), the complete list of optimal decompositions of $\phi_4$ is built by the one-up
   lift from $A$ (cases A, B1, B2 of the structured-rank note, with C++ kernels in
   exact arithmetic modulo $2^{61}-1$ on the 1,080 three-qubit stabilizer states), and
   all-visible lifts (S0373, item 4) carry it to five qubits, to $t_6$, and finally to
   $g_3\otimes g_4$.
3. Every list is verified exactly over $\mathbb Z[i]$ and $\mathbb Q(i)$; every stage
   is controlled against a known count (the two decompositions of $g_2\otimes g_2$,
   the 41,349 and 11,520 of the (3,4) chain, kernel against numpy on
   sub-dictionaries, planted patterns, and the nonempty lift to $g_2\otimes g_5$).
4. A fresh-context referee reads the cards, the scripts, and the logs and writes
   `01-referee-S43980.md`.

## Log

- 2026-12-02 Claim opened; no open pull request names S0324 or $\gamma(4,5)$.
