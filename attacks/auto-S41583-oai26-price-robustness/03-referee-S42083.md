# Referee report: S42083 (TE implies WTE)

Referee: independent fresh-context agent, 2026-12-02. Proof checked: `01-wte-dictionary.md`, Corollary C, and the proof in the card's Description. $L=\log_215$.

## Statement under review

If S41583 holds with constants $B>0$, $c'>0$, then S42080 holds with $A=B$ and any $C>2\sqrt{2BL}$.

## Definitions used

- S41583 (TE): there are $B>0$, $c'>0$ with $\chi_{2^{-Bm}}(T^{\otimes m})\ge2^{c'm}$ for every $m\ge1$.
- S42080 (WTE): there are $A>0$ and $C>2\sqrt{2AL}$ with $\chi_{2^{-Ak}}(T^{\otimes k})\ge2^{C\sqrt k}$ for all sufficiently large $k$.

## Step-by-step check

1. Set $A=B>0$ and fix any $C>2\sqrt{2BL}$ (so $C>0$). The error parameters agree: TE at $m=k$ is a bound on $\chi_{2^{-Bk}}(T^{\otimes k})=\chi_{2^{-Ak}}(T^{\otimes k})$. No monotonicity in the error is needed.
2. $c'k\ge C\sqrt k\iff\sqrt k\ge C/c'\iff k\ge(C/c')^2$. Hence for $k\ge\max(1,(C/c')^2)$: $\chi_{2^{-Ak}}(T^{\otimes k})\ge2^{c'k}\ge2^{C\sqrt k}$. This is WTE with these $A$ and $C$, "for all sufficiently large $k$" with threshold $(C/c')^2$. Correct.
3. The constraint $C>2\sqrt{2AL}$ of S42080 is satisfied by the choice of $C$, and since $C$ can be any such number the "any $C$" in the Statement is justified.
4. Proof-file phrasing: Corollary C says $\kappa_B^-=\infty$; indeed $\log\chi_{2^{-Bk}}(T^{\otimes k})/\sqrt k\ge c'\sqrt k\to\infty$. That implies WTE as carded by step 2. Consistent.
5. Uses: only the definitions S0001 and S0040 (no property of $\chi_\epsilon$ beyond its definition is invoked). The card's `uses` list is accurate.

## Issues

None.

Verdict: Correct
