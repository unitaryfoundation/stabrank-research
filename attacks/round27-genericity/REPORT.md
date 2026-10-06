# Round 27 report: referee of S0380 and S0381

Written 2026-10-06 by the coordinator. Branch `round27-genericity`, merged to `main` the same day.

## Status

**Both cards refereed Correct by two independent referees** (`01-referee-A.md`, `02-referee-B.md`, written without sight of each other), each with full re-derivations of Lemma 1.1, Theorem 1.2 (1) to (4) and the variant, Theorem 1.4 in both directions, and explicit consistency checks against the adversaries S0105, the deep chain (S0055/S0108/S0143/S0208), the sieve pair (S0182) and S0183 versus S0421. No statement change on either card. The coordinator had checked the same proofs by hand at the round-26 review; the three readings agree.

## Points both referees raised (recorded on the cards, no change of substance)

- In the basis variant of S0380, "integral" means $R$-integral; $\mathbb Z[i]$-integrality needs a basis in $\mathbb Z[i]^{2^n}$, which stabilizer bases are (the only case Theorem 1.4 uses).
- Independence of the terms of a rank-attaining decomposition is immediate; S0141 is needed only for "hereditarily rigid" in S0380(1).
- The perturbation preserves the negative valuations only (depth, deep web, classes $J_j$, $j<e$); shallow coefficients and carries change. Referee B: full profiles below $2m$ are preserved with the grid $2^m\{0,\dots,K\}^M$, same proof.
- In S0381's ($\ge$) direction any stabilizer basis of $V$ works; lattice-maximality is unnecessary.
- Referee B's worked example: for $V_1$, $t_1$ of S0105 the grid point $k=(1,0)$ still has a second rank-attaining span, so not every grid point works, only one of the $(K+1)^M$; this is exactly what Lemma 1.1 buys.

## Ledger actions

- S0380, S0381: `status: refereed`, both referee files in `referees:`, Evidence and History appended.
- New definition card **S0392** ($A(M)$, split off from the question S0106) on both referees' recommendation; `uses:` of S0381 and S0422 re-pointed from S0106 to S0392 (S0106 kept in `related:`; S0382, S0384, S0421 inherit through S0381), so these cards no longer inherit the open status of S0106 and their effective status is now honest.

## What this settles

The round-26 reframing is now on refereed ground: the universal exchange laws S0156/S0157/(E*) are exactly growth bounds on $A(M)$ (S0382 rests on refereed S0381 plus refereed S0151/S0152/S0155), and minimality arguments cannot help in the worst case. The open problem is the growth of $A(M)$ (S0106, conjecture S0426) or a target-relative property of $\mathbf 1_{\Lambda_5}$ (S0386).

## Next if resumed

Same as round 26's list (`attacks/round26-towers/REPORT.md`): bound $A(M)$ (extend S0425 to $\mu_4$, $M=5$; test S0388), the $0/1$ question S0386, the 6-qubit decision $\chi(u\otimes u)$ for S0134, and the wave-2 referees of round 25 routes 02, 04, 05.
