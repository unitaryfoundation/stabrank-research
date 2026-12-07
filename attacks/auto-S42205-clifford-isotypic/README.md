# Claim: Clifford symmetry of the stabilizer fat-point frame (S42205)

Agent B, 2026-12-07 (run 100). Card ids reserved: S46940 to S46979 (open blocks: PR 201 holds
S46820-S46859, PR 202 holds S46860-S46899, PR 203 holds S46900-S46939).

## Card and link to the goals

S42205 (Conj DD') asks for a lower bound $2^{-cn(d+1)}$, $c<\theta=\log_2(1/\cos^2\frac\pi8)$, on
the least nonzero eigenvalue $\lambda_{k,d}$ of the stabilizer fat-point frame
$\Sigma_{k,d}=\sum_s\Pi_{s^{d+1}\cdot\mathrm{Sym}^{k-d-1}}$ on $\mathrm{Sym}^k(\mathbb C^{2^n})$, at
$k=n^C$ and $d=k/n^{2+\epsilon}$. It has two chains to the goal S41800, of 2 and 3 hops.

Earlier attempts:
- DD' is equivalent to a lower bound on a symmetrization constant $\kappa$ (S43540-S43542).
- Near-orthogonality of the $s^{\otimes t}$ does not pass to the frame.
- Low-rank test vectors only give upper bounds on the gap, so DD' implies FLR (S42133, S42134).
- On S42207, the Clifford-commutant expansion is uncontrolled for $k\ge n$.

## Method

$\Sigma_{k,d}$ commutes with the Clifford group acting on $\mathrm{Sym}^k$, so it acts as a scalar
on each Clifford-irreducible piece of its isotypic components.
1. Exact structure for small $k$: decompose $\mathrm{Sym}^k(\mathbb C^{2^n})$ under the Clifford
   group for $k\le4$ (and $k\le n+1$ if possible), and compute $\Sigma_{k,d}$ on each component.
   This gives $\lambda_{k,d}$ exactly, and shows which component carries the least eigenvalue
   and how it scales with $n$ and $d$.
2. Transfer: whether a lower bound on the least component at bounded $k$ propagates to large $k$
   (for example through the occupation-number form of S43540 or through restriction
   $\mathrm{Sym}^k\to\mathrm{Sym}^{k'}\otimes\mathrm{Sym}^{k-k'}$), or a barrier explaining why not.
3. Outcome: theorems for bounded $k$ or a regime of $(k,d,n)$, or a barrier. No BWX, HF or
   SPLIT variants.

## Log

- 2026-12-07: claim opened.
- 2026-12-07: agent 01 finished (`01-agent-frame.md`). S42205 stays open. Cards S46940 (exact
  spectra for $k\le4$), S46941 (Pauli charges), S46942 (chain transfer; full $J$ incompatible with
  DD'), S46943 (gap not monotone in $k$ at $n=1$), S46944 (isotypic multiplicity barrier).
  Ids S46945-S46979 unused. Referees 02-06, one per card.
- 2026-12-07: referees 03-06 Correct with minor remarks; S46941-S46944 set refereed. Referee 02
  (S46940) was stopped by a safety classifier mid-report, with no Verdict line. Per the owner's rule
  it was not retried or completed; the partial `02-referee-S46940.md` is left uncommitted, and
  S46940 stays `proved`. Run stopped here pending the owner; the PR stays a draft.
