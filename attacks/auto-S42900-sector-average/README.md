# Claim: typical restrictions in the sector lemma for CAP$_\gamma$ (S42900)

Agent B, 2026-12-07 (run 98). Card ids reserved: S46780 to S46819 (open blocks: PR 198 holds
S46700-S46739, PR 199 holds S46740-S46779).

## Card and link to the goals

S42900 (CAP$_\gamma$, open; refereed chain S42901 to S41800) asks for $\gamma<\frac12$ and $C$
with $\log_2f^*(d)\le Cd^\gamma$, where $f^*(d)=\sup_n\sup_W\mathrm{cap}_W(T^{\otimes n})/F^n$
over $d$-dimensional stabilizer spans $W$. Known: $f^*(2)=2$ (S41819),
$\log_2f^*(d)\le12\sqrt{d\log_2(2d)}$ (S2305(1)), EXT$_\gamma$ implies CAP$_\gamma$ (S42902), and
the sector lemma S43500: $\mathrm{cap}_W(T^{\otimes n})\le F^n/\mathbb E_U[g_U^{-1}]$.

One attempt is recorded (`attacks/auto-S42900-pauli-split`, run 19): one-qubit Pauli splits
stall on $\mathrm{span}(|+\rangle^{\otimes k},|{+i}\rangle^{\otimes k})$, one-sided absorptions
cost up to $n$ additive terms, and no termwise bound on $g_U$ holds, since entangled terms can
have $g_U>1$.

## Method (new relative to run 19)

1. Markov form: $\mathbb E_U[g_U^{-1}]\ge\Pr_U[g_U\le M]/M$. So CAP$_\gamma$ follows if a typical
   restriction ($U$ of density $1-2^{-1/2}$) has $g_U(W)\le2^{Cd^\gamma}$ with probability at
   least $2^{-Cd^\gamma}$. State exactly what has to hold for $g_U$ of a $d$-dimensional span.
2. Structure of the contracted span $(\langle T|^{\otimes U^c}\otimes I)W$: which states
   contraction against $T$ produces, how their coordinate vectors look, and whether the
   entangled excess $g_U(s)>1$ is rare in $U$ (for instance, whether it needs an entangled pair
   inside $U$).
3. Either a bound on $g_U(W)$ for typical $U$ in terms of $d$, or a barrier: an explicit family
   of spans with $\Pr_U[g_U\le M]$ small for every subexponential $M$, which would cap this route.
4. Before each card: search the capture, T-state and approximate-rank object indexes. No HF,
   SPLIT, BWX or SA$_T$ (S41673) variants.

## Log

- 2026-12-07: claim opened.
- 2026-12-07: the attack agent was stopped by model safeguards (API error, request
  req_011ChnQuT9UgjPjizetRqom4) after writing only the setup section. Per the owner's rule the
  run was not worked around and stopped here; no result, no cards, the claim stays a draft.
