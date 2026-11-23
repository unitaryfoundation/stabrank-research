# Round 52, wave 3 brief (2026-11-21)

Read `00-brief.md` (rules 1–9, output format) and `README.md` (results of waves 1–2) first. All rules of `00-brief.md` hold: no Bash, no code or numerics, no 2-adic depth, no web, private folders stay private, labels PROVED/SKETCH/OPEN, skeleton first, at most 80 lines per write, no edits to `ledger/`.

## Where waves 1–2 left things

- **The layer-2 wall is one statement about $W$.** Every route to R1/R2 reduces to a lower bound on the low-dimensional mass of near-optimal decompositions of $W_m$: WM (`cards-13/S33122`, computational basis) or WS (`cards-10/S33037`, some basis), with weakest useful form S33230 (`cards-23/`): for some $w$, decompositions of $W_m$ by terms of dimension $>w$ have excess $\to\infty$.
- **Calibration.** Line 09's 5-gadget gives optimal decompositions of $W_{5^H}$ by dimension-4 terms (`cards-09/S33000`, `S33001`), so $w\ge4$. Whether gadgets of dimension 5 exist (`cards-09/S33004`) decides computational W-stability. Two-term gadgets have dimension $\le4$ (S33003, S33211).
- **Barriers (all refereed).** Two-coordinate folds are dimension-blind (S33002); $t$-local maps never kill locally generic terms (S33315); single-$L$-bra counting is capped below a fixed gain (S33373); every fixed map family kills a dimension-$d$ term with probability about $2^{-d}$. A proof must choose its maps after seeing the decomposition, or use both sides of a cut, or use coefficients.
- **Exponents.** Line 15 (refereed): layer-2 rungs (slope, excess, W-stability) pass to layer 3 only at the same rate. What moves exponents: superlinear layer 2 (S1125) plus a cross-layer law, IIL3 (`cards-25/S33421`), MW(1) (`cards-15/S33306`) or DD (`cards-15/S33308`). And S0351 holds iff S0338 and IIL3 hold.
- **A goal-relevant rung.** IIL3 alone gives $\chi(D^n_3)=\Omega(n^2)$ (S33421 Description), and $\chi(D^n_k)\le\chi(T^{\otimes(4n-4)})$ (ledger S0302), so a quadratic third layer gives $\chi(T^{\otimes m})=\Omega(m^2)$. The best published exact bound is $\Omega(m^2/\log m)$ (Sinha–Lovitz 2026), so this would be new.

## Lines

| line | file | ids | task |
|---|---|---|---|
| 29 | `29-gadgets-dimension-5.md` | S33500–S33529 | decide whether gadgets of dimension 5 exist |
| 30 | `30-adaptive-w-stability.md` | S33530–S33559 | W-stability (S33230, WM or WS) by an adaptive argument |
| 31 | `31-quadratic-third-layer.md` | S33560–S33589 | $\chi(D^n_3)=\Omega(n^2)$, hence $\chi(T^{\otimes m})=\Omega(m^2)$ |
| 32 | `32-two-sided-products.md` | S33590–S33619 | quadratic $\gamma(a,b)$ in a class, using both sides |
| 33 | `33-span-symmetrisation.md` | S33620–S33649 | R1 through Young-invariant spans |

Referees for 29–33: S33650–S33799 (lines 34–38, 30 ids each).

## Notes per line

- **29.** Construct an $(a,b,5)$-gadget by hand (first cases $(7,1,5)$, $(8,2,5)$, $(9,3,5)$, $(8,0,5)$, $(9,1,5)$), or prove that gadgets of three or more terms have dimension $\le4$, or that gadget dimension is bounded. Use the structure already proved: terms lie in the odd sector (S0316), the rigidity of optimal decompositions (`cards-16/S33313`, `cards-24/S33402`), Lemma K (`cards-11/S33065`).
- **30.** Prove S33230, WM or WS. The barriers above rule out fixed families of maps; use maps chosen from the terms' own stabilizers (as the projection-separation peel does) with a potential that tracks $\sum2^{-\dim}$, or an induction through the two-row target $\phi\otimes W_b$, where $\chi\ge\lceil b/2\rceil+1$ and $\sum2^{-d}\le6e$ are proved (`cards-13/S33120`). Say at each step which barrier your argument escapes, and why.
- **31.** The goal-relevant line. Prove $\chi(D^n_3)\ge cn^2$, or any $\chi(D^n_3)\ge n^{1+\epsilon}$ (S33281, `cards-15/`), without 2-adic depth. Routes: IIL3; the reach law (`cards-15/S33300`: a linear or near-linear third layer forces average reach $\Theta(n)$); the $n$ slices $x_i=1$ are copies of $D^{n-1}_2$, each of rank $\ge\frac{n-1}2$, so the question is how many slices one term can serve. Check novelty against `ledger/cards/S0311-*`, S0302 and the literature note in this brief before calling anything new.
- **32.** Line 18 proved that $L$-only counting cannot give $\gamma(a,b)\ge c\,ab$ even for product terms (S33373, S33440). Use both sides at once: is the rank of $W_a\otimes W_b$ over product terms $u\otimes v$ at least $c\,ab$ (`cards-18/S33375`, $j=0$)? More generally Schmidt rank $\le2^j$. A sum of product stabilizer states equal to a product state is a rank-one matrix written as a sum of stabilizer rank-one matrices; the junk points are the whole difficulty (S33375 Description).
- **33.** Line 17 proved R1 for decompositions whose span is invariant under $\prod\mathrm{Sym}(B_i)$ with blocks of size $\ge6$ covering $>\frac35$ of $R$ (`cards-17/S33343`). Either show that every near-optimal decomposition of $\psi_{3,b}$ can be replaced, at cost $o(b)$ terms, by one with such a span, or extend S33343 to blocks of size 3–5. Ledger S0343 caps symmetrising decompositions themselves; say why your argument avoids it.
