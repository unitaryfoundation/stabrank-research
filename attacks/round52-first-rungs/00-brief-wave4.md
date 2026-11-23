# Round 52, wave 4 brief (2026-11-22)

Read `00-brief.md` (rules 1–9, output format), `README.md` and `00-brief-wave3.md` first. All rules of `00-brief.md` hold: no Bash, no code or numerics, no 2-adic depth, no web, private folders stay private, labels PROVED/SKETCH/OPEN, skeleton first, at most 80 lines per write, no edits to `ledger/`. At most five agents run at once, so lines start one by one.

## What wave 3 added (attack files 29–33; referee files 34–38 as they arrive)

- Gadgets with $\le4$ terms have dimension $\le4$; a dimension-5 gadget needs $\ge5$ terms on $\ge10$ qubits (`cards-29/`, refereed by 34).
- Adaptive bound: every optimal decomposition of $W_m$ has a term of dimension $<\max(7,\lceil2\log_2(m-1)\rceil)$; the open core of W-stability is a coefficient bound (L2$_0$)/(L2$_K$): near-optimal decompositions of $W_m$ have $\|\hat c\|_2^2\le C$ (`cards-30/S33536`–`S33538`).
- Third layer: exact lifting identity $\chi(D^{m+1}_k)-\chi(D^m_k)=\min_U(\mathrm{ex}(U)+\tau(U))$ (`cards-31/S33560`, `S33561`); IL3 is equivalent to twist rigidity; odd Hamming-code halves are a barrier to pure counting (`S33563`).
- Products: basis theorem $|T|\ge B+(1-\frac1A)m(\Lambda')$ (`cards-32/S33593`); first milestone $\lambda_0(a)>1$ (S33596).
- Young spans: S33343 extended to blocks $\ge3$ (`cards-33/S33620`); symmetrising is equivalent to R1.

## Lines

| line | file | ids | task |
|---|---|---|---|
| 39 | `39-twist-rigidity.md` | S33800–S33829 | twist rigidity at the third layer (IL3), hence $\chi(D^n_3)=\Omega(n^2)$ |
| 40 | `40-coefficient-bound-W.md` | S33830–S33859 | (L2$_0$)/(L2$_K$): bounded coefficients for near-optimal $W_m$ decompositions |
| 41 | `41-product-milestone.md` | S33860–S33889 | $\lambda_0(a)>1$ for some $a$ (S33596) |
| 42 | `42-junk-charge-third-layer.md` | S33890–S33919 | HW (S33565): junk charge for singleton-class third-layer decompositions |
| 43 | `43-pencil-tau.md` | S33920–S33949 | Q$\tau$ (S33624) and the pencil $\sigma(b)$ |

Referees: S33950–S34099 (lines 44–48, 30 ids each).
