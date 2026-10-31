# P12 report: older reductions

Round 38, group P12, 2026-10-31. Ids used: S4430, S4431. Proofs: `attacks/round38-prove/P12-note.md`. Cards: `attacks/round38-prove/cards-P12/`. Plan: `attacks/round38-prove/plan-P12.jsonl`.

| card | outcome | target | reason, at most 25 words |
|---|---|---|---|
| S0174 | B | S4430 (new) | Undefined at $n=6$, $T=0$; no $\epsilon,\epsilon'$ relation sealed; dichotomy vacuous; rank-attainment moved to actual coefficients. |
| S0361 | A | S0361, with new S4431 | Frame S4431 gives capture $o(1)$ under WHC for $\epsilon<3$; WHC fails on one line for $\epsilon\ge3$; transfer by S4233. |
| S1342 | A | S1342 | $C=16$: AND programs, ripple modular addition with $3a+1$ ANDs per bit, majority from S1420; no square of $\log q$ needed. |

No outcome C. No outcome D.

## What each result says

**S0174 to S4430.** In the range $0\le\epsilon<3$, $\epsilon'>\epsilon/5$, $n\ge n_0$: $e^*_T\ge1$ at every $T$ (via a new monotonicity of $e^*_T$ in $T$), $K\ge2$, $|W_{e^*-1}|\log_2K\ge e^*>\beta$, $a_{\max}(E_{W_j})\ge j+1+r_j$, $e^*=\sum(1+r_j)$. The log law gives $\kappa=\Omega(T/\log n)$. The old Gap is repaired by a change of object: for the actual $g^{\rm a}=\varpi^{e_H}b|_H$, the nested shadows hold on $X$ and every whole-cube carry has rank $|W^{\rm a}_j|$ by S0141. The two pictures coincide when $e_H=e^*$, in particular when $\ker E=0$.

**S0361.** The missing Theorem 3.1 and Corollary 3.2 of route 05 are re-proved. The theorem is carded as S4431, which also defines the $K$ that S0066 only cites. New case: for $\epsilon\ge3$ the conclusion is false, so the implication needs WHC to fail there, and it does, on a single stabilizer state on a line in the layer (in fact for every $\epsilon\ge3/2$).

**S1342.** The first bound holds with $16\lceil\log_2(n+1)\rceil\lceil\log_2q\rceil$, linear in $\log q$. Facts F1 to F4 are lemmas of `writeup/series/01_transfer.tex`, the proof pointer of S0302.

## Still open (outcome D)

None. Three things stay unproved inside these results, and none blocks an outcome.

- Rank-attainment of the carries of a minimal-depth off-$U$ solution when $e_H>e^*$. It is not in S4430. I found neither a proof nor a counterexample, and I have no explicit rank-attaining instance with $e_H>e^*$.
- Whether WHC holds for any $\epsilon>0$. S0361 is a reduction only. It remains close to a restatement of the goal, as S0066 says.
- The sealed S0174 with $\epsilon\ge5\epsilon'$: neither proved nor refuted, and I found no way to decide it. Its first clause there would be an unproved structure theorem; see the note, fault 2.

## Flags not chased

1. S0361 and S0066 are `parked`. If a referee confirms S0361, S0066 now has a chain to the goal. The coordinator decides on unparking.
2. S0066 seals neither the range of $n$ nor the weights: it cites route 05 for $K$. S4431 fixes the object. A corrected S0066 could cite S4431, and could note that WHC fails for $\epsilon\ge3/2$.
3. S4214's title and S4314 cover the full-cube and cyclic-module parts of S0174. S4430 is the only card with $K$ and $E_{W_j}$ at scale $T$ together. S0174 has no users, so deprecating it taints nothing.
4. The Description of S0174 says the deep classes cover $(1-o(1))N$ layer points off $U$. That reads the clause removed from S0054 per piece, as Y7 noted. S4430 does not repeat it.
5. S1420's Description credits S0302's Lemma-level facts through the pointer only; S0302's sealed Statement does not contain them. S1342 rests on the same pointer lemmas, and any later user should cite the pointer.
6. Lemma A of the note, monotonicity of $e^*_T$ in $T$, has no card of its own. It is two lines, and S4314's proof of $e\ge1$ avoids it by working on the full cube.
