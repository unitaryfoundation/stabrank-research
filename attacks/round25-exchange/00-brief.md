# Round 25 brief: optimality of rank-attaining exact decompositions (ledger S0057)

Started 2026-10-02. Pure reasoning: no computation. This is the first round run through the ledger (`ledger/README.md`): every result you produce is a **card**, and the coordinator rebuilds the ledger at the end.

## The question (ledger [[S0057]])

Find a structural constraint satisfied by every **rank-attaining** exact decomposition
$$\mathbf 1_{\Lambda_5}=\sum_{l\le M}b_l\,\tau_l\mathbf 1_{A_l},\qquad M=\chi(D^n_5),$$
that is violated by the deep chains of [[S0055]]. The target shape is an **exchange lemma**: a high sub-web of 2-adic depth $e$ whose weighted sum is supported on few layer points can be replaced by fewer pieces; or, more generally, that minimality forces bounded (sublinear in $M$) depth. Any such statement with depth $\le CM^\theta$, $\theta<3/10$, at every threshold $T$ gives the working goal [[S0045]] (Prop 10.7b), hence [[S0023]] via the exact transfer [[S0043]].

The user is **not interested in finite instances**. Small cases ($\chi(D^6_3)=2$, $\chi(D^7_3)=3$, $W_n$) are allowed only as ground truth for a general statement.

## The exact setting (cite; do not re-derive)

Source: `attacks/round24-k5/10-exact.md` (route 10, refereed by 11). Notation as there: $\Lambda=\Lambda_5$, $N=\binom n5$, $D_k(d)=\binom d{\le k}$, $\varpi=1+i$, $v=v_\varpi$ ($v(2)=2$), $R=\mathbb Z[i]_{(\varpi)}$, $a_N=\lceil\log_2N\rceil$, $T$ a threshold, low pieces $\dim\le T$, $U$ = union of low supports (plus the shell $\{|x|\le4\}$ for free), high pieces the rest, $\mathrm{cl}_k$ the degree-$k$ polynomial closure.

- **Uniqueness.** For a rank-attaining decomposition the pieces are independent, so $b\in\mathbb Q(i)^M$ is unique *for that choice of pieces* (07 §2.1). Depth $e(b_H)=\max(0,-\min_Hv(b_h))$.
- **Pointwise exact closure, Thm 10.1 / Cor 10.2 ([[S0054]], refereed).** If $M\le n^{2+\epsilon}$ then at every $T\le n^{3/5-\epsilon'}$ all but $o(N)$ layer points are deep: every integral high web vanishing off $U\cup\Lambda$ has valuation $>\frac25(T+1-a_N)-3$ there.
- **Depth is cheap and decorative, Prop 10.7 ([[S0055]], refereed).** $2L+1$ independent Clifford pieces (real phases, multiplicity 3, all high) represent $\mathbf 1_{H_0}$ for a $T$-flat $H_0$ with unique coefficients of depth $2L$. So no "cheap $\Rightarrow$ shallow" law holds for non-minimal decompositions; any proof must use minimality.
- **Exact classes ([[S0053]], refereed):** depth $\le2$ for multiplicity $\le2$ off $U$ (Prop 10.3, propagation with $v(\alpha)\le2$); depth $0$ for triangularly peelable systems and for $\mathbb F_2$-independent restricted incidence (Props 10.4–10.5, Smith normal form over the DVR). **Cor 10.6:** a cheap decomposition has a positive elementary divisor $\varpi^a$, $a>\frac25(T+1-a_N)-3$, at every scale; its restricted high indicators are $\mathbb F_2$-dependent beyond their $\mathbb Q(i)$-dependences; it is not block-peelable with small determinant valuations.
- **Two-level peeling only (Prop 10.11):** mod $\varpi$ the odd cover of the depth-0 pieces lies in $U$ and is in $\mathrm{RM}(n-T-1,n)$; mod $2$ similarly; from level 2 the carries are pairwise intersections of high pieces.
- **Only the 2-adic place sees Clifford geometry (Prop 10.12).**
- **Divisibility (41 Lemma 4.4):** a Clifford sum over an $m$-flat lies in $\varpi^m\mathbb Z[i]$; Ax–McEliece form (04 Lemma 4.1): a twisted sum over a $d'$-flat has $v\ge2d'/k$.
- **Overlap lemma (05 Lemma 2.1, verified):** two non-orthogonal stabilizer states span a third stabilizer ray iff their overlap is $2^{-1/2}$ or $1/2$. Cor 2.2 (Plausible): rigid spans have all nonzero overlaps $\le2^{-3/2}$.
- **Junk reformulation (route 10 §4):** $|\chi(D^n_5)-\chi(J)|\le n+4$, $J=\mathbf 1\{|x|\equiv1\ (4),|x|\ge9\}$; the four sieve pieces are the only natural shallow high pieces known.

## The organising observation

A rank-attaining decomposition is not a fixed object: with $V=\mathrm{span}\{\tau_l\mathbf 1_{A_l}\}$ ($\dim V=M$, $\mathbf 1_\Lambda\in V$), **any** $M$ independent stabilizer states in $V$ form another rank-attaining decomposition, and more generally any $M$-dimensional stabilizer-spanned space containing $\mathbf 1_\Lambda$ does. The deep chain is killed by this freedom: its span contains $\mathbf 1_{H_0}$, and swapping it in gives depth $0$. So the right quantity is
$$e^{\min}_T(\mathbf 1_\Lambda)\;=\;\min\{e_H(T):\ \text{rank-attaining decompositions}\},$$
and Conj 10.7a ([[S0056]]) should be read as a statement about $e^{\min}$. Two sub-questions organise the round:

1. **Basis exchange.** Given a stabilizer-spanned $V\ni t$ ($t$ integral), how small can the depth of $t$ be made by choosing the stabilizer basis of $V$? Is it $\le C\log\dim V$? $\le C(\dim V)^\theta$? Where are the obstructions — spaces with few stabilizer rays (**rigid** spans)?
2. **Compression.** When does a deep sub-web of $m$ pieces have a weighted sum of stabilizer rank $<m$ (so that minimality forbids it)? Minimality is exactly: *every* sub-sum $\sum_{l\in W}b_l\tau_l\mathbf 1_{A_l}$ has rank $|W|$ (else replace). Which depth patterns are compatible with this "hereditary rigidity"?

## Known adversaries for depth (test every claim against them)

- The deep chain (Prop 10.7): depth $2L$, rank 1 after exchange.
- Hadamard: $\delta_0$ on a $d$-flat as $2^{-d}\sum$ of $2^d$ characters (depth $2d$); its span is all functions on the flat, so exchange gives depth $0$.
- The $E(6)\le7$ gadget and its tensor powers: $\delta_0$ with coefficients $1/8,1/4$; $\delta_0$ itself lies in the span.
- The doubling chain (03 Prop 3.1): raw amplitudes $(-2)^{L-t}$, depth $0$ already.
- The $\mathbb Z_4$ ladder (47 Prop 2.1), Kerdock clusters, the double Haar chain (37 Prop 4.1): exponentially ill-conditioned archimedean families; compute their 2-adic depth and their exchange depth.
- The mod-4 sieve: $\mathbf 1_{\Lambda_5}+\mathbf 1_{\Lambda_1}+J=\frac14\sum_ji^{-5j}i^{j|x|}$ (4 pieces, depth 4).

## Routes (one agent each; files `NN-name.md`, ledger ids as listed)

| # | file | route | ids |
|---|---|---|---|
| 01 | `01-basis-exchange.md` | define $e^{\min}(V,t)$ over stabilizer bases of a fixed $V$ and $e^{\min}(t)$ over all rank-attaining decompositions; prove bounds ($\log$, polynomial, or none) in terms of $\dim V$; identify what a counterexample must look like | S0100–S0119 |
| 02 | `02-rigid-spans.md` | rigid spans: stabilizer-spanned $V$ containing exactly $\dim V$ stabilizer rays; prove or refute "rigid $\Rightarrow$ shallow" for integral $t\in V$; construct rigid deep spans if they exist (overlap lemma, pairwise $2^{-3/2}$, tensor towers) | S0120–S0139 |
| 03 | `03-compression.md` | the exchange lemma proper: a high sub-web of depth $e$ whose weighted sum has support with few layer points has rank $<$ its size; prove for structured webs (chains, $K\le3$, bounded $\mathbb F_2$-dependence), and look for a deep web with hereditary rigidity | S0140–S0159 |
| 04 | `04-F2-dependence.md` | Cor 10.6(1): what $\mathbb F_2$-dependences beyond $\mathbb Q(i)$-dependences among high Clifford pieces look like (odd covers in $U$, RM structure, Prop 10.11); does each such dependence certify a replaceable sub-web or a layer-point count? | S0160–S0179 |
| 05 | `05-small-rank-ground-truth.md` | minimal depth $e^{\min}(t)$ for ranks 2 and 3 in general (classify rank-2 decompositions via the overlap lemma; rank 3); compute $e^{\min}$ for $D^6_3$ ($\chi=2$), $D^7_3$ ($\chi=3$), $W_n$ ($\chi=\lceil n/2\rceil$); is $e^{\min}$ ever forced positive? | S0180–S0199 |
| 06 | `06-projections.md` | optimality through termwise Pauli projections: $\Pi_{\pm P}$ applied termwise to a rank-attaining decomposition gives decompositions of $\Pi_{\pm P}\mathbf 1_\Lambda$ (depth $+2$ per step); combine with the unit-projection / fibre-lift ideas of rounds 10–13 ([[S0003]]) and the pointwise closure to constrain depth at deep points | S0200–S0219 |
| 07 | `07-referee-S0043.md` | **referee** of the exact transfer Prop 07.1 ([[S0043]]): `attacks/round24-k5/07-referee-04.md`; verdict Correct / Gap / Wrong with a full re-derivation of the counter circuit, the postselection step and $m=O(n)$; if Correct, set S0043 to `refereed` | S0220–S0239 |

## Required reading (in this order; use offset/limit, do not read everything)
1. `ledger/README.md` (the protocol) and `ledger/INDEX.md` (what exists; cite by id).
2. Cards `ledger/cards/S0041-*.md`, `S0054-*.md`, `S0055-*.md`, `S0056-*.md`, `S0057-*.md`, `S0043-*.md`, `S0053-*.md`.
3. `attacks/round24-k5/10-exact.md` in full (252 lines).
4. For your route: 02 `attacks/round24-k5/02-schur.md` §2 and §5; 03/04 also `attacks/round24-k5/07-referee-04.md`; 02/05 `attacks/round24-k5/05-straighten.md` §2 (overlap lemma); 06 `attacks/round13-pairs/README.md` (unit-projection lemma); 07 `attacks/round24-k5/07-referee-04.md` and `04-slack.md`.

## Deliverables
- Your route file, with a one-line **Status** at the top, claims labelled **Proved** / **Sketch** / **Conjecture** / **Refuted** / **Question**, and a **Hand-back** section (main results with labels; what it says about $e^{\min}$; next step; needs from other routes).
- **Cards** in `ledger/cards/`, one per statement, from your id block, following `ledger/TEMPLATE.md` exactly (frontmatter fields, `## Statement` / `## Description` / `## Evidence` / `## History`). Filename `S0xxx-short-slug.md`. `status: proved` only with a full proof in your route file and `proofs: [attacks/round25-exchange/NN-name.md]`; `stated` for conjectures and questions; `uses:` lists every card your statement or proof depends on (definitions included). **Search `ledger/INDEX.md` before stating** and reuse ids. Never edit the `## Statement` of an existing card; you may append to its `## History` / `## Evidence`. Only the referee (07) may set a status to `refereed`.
- Do not create cards for finite values.

## Rules
- **Use only Read, Write and Edit. Never Bash, Grep, Glob or any other tool:** they trigger permission prompts that interrupt the user. To find something, Read with offset/limit.
- **Write early and often.** Create your route file within your first few steps; append in pieces of at most about 150 lines. Keep the Status line current.
- Math in `$...$` (Obsidian vault). No Unicode math symbols. Plain ASCII in card titles.
- Cite ledger ids and round-24 item numbers; do not re-prove refereed items.
- You may not launch agents.
