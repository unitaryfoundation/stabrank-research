# Round 54, wave 3 brief (2026-11-22)

Read `00-brief.md` (rules 1–8, output format) and `00-brief-wave2.md` first. All rules hold: **no Bash at all**, skeleton first, at most 80 lines per write, no edits to `ledger/`, exact card file names in your hand-back.

## Where we are (all refereed, NORM-BASED through [[S2303]](2))

- **Slope one at layer 2** (line 12, `12-past-three-quarters.md`, referees 14 and 15): $\gamma(a,b)\ge a+b-2E_1(m)-4$ for $\min(a,b)>E_1(m)=12+48\sqrt{32m\log_2(64m)}$ (S36171), so $\gamma(m,m)\ge2m-o(m)$, $\chi(D^n_2)\ge n-O(\sqrt{n\log n})$ and $\chi(D^n_k)\ge n-k-O(\sqrt{n\log n})$. Key lemma: block-directed partners (S36170), a term with large projection on a coordinate set $J$ has a partner sharing a signed Pauli with two ones in $J$; then the R5 move (S35821) removes two terms and two coordinates of that block.
- Line 02 (slope $\frac34$, S35823), line 11 (layer $k$, $(1-\frac1{2k})n$ and middle layers $\max(k,n-k)$, S36132–S36134).
- **The barrier:** moves that kill at most one term per removed coordinate, plus the W law, prove at most $a+b+O(1)$ (S36173(a)); every local statement (one term, one face, Pauli multiplicities) certifies rate at most 1 (S36173(b), S36090 carving, S35970). So slope 1 is the limit of the current method.
- **The openings:** a rate-$\frac32$ move in a model case (S36092: $t$ of maximal dimension, every pair-face of a 4-set cancelled by single partners forces two partners sharing a block Pauli, 3 terms per 2 coordinates); common stabilizers of several partners (S36091); the three-class lonely-term lemma (S36093) with the obstacles G1 (faces cancelled by combinations of weakly aligned pieces, which the layer-1 giant web S35860 does) and G2 (the middle class of partners); BM$_{\rm opt}$ for optimal decompositions (S36094, gives $\chi(D^n_2)/n\to\infty$ by S36095); Q12 of line 12 (rate-$(1+\delta)$ group moves whenever a term has block-projection dimension $\ge|T|^{1/2+\delta}$).

## Lines

| line | file | ids | task |
|---|---|---|---|
| 17 | `17-rate-above-one.md` | S36330–S36369 | global moves of rate $>1$ in optimal decompositions of $W_a\otimes W_b$: extend S36092 beyond its model case, close G1 or G2, or prove BM$_{\rm opt}$/Q12 in some range; target $\liminf\gamma(m,m)/m>2$ or $\chi(D^n_2)/n\to\infty$ |
| 18 | `18-rate-one-adversary.md` | S36370–S36409 | the other side: decompositions (or certified partial configurations) of $W_a\otimes W_b$, both blocks large, in which every group move has rate $\le1$; or any decomposition with $O(a+b)$ or $o(ab)$ terms; or the reason none exist |

Referees: S36410–S36469 (files 19 onward, 30 ids each).
