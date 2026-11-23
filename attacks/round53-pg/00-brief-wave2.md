# Round 53, wave 2 brief (2026-11-22)

Read `00-brief.md` first (objects, support form, ladder, rules 1–8, output format). All its rules hold, in particular **no Bash at all**, skeleton first, at most 80 lines per write, no edits to `ledger/`.

## What wave 1 found (attack files 01–04; referee 05 confirmed line 01, referees 06–08 running)

- **Polynomial ceiling, three independent proofs:** $N(K)=O(K^3)$ (line 01 S35223 $\frac{2048}3K^3$, referee-confirmed; line 04 S35343 $16K(K+1)(2K+1)$; line 02 S35260 $384K^3$), and $N_2(K)\le32K^2$. Tools: random-phase shadows (a rank-$K$ vector on $\Lambda_2$ has at most $8K$ vertices, on $\Lambda_3$ at most $32K$, S35221), the disjoint-support bound $\chi(g)\ge\lceil\nu/2\rceil$ (S35260), links $\langle1|_ig$ (rank $\le K$, one layer down). PG$(\beta)$ is open exactly for $\beta<3$.
- **Class result:** decompositions whose $E$-components have at most $L$ terms need $|T|\ge\binom n3/(CL^2)$, superquadratic for $L\le n^{1/2-\epsilon}$ (S35224, S35262, S35344).
- **Layer 2 is the wall for the goal-level forms:** S35211 implies PG$_2$, S1125, $\gamma(m,m)\ge m^{4/3+\epsilon}$ and Q3W$_2$ ($\chi(W_m^{\otimes3})\ge m^{2+\epsilon}$, S35263, which itself gives the goal). PG$_2$ is equivalent to a dense form (weighted graph vectors on $m$ vertices with $\ge m^{2-\eta}$ edges have $\chi\ge m^{1+\epsilon}$, S35227/S35228, S35268/S35269); every projection tool is passed by $K_m$ at rank $\Theta(m)$. Note: edge signs $\pm1$ are free, since $CZ_{ij}$ multiplies $|e_i+e_j\rangle$ by $-1$.
- **LD collapses:** the low-dimension normal form is equivalent to the bounds it gives (S35310); replacement costs reduce to the efficiency $N(K)/K$ (S35311).
- **Not blocked by layer 2:** the superlinear third layer [[S33281]] ($\chi(D^n_3)\ge n^{1+\epsilon}$; best known $\lceil n/2\rceil$, S33280) and PG$(\beta<3)$ do not imply anything superlinear at layer 2 ($\beta_2\le\beta_3<3$ allows $\beta_2=2$). A linear $\chi(D^n_2)$ still allows $\chi(D^n_3)$ up to $O(n^2)$ by the splitting recursion. So these are the first rungs that the round-52 wall does not block.

## Lines

| line | file | ids | task |
|---|---|---|---|
| 09 | `09-superlinear-third-layer.md` | S35500–S35539 | [[S33281]] and PG$(\beta<3)$ (DL$_3$, S35231) by arguments native to layer 3: links plus activity, with $E$-junk controlling terms active on many coordinates |
| 10 | `10-triple-product.md` | S35540–S35579 | [[S34138]]: is $\chi(W_m^{\otimes3})\ge m^{1+\epsilon}$? Prove it, or show it fails when $\gamma(m,m)$ is linear |

Referees: S35580–S35699 (files 11 onward, 30 ids each). Results of wave 1 are partly unrefereed: re-derive anything you use from them.
