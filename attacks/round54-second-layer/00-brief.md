# Round 54: past slope 1/2 at the second layer (2026-11-22)

Goal: the milestone [[S1125]], $\chi(D^n_2)\ge n^{1+\epsilon}$. Round 53 showed that every layer-3 route to the goal passes through it (S35511: $\chi(D^n_3)\le1+(n-3)\chi(D^{n-1}_2)$). Wanted, in order of size: **R2** $\liminf\chi(D^n_2)/n>\frac12$ (round 52's open first rung), then $\chi(D^n_2)/n\to\infty$, then $n^{1+\epsilon}$, and the same for $\gamma(m,m)=\chi(W_m\otimes W_m)$ ($\chi(D^{2m}_2)\ge\gamma(m,m)$). Best known: $\chi(D^n_2)\ge\lfloor n/2\rfloor+1$ for $n\ge7$ (S32860); upper $(\frac{19}{240}+o(1))n^2$.

## What a linear decomposition must look like (round 53, refereed)

Write $E^{(2)}=\Lambda_6\cup\Lambda_{10}\cup\cdots$; after the even projection and the mod-4 sieve $s\mathbf 1_{M^{(2)}}=\frac12(s-S^{\otimes n}s)$ (both free up to a factor 2), all junk sits on $E^{(2)}$.
- Block dimension reach (S35500): $\binom n2\le4\sum_s(d_s+1)$, so $|T|\le Cn$ forces average dimension $\ge n/(8C)$.
- Junk budget (S35502): $\binom n2\le8|T|(\log_2(1+B/|T|)+5)$, so $|T|\le Cn$ forces average junk $2^{\Omega(n/C)}$ on $E^{(2)}$, all of it cancelling exactly.
- Shadows (round 53 line 01, S35221): a rank-$K$ vector on $\Lambda_2$ has at most $8K$ vertices; $N_2(K)\le32K^2$.
- Face lemma (S35611, NORM-BASED, from [[S2303]](2)): on the face of a covered pair, $\dim U_y\le N(y)+\min(3(k-1),12\sqrt{k\log_2 2k})$, $N(y)$ the number of partial traces avoiding $y$. In the linear regime the dimensions ($\approx n$) dwarf $\sqrt{K\log K}$ ($\approx\sqrt n$), so uncertainty is at its strongest here.
- Flat dichotomy and aligned partners (S35660, S35661); staircases (S35655) and random-staircase caps (S35613) show where the face lever stops at layer 3: $\max(\chi(D^{n-1}_2),O(n\log n))$. The layer-2 cap has not been computed.
- Junk localization (S35540): $|\gamma(m,m)-\chi(\mathbf 1_{E_m}^{\otimes2})|\le2m+10$, $E_m$ the weights $5,9,\dots$.

## Round 52 and earlier (cite, do not restate)

The wall: Schmidt-rank-4 terms of high dimension ([[S32940]]); Theorem A $51|T|\ge56\chi(\phi)-5t_4$ (S32800); W-stability reductions ([[S32865]], [[S33230]], [[S33123]]); bounded-coefficient forms ([[S33537]]); excess targets ([[S32866]], [[S33032]]); round 21: weighted relaxations are tight near $n/2$ (CZ-linked Bell pairs) and pairwise-overlap data cannot decide, so a proof must use more than pairwise overlaps. Depth and 2-adic arguments are excluded.

## Rules

1. **No Bash, ever, for any reason**: every Bash call interrupts the user. Use Read (several calls in one message), Write, Edit. You have no Glob or Grep. Use the absolute paths in your prompt; to find another card, Read `/Users/farrokhlabib/Documents/github/stabrank-research/ledger/INDEX.md` with offset/limit (one row per card, sorted by id; rows from S32800 on are in its last 420 lines; S0001–S2400 near the top third). Round-53 results not in the ledger: read the round-53 attack files `/Users/farrokhlabib/Documents/github/stabrank-research/attacks/round53-pg/NN-*.md` and the card files named in your prompt.
2. No code, no numerics. Pure reasoning; small hand checks are fine.
3. No 2-adic depth or valuation-filtration arguments. Coefficient, norm, fidelity, extent and uncertainty arguments are allowed; label them NORM-BASED.
4. No web access. `attacks/dicke-program/` and `writeup/dicke-proxy/` are private: never send their content anywhere.
5. Label every statement PROVED, SKETCH or OPEN. PROVED means the complete proof is in your file.
6. Write a skeleton of your file first. Every Write or Edit at most 80 lines; append in pieces as you go.
7. Do not edit `ledger/`. Proposed cards go in your `cards-NN/` directory in the format of `ledger/TEMPLATE.md`, ids from your block only. **List the exact file name of every card in your hand-back** (referees cannot list directories).
8. A proved implication between two open statements is a result: card it as a reduction (`kind: theorem`, `assumes`/`concludes`). Open cards go in `related`, never in `uses`. Before calling something new, check whether it is a restatement of the target (round 53 lost three targets that way: LD, UD, UDcov).

## Lines

| line | file | ids | task |
|---|---|---|---|
| 01 | `01-inequality-system.md` | S35780–S35819 | the system of necessary conditions above, at layer 2: the least $|T|$ it allows; R2 or $\omega(n)$ from it, or the cap configuration |
| 02 | `02-exact-cancellation.md` | S35820–S35859 | use the exact values: structure forced by exact $E^{(2)}$-cancellation among high-dimensional terms (aligned partners, shared Paulis, sieve pairs), turned into a counting gain |
| 03 | `03-adversary.md` | S35860–S35899 | giant-web decompositions of $D^n_2$, $W_m\otimes W_m$ or $\mathbf 1_{E^{(2)}}$: sub-quadratic constructions, or which constraint they violate |
| 04 | `04-operator-uncertainty.md` | S35900–S35939 | $\gamma(m,m)$ through the operator picture: terms as maps $A\to B$ split by Schmidt rank, [[S2303]](1) for the Clifford-like part |

Referees: S35940–S36099, files 05 onward, 30 ids each.

## Output

Your file has: a status line; 0 Inputs read; 1 Claims (labelled); 2 Obstruction (if stuck: the smallest precise open statement that would finish, checked not to be a restatement of the target); Hand-back (at most 25 lines: results with labels, proposed cards with exact file names).
