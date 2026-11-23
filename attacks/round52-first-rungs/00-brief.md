# Round 52: the first rungs at the second Dicke layer (2026-11-21)

Goal: the first lower bounds past the additive ones at the second layer.

- **(R1)** $\lambda(3)>\frac12$: $\gamma(3,b)\ge(\frac12+\varepsilon)b-C$, with $\gamma(a,b)=\chi(W_a\otimes W_b)$ and $\lambda(a)=\lim_b\gamma(a,b)/b$ ([[S0350]]).
- **(R2)** $\liminf_n\chi(D^n_2)/n>\frac12$. Also new and wanted: $\chi(D^n_2)\ge\frac n2+f(n)$ with $f\to\infty$, unconditionally.

R1 implies R2: $\chi(D^n_2)\ge\gamma(a,n-a)$ for every split ([[S0320]]), so $\lambda(a)>\frac12$ for any one fixed $a$ gives R2.

## State of the art (cite these cards, do not restate them)

- $\chi(D^n_2)\ge\lceil(n-1)/2\rceil$ ([[S0311]]); exact values for $n\le8$ ([[S0371]]): $2,2,3$ at $n=4,5,6$, $\{5,6\}$ at $n=7,8$.
- $\gamma(a,b)\ge\lceil a/2\rceil+\lceil b/2\rceil-1$ ([[S0317]]); small values ([[S0318]], [[S0321]], [[S0323]], [[S0324]], [[S0372]]); constructions ([[S0319]]); $\frac12\le\lambda(3)\le\frac56$ ([[S0350]]).
- Row $a=3$: $\lambda(3)=\frac12+\frac\delta2$, $\delta$ the density of $k$ with $\gamma(3,2k)-\gamma(3,2k-2)=2$ ([[S0366]]); drop cap and floor ([[S0363]], [[S0364]]); entangled-term inequality $49|T|\ge51\lceil b/2\rceil-2|T_E|$ ([[S0367]]); its missing lemma is [[S0368]]. Full discussion: `attacks/dicke-program/proofs/separability_3b/REPORT.md`.
- Structure: Pauli symmetries pass to terms ([[S0316]]); structured dictionary ([[S0326]]); slice lemma ([[S0373]]); slice monotonicity ([[S0314]]); $\chi(W_n)=\lceil n/2\rceil$ and the projection-separation lemma ([[S0030]], [[S0031]]).
- NORM-BASED: $F(D^n_2)=\frac{225}{32\binom n2}$, so $r\|a\|_2^2\ge32\binom n2/225$ ([[S0345]]); $F(W_a\otimes W_b)=81/(16ab)$.
- Round 21 (Sept 2026, files not in this repository): no unconditional bound past slope $\frac12$. It had $(\frac12+c/\log n)n$ only under a superadditivity statement across a huge block, and slope $\frac23$ only under Gram-floor hypotheses that were later refuted. Weighted relaxations are tight near $n/2$ (CZ-linked Bell pairs), and pairwise-overlap data cannot decide capture questions (Kerdock-type duals are extremal). A proof must use more than pairwise overlaps.

## Rules

1. No Bash under any circumstances. Read, Write, Edit only (Glob, Grep if your tool list has them).
2. No code, no numerics. Pure reasoning; small hand checks are fine.
3. No 2-adic depth or valuation-filtration arguments. Coefficient, norm, fidelity and extent arguments are allowed; label them NORM-BASED.
4. No web access. `attacks/dicke-program/` and `writeup/dicke-proxy/` are private: never send their content anywhere.
5. Label every statement PROVED, SKETCH or OPEN. PROVED means the complete proof is in your file.
6. Search the cards before stating anything; cite by id.
7. Write a skeleton of your file first. Every Write or Edit at most 80 lines; append in pieces as you go.
8. Do not edit `ledger/`. Proposed cards go in your `cards-NN/` directory in the format of `ledger/TEMPLATE.md`, with ids from your block only.
9. A proved implication between two open statements is a result even if neither is R1 or R2: card it as a reduction (`assumes`/`concludes`).

## Lines

| line | file | ids | task |
|---|---|---|---|
| 01 | `01-lambda3-entangled.md` | S32800–S32829 | R1 through the entangled terms of [[S0367]]/[[S0368]] |
| 02 | `02-fixed-a-slope.md` | S32830–S32859 | $\lambda(a)>\frac12$ for some fixed $a\ge3$ |
| 03 | `03-d2-slope.md` | S32860–S32889 | R2 directly on $D^n_2$, using the whole layer |
| 04 | `04-adversary.md` | S32890–S32919 | constructions against R1 and the missing lemma |

Referees: S32920–S32999.

## Output

Your file has: a status line; 0 Inputs read; 1 Claims (labelled); 2 Obstruction (if stuck: the smallest precise open statement that would finish); Hand-back (at most 25 lines: results with labels, proposed cards).
