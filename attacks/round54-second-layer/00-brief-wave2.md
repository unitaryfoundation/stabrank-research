# Round 54, wave 2 brief (2026-11-22)

Read `00-brief.md` first (rules 1–8, output format). All rules hold: **no Bash at all**, skeleton first, at most 80 lines per write, no edits to `ledger/`, exact card file names in your hand-back.

## What wave 1 found

- **Line 02 (`02-exact-cancellation.md`, cards S35820–S35825): R2.** $\chi(D^n_2)\ge\frac34n-O(\sqrt{n\log n})$ and $\gamma(a,b)\ge\frac12\max(a,b)+\min(a,b)-E(m)$, $E(m)=9+36\sqrt{48m\log_2(96m)}$ (S35823), NORM-BASED through [[S2303]](2). Mechanism: an *R5 partner* of a term is another term sharing a signed Pauli of $X$-weight $\ge3$; a term without one (lonely) has dimension $\le3+12\sqrt{64K\log_2(128K)}$ (S35822: divide the face identity by the term, non-aligned pieces are Fourier-spread with codimension $\le6$, S35820, then S2303(2)); an R5 pair gives $\gamma(a,b)\ge2+\gamma(a,b-2)$ or $2+\gamma(a-2,b)$ (S35821). Referee 07 confirmed it after adversarial tests (the lonely-term bound is sharp in form; it can only fail if S2303 fails); referee 06 is still running, so treat the result as provisional. The slope $\frac34$ is the ceiling of "one guaranteed pair per move".
- Open: BM (S35824, bounded-multiplicity alignment: if each $X$-weight-$\ge3$ signed stabilizer of a term is shared by at most $r$ other terms, its vanishing faces have dimension $\le C_rK^{1-\delta}$), which gives $\chi(D^n_2)/n\to\infty$, and with $C_r$ polynomial in $r$ gives [[S1125]] (S35825). Section 1.8 sketches $\chi(D^n_k)\ge(1-\frac1{2k})n-o(n)$.
- Line 01: the support-level system is capped at $\lfloor n/2\rfloor+O(\log n)$ (S35780); the dichotomy-restriction inequality (S35781) is a first use of exact values. Line 03: layer-1 giant webs are cheap (S35860), faces plus W-stability give at most $cn\log n$ (S35862). Line 04: Schmidt-separated decompositions need $\Omega(\delta^2m^2/\log m)$ (S35901).

## Lines

| line | file | ids | task |
|---|---|---|---|
| 10 | `10-bounded-multiplicity.md` | S36090–S36129 | BM (S35824) or any form of it that gives $\chi(D^n_2)/n\to\infty$; or a construction showing moves plus lonely terms cannot pass a constant slope |
| 11 | `11-higher-layers.md` | S36130–S36169 | write out the layer-$k$ form: $\chi(D^n_k)\ge(1-\frac1{2k})n-o(n)$ and the bound for $W_{a_1}\otimes\cdots\otimes W_{a_k}$, with full proofs and constants |
| 12 | `12-past-three-quarters.md` | S36170–S36209 | improve the constant $\frac34$: several pairs per move, partners with more structure, a better potential, or combination with Theorem A (S32800); or prove $\frac34$ is the limit of this method |

Referees: S36210–S36329 (files 13 onward, 30 ids each).
