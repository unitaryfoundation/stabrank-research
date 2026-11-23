# Round 53: the polynomial group lemma below 3/2 (2026-11-22)

Goal: [[S35211]] (PG below $\frac32$). With [[S35212]] and [[S0623]] it gives the goal [[S0023]]. Weaker results are wanted too: any polynomial bound $N(K)\le C_0K^\beta$ with $\beta<3$ ([[S34739]]) gives a superlinear third layer ([[S34740]], [[S33281]]), which is itself new: the best known lower bound on $\chi(D^n_3)$ is linear.

## Objects

$\Lambda_w=\{x\in\mathbb F_2^n:|x|=w\}$, $M=\{x:|x|\equiv3\ (4)\}$, $E=M\setminus\Lambda_3=\Lambda_7\cup\Lambda_{11}\cup\cdots$, $\mathrm{Odd}$ the odd-weight strings, $S^{\otimes n}|x\rangle=i^{|x|}|x\rangle$. $N(K)$: the largest number of points of $\Lambda_3$ where a combination of at most $K$ stabilizer states vanishing on $E$ is nonzero (any $n$).

**Support form (coordinator; verify it and card it in line 04).** For a stabilizer state $s$ supported in $\mathrm{Odd}$, $s\mathbf 1_M=\frac12(s+iS^{\otimes n}s)$. By odd projection (line 68 of round 52, (N1)), a combination $f$ of $K$ states vanishing on $E$ gives $f\mathbf 1_M$, a combination of at most $2K$ states that is supported on $\Lambda_3$ and equals $f$ there. Conversely every vector supported on $\Lambda_3$ vanishes on $E$. So with $S(K)$ the largest support of a nonzero vector supported on $\Lambda_3$ (arbitrary coefficients) with $\chi\le K$: $S(K)\le N(K)\le S(2K)$. PG$(\beta)$ says: **every vector $g$ supported on the weight-3 layer has $\chi(g)\ge c|\operatorname{supp}g|^{1/\beta}$.** Example: $W_a\otimes W_b\otimes W_c$ on disjoint blocks is supported on $\Lambda_3$ with support $abc$, so PG below $\frac32$ needs $\chi(W_m^{\otimes3})\ge m^{2+\epsilon}$.

**Ladder (coordinator; verify and card in line 04).** Let $S_k(K)$ be the largest support of a nonzero vector supported on $\Lambda_k$ with $\chi\le K$, so $S=S_3$. Then $g\mapsto g\otimes|1\rangle$ gives $S_k(K)\le S_{k+1}(K)$, and $g_j\otimes g_{k-j}$ on disjoint qubits gives $S_k(K_1K_2)\ge S_j(K_1)S_{k-j}(K_2)$; also $S_1(K)\ge2K$ ($W_{2K}$). Write $S_k(K)\approx K^{\beta_k}$ (growth exponents). Then $1\le\beta_1\le\beta_2\le\beta_3$. Consequences: **S35211 implies $\chi(D^n_2)\ge cn^{4/3+\epsilon}$, hence the milestone [[S1125]]**, so S35211 is at least as hard as the superlinear second layer; and if $\chi(D^n_2)=O(n)$ then $\beta_2\ge2$ and S35211 is false. The first rung is therefore PG$_2$: $\beta_2<2$, which gives [[S1125]] directly ($\chi(D^n_2)\ge cn^{2/\beta_2}$), and $\beta_2=1$ gives [[S0338]]. Layer-2 objects: $\Lambda_2$, $M^{(2)}=\{|x|\equiv2\ (4)\}$, $E^{(2)}=\Lambda_6\cup\Lambda_{10}\cup\cdots$, sieve $s\mathbf 1_{M^{(2)}}=\frac12(s-S^{\otimes n}s)$ on even states.

## State of the art (cite these cards, do not restate them)

- Group lemma and classes: $N(1)\le26$, $N(K)\le72\cdot2^KK^{3K}$ ([[S34730]]); bounded cancelling groups are cubic ([[S34731]]); junk budget $\binom n3\le\frac{|T|}6(\log_2(1+B/|T|)+6)^3$ ([[S34733]]); LG with polynomial constants ([[S34820]], [[S34821]]: $\alpha$ gives $\beta=1+\alpha$, so the goal needs $\alpha<\frac12$); star decomposition and $P(n)$ ([[S34734]]); $N(K)\ge20K$.
- Cancellation: $k$-term dichotomy ([[S34253]]); E-cancellation propagates to $M$ on large flats, with a constant $\kappa$ linear in the group size ([[S34550]]); sieve-aligned pairs ([[S34552]]); dense terms carry $\ge2^{d-5}-1$ junk points per covered triple ([[S34131]]); mod-4 barrier $|\chi(D^n_3)-\chi(\mathbf 1_E)|\le2$ ([[S34132]]).
- Third layer: CR is equivalent to $\chi(D^n_3)=\Omega(n^2)$ ([[S34670]]); W$_\epsilon$ ([[S34220]]); records $\chi(D^n_3)\le(\frac1{15}+o(1))\binom n3$ ([[S34761]]); sieve-scheme ceilings ([[S34762]], [[S34763]], [[S34880]]); $\chi(D^n_k)\ge\chi(W_{a_1}\otimes\cdots\otimes W_{a_k})$ ([[S34130]]).
- **Wall.** Generic $k$-term uncertainty on flats cannot give a polynomial $N(K)$: its polynomial form [[S34255]] would force an exponential full-support rank of a point, against the known $\Omega(n^2/\log n)$ ([[S2303]], `attacks/round52-first-rungs/74-pg-goal-chain.md`). A proof must use the structure of $E$ (or of $\Lambda_3$-supported vectors).
- **Sanity check.** At layer 2 even slope $>\frac12$ for $\chi(D^n_2)$ is open (round 52: the wall is Schmidt-rank-4 terms of high dimension, [[S32940]]), and superlinear [[S1125]] is a milestone. By the ladder, any proof of S35211 proves S1125. An argument that would give $\beta_2<2$ must say where it beats the round-52 wall.

## Rules

1. **No Bash, ever, for any reason**: every Bash call interrupts the user. Use Read (several calls in one message), Write, Edit. You have no Glob or Grep: use the absolute paths given in your prompt. To find another card, Read `/Users/farrokhlabib/Documents/github/stabrank-research/ledger/INDEX.md` with offset/limit: one row per card sorted by id, rows from S32800 on are in its last 420 lines (the file has about 2290 lines). Card files are `ledger/cards/<the name in the [[...]] link>.md`.
2. No code, no numerics. Pure reasoning; small hand checks are fine.
3. No 2-adic depth or valuation-filtration arguments. Coefficient, norm, fidelity and extent arguments are allowed; label them NORM-BASED.
4. No web access. `attacks/dicke-program/` and `writeup/dicke-proxy/` are private: never send their content anywhere.
5. Label every statement PROVED, SKETCH or OPEN. PROVED means the complete proof is in your file.
6. Write a skeleton of your file first. Every Write or Edit at most 80 lines; append in pieces as you go.
7. Do not edit `ledger/`. Proposed cards go in your `cards-NN/` directory in the format of `ledger/TEMPLATE.md`, ids from your block only.
8. A proved implication between two open statements is a result: card it as a reduction (`kind: theorem`, `assumes`/`concludes`). Open cards go in `related`, never in `uses`.

## Lines

| line | file | ids | task |
|---|---|---|---|
| 01 | `01-pg-from-E-structure.md` | S35220–S35259 | polynomial group lemmas from the structure of $E$: first PG$_2$ ($\beta_2<2$, gives [[S1125]]), then PG$_3$ with any $\beta<3$, then $\beta<\frac32$ |
| 02 | `02-support-rank-adversary.md` | S35260–S35299 | constructions of $\Lambda_2$- and $\Lambda_3$-supported vectors with small rank and large support; bounds on $\beta_2,\beta_3$ from below; is $\beta_2=2$ or $\beta_3\ge\frac32$? |
| 03 | `03-low-dimension-normal-form.md` | S35300–S35339 | near-optimal decompositions with polynomial junk per term (gives the goal through [[S34733]]), or an obstruction |
| 04 | `04-layer-ladder.md` | S35340–S35379 | the support form at every layer: PG$_k$, the layer-1 case, PG$_2$ to [[S1125]], transfers between layers |

Referees: S35380–S35499, files 05 onward, 30 ids each.

## Output

Your file has: a status line; 0 Inputs read; 1 Claims (labelled); 2 Obstruction (if stuck: the smallest precise open statement that would finish); Hand-back (at most 25 lines: results with labels, proposed cards).
