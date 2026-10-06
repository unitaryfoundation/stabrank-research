# Round 27 brief: referee of the genericity theorem (S0380) and the A(M) identity (S0381)

Started 2026-10-06 on branch `round27-genericity`. Everything downstream of round 26 (S0382, S0383, S0384, S0385, S0391, S0421 and the whole reframing in `attacks/round26-towers/REPORT.md`) rests on these two cards, which are `proved` but unrefereed. Two referees work independently and must not read each other's file.

## Targets

- [[S0380]] rank-attainment is generic in a fixed stabilizer span (`attacks/round26-towers/02-tall-towers.md` Lemma 1.1, Theorem 1.2, Remark 1.3).
- [[S0381]] the worst exchange depth at rank $M$ equals $A(M)$ (Theorem 1.4 there), including the "more precisely" clause.

## Required reading (in this order)

1. `ledger/README.md` (protocol, verdict scale, meaning of `uses:`).
2. `ledger/cards/S0380-*.md`, `ledger/cards/S0381-*.md`, and every card in their `uses:` (S0001, S0041, S0100, S0101, S0103, S0106, S0141), in `ledger/cards/`.
3. `attacks/round26-towers/02-tall-towers.md` §1 (lines 1 to 35) in full; §2 only as a consumer of §1.
4. `attacks/round25-exchange/01-basis-exchange.md` for the definitions of $e^{\min}(V,t)$, $L_S(V)$, lattice-maximal bases and $a_{\max}$ (S0101, S0103), and `attacks/round25-exchange/08-referee-01.md` for what was verified there.

## What to check (minimum)

1. Lemma 1.1: the grid-counting bound for zeros of a non-constant affine function on $\{0,\dots,K\}^M$; that the $\lambda_l$ spanning $V$ is enough.
2. Theorem 1.2: finiteness of stabilizer rays; that every member of $\mathcal H$ is a proper subspace of $V$ (both cases); item (2): do rank-attaining decompositions always have $M$ linearly independent terms (does this need S0141 or is it immediate)? item (3): valuations; item (4): integrality and the variant with a $\mathbb Z[i]$-basis of $L_S(V)$.
3. Theorem 1.4: the ($\le$) direction needs $e^{\min}(t)=\min_{V'}e^{\min}(V',t)$ over rank-attaining spans and $t\in L_{V'}$; check against the definitions in S0100/S0101 (coefficients are determined by the pieces, so are in $\mathbb Q(i)$ for integral $t$). The ($\ge$) direction needs: a lattice-maximal stabilizer basis $B$ with $L_B=L_S(V)$ exists (S0101) and its pieces lie in $\mathbb Z[i]^{2^n}$; odd scalars are units of $R$ and clear denominators; $\sum k_ls_l\in L_S(V)$.
4. Does the card Statement match the route theorem exactly (hypotheses, "unique rank-attaining span", "up to an odd scalar")? Are the `uses:` right (what is S0041 doing there)?
5. Adversaries: S0105 ($e^{\min}(V_1,t_1)=1$, $e^{\min}(t_1)=0$, $a_{\max}(V_1)=1$), the deep chain (S0055, S0108: $L_S(V)=L_V$), the sieve pair (S0182), S0183 ($\chi\le3\Rightarrow e^{\min}\le2$) versus $A(2)=A(3)=2$ (S0421). Each must be consistent with both theorems; say explicitly how.
6. Anything the route's Remark 1.3 claims that the theorem does not deliver.

## Deliverable

Your report file only (named in your prompt). **Do not edit any card** and do not touch `ledger/` or any other file; the coordinator sets `referees:` / `status: refereed` after reconciling the two reports. Verdict per card: **Correct** / **Correct after fixes** (list them) / **Gap** / **Wrong**, each with a full re-derivation in your own words, not a paraphrase of the route file. If Wrong or Gap, give the counterexample or the exact missing step. Math in `$...$`, no Unicode math symbols.

## Rules

Read, Write and Edit only; no shell, no git, no scripts. Create your file within your first few steps as a skeleton (title, Status line, section headers), then fill it in pieces of at most 80 lines per write; keep the Status line current.
