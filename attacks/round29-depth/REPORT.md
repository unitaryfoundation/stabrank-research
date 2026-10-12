# Round 29 report: depth versus qubits

Written 2026-10-10 by the coordinator (draft while the last three referees, routes 48, 49, 50, finish; final counts in the last section). Brief `00-brief.md`. Fifty routes: 7 in the first wave, then follow-ups and referees launched as hand-backs arrived, with at most 10 agents at a time. Every proposed card entered the ledger only after an independent referee, with the exception of a few `proved` computation cards whose referee drafted them (S1160, S0940, S0941 then S1100).

## Headline

1. **The universal exchange route is dead.** Two-strand sign chains ([[S0662]], [[S0663]]) have $a_{\max}=2(L+1)$ at dimension $M=4L+2$, so $A(M)\ge M/2-1$ ([[S0664]]): the lattice exponent is linear up to a logarithm, not logarithmic. Refuted: [[S0426]], [[S0132]], [[S0156]], [[S0157]], [[S0388]] and the room law [[S0669]]; questions [[S0106]] and [[S0631]] answered. Independently confirmed three ways (route 03's dual certificate, route 12's enumeration, route 02's enumerator and its half-flip chains with $a_{\max}=16$ at $M=34$). Depth is also nearly free on the layer itself: a chain glues into any span of $\mathbf 1_{\Lambda_k}$ at $+O_k(n^{k-1})$ dimensions ([[S1142]]), so "depth $\ge4$ forces $Cn^2$ pieces" is equivalent to $c^*_2>0$ ([[S1143]]).
2. **The exponent $3/10$ was an artifact of layer 5.** At layer $k$ the needed law is $A_{01}(M)\le CM^\theta$ with $\theta<\tfrac12-\tfrac1k$ ([[S0626]]), so any $\theta<1/2$ suffices ([[S0628]]), and a sub-square-root $0/1$ law ([[S0627]]) is one proved hop from the goal. Dichotomy cards [[S0629]], [[S0630]].
3. **Rank-attainment is not needed.** The exact-residual count never uses it ([[S0740]]), so the goal follows from an enlargement law: a representation of the layer with $(n\chi)^C$ low pieces and shallow high pieces ([[S0744]], [[S0745]]); every known deep family becomes shallow after polynomial enlargement ([[S0743]], [[S0826]], [[S0983]]). The glue lemma [[S0701]] and the relaxed halving conjecture [[S0712]] ([[S0713]]) are the structural form; the log enlargement law [[S0828]] is the surviving universal conjecture, with the depth-$0$ form likely false ([[S0990]], [[S0991]]).
4. **The $0/1$ route survives every attack.** $0/1$ targets never attain rank in sign-chain spans of any kind ([[S0921]], [[S0922]], [[S1060]], [[S1220]]), the fan obstruction dissolved ([[S1221]]), lossless $0/1$ lifts of chain vectors do not exist with one ancilla or as graph/product lifts ([[S1542]] to [[S1544]], pending referee), and $A_{01}(4)\ge4$ with no $0/1$ gap at $M=4$ ([[S1040]], [[S1041]], pending referee). Conjecture [[S0925]] (rank-attaining spans of $0/1$ targets have depth $\le C\log_2M$) stands, with $C\ge2$ forced.
5. **Ground truth on the real target.** The layer's exchange depth is $0$ or $2$ at every known cell up to $n=10$ ([[S0720]] to [[S0727]]), carried by a sieve pair or, once, by an exact real 2-cover ([[S0764]], [[S0765]]); real pieces give even depth ([[S0763]]). New exact values: $\rho_2(\delta_{7,2})=7$, $\rho_2(\delta_{8,4})=5$ ([[S0766]], [[S0762]]), $\chi(D^{10}_2)\le9$ ([[S0760]]), and every five-term decomposition of $D^7_2$ has depth $\ge3$ ([[S1180]], [[S1181]]).
6. **Orthogonal routes.** The actual optimal decompositions of $T^{\otimes n}$ are shallow and the closure mechanism is void on $T^{\otimes n}$ ([[S1304]] to [[S1307]], pending referee). Archimedean size adds nothing to the forced 2-adic depth at polynomial scale, but the round-7 certificate barrier does not cap the 2-adic engine ([[S1364]]). A new lever: MOD$_3$ and majority targets have linear $T$-count ([[S1420]]) and, by Razborov–Smolensky through the level filtration, polynomial-size decompositions need depth $\ge\log_2n-2\log_2\log_2n$ ([[S1346]]); the method is capped at about $2\log_2n$ ([[S1422]]). A depth-free, Dicke-free reduction: an $\mathbb F_2$ approximate-degree law $\deg_\epsilon(f)\le C\chi(f)^\beta$ with $\beta<1/4$ implies the goal ([[S1426]]); pointwise methods cannot give $\beta<1$ ([[S1480]]), exact degree is at most depth plus codimension ([[S1481]]).

## Routes

| # | route | outcome | cards |
|---|---|---|---|
| 01 | general-$k$ reduction | all Proved; refereed by 09 | S0620–S0634 |
| 02 | long sign chains (box) | half-flip chains $a_{\max}=2L$, $A(22)\ge10$; refereed by 15 | S0640–S0642 |
| 03 | catch-up mechanism | two-strand chains, $A(M)\ge M/2-1$; refereed by 12 | S0660–S0670 |
| 04 | depth versus qubits | slicing inequality, Hadamard count $a_{\max}\le2h_0$, Q 3.7 answered no; refereed by 14 | S0680–S0690 |
| 05 | gap lemma | glue lemma, relaxed halving; refereed by 13 | S0700–S0717 |
| 06 | layer depth ground truth | depth 0 or 2 up to $n=10$ | S0720–S0727 |
| 07 | target-specific lever | enlargement law; refereed by 10 | S0740–S0751 |
| 08 | layer follow-ups | $\rho_2$ values, 2-cover mechanism, $\chi(D^{10}_2)\le9$; refereed by 21 | S0760–S0767 |
| 11 | enlargement law | integral rank, ladder, sieve target shallow at $n/2$; refereed by 18 | S0820–S0836 |
| 16, 23, 31 | $0/1$ vectors in chain spans | never rank-attaining; refereed by 20, 30, 34 | S0920–S0925, S1000, S1060–S1064, S1220–S1222 |
| 17, 24, 25 | referee waves | round 28 route 01, round 25 route 05, round 26 routes 01/04; two round-28 cards corrected (S0940, S1100) | S0540–S0546, S0180–S0185, S0374–S0378, S0420–S0425 refereed |
| 19 | division lemma, integral rank | multiplicativity on quadric products; refereed by 32 | S0980–S0991 |
| 22 | $A_{01}(4)$ (box) | S0588 answered yes; referee 49 running | S1040–S1045 |
| 26 | exact superlinear second layer | per-piece closure, depth-energy; refereed by 28 | S1120–S1125, S1160 |
| 27 | cheap deep layer decompositions | depth is nearly free; refereed by 33 | S1140–S1144 |
| 29 | $\chi(D^7_2)$ | not decided; depth $\ge3$ for five terms; refereed by 42 | S1180–S1182 |
| 35 | $T$-state depth over $\mathbb Z[\zeta_8]$ | shallow; referee 48 running | S1300–S1309 |
| 36, 47 | lossless lifts | no lossless lift found; 36 refereed by 46, 47 referee 50 running | S1320–S1330, S1540–S1546 |
| 37, 41, 44 | orthogonal targets | MOD$_3$ lever, approximate-degree reduction; refereed by 40, 43, 45 | S1340–S1350, S1420–S1429, S1480–S1487 |
| 38 | archimedean hybrid | negative; barrier fact; refereed by 39 | S1360–S1365 |

## What the goal now needs

Three live statements, each one proved hop from [[S0023]]: the $0/1$ law [[S0627]] (or [[S0925]] through [[S1000]]); the layer enlargement law [[S0745]] (or the log law [[S0828]], or relaxed halving [[S0712]]); the approximate-degree law [[S1425]]. The universal lattice route and any bound in the qubit count alone are closed ([[S0664]], [[S0667]], [[S0634]]).

## Errata and hygiene

- Round 28 route 01: Computation 2.1 misnames the second state of $R_3$; Computation 2.5's enumeration was incomplete (186172 realisations, and the J/K classes do have realisations, 309120 each); the clause $A(4)=4$ was unproved. Cards S0545, S0546, S0941 deprecated, replaced by S0940, S1100 (errata appended to `attacks/round28-amax/01-adversary.md`).
- The builder rejects `priority: low` and `kind: corollary`; several agent-written cards needed that fix.
- Process: this harness gives agents no Glob or Grep; prompts must list exact file paths and forbid Bash for file reading, or agents fall back to shell pipelines that prompt the user.

## Compute

Box `stabrank-r28` (gcp g2-standard-32), created at launch, used by routes 02, 08, 12, 15, 19, 21, 22, 27, 29, 35, 43, 49. Logs archived to `data/box-logs-r29.tgz` (re-archived at close). About 15 GB of route 29 `.npy` tables were left on the box and deleted with it.
