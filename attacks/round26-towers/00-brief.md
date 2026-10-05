# Round 26 brief: towers, invariant sub-webs, and the size of exchange depth

Started 2026-10-05 on branch `round26-towers`. This round continues round 25 (`attacks/round25-exchange/`, ledger S0057). It runs through the ledger: your deliverables are a route file and cards. The coordinator rebuilds the ledger and reads `ledger/FRONTIER.md`.

## Where round 25 left us (read `attacks/round25-exchange/REPORT.md` first)

- The right quantity is $e^{\min}(t)$: minimal 2-adic depth over **all** rank-attaining decompositions of an integral $t$ (S0100). Minimality = hereditary rigidity (S0141): every sub-sum of a rank-attaining decomposition has rank equal to its size.
- Through $E^*$ (S0155) or Prop 10.7b, a polynomial exchange law $e^{\min}(t)\le C\chi(t)^\theta$, $\theta<3/10$ (S0156), gives the goal S0045. A log law (S0157, S0171) gives $\Omega((n/\log n)^5)$.
- **The obstruction is one object, reached from three sides:** a counterexample to the exchange law must be a *hereditarily rigid, polynomially tall tower* (S0172) = a totally deep exchange-stable web of polynomial depth (S0153/S0155) = a lattice-rigid span with $a_{\max}\gg\log M$ (S0241, S0106).
- Every rigid or hereditarily rigid example known is logarithmic, with height $\le2\log_2(\text{size})$: the sieve pair, the rigid tower $V_1^{\otimes m}$ (S0105), the sieve tower $V_2^{\otimes m}$ (S0125), and the quadric Hadamard towers (S0170). For none of the infinite families is it known whether the tower decomposition is **rank-attaining** (S0134, S0154, and the open clause of S0170).
- Candidate shape of a counterexample: the **quadric chain** (route 03 of round 25): a deep chain with the flats $X_t$ replaced by non-flat quadric level sets of a rigid pair's ratio.

Round 25's resume list (REPORT, "Next if resumed"), which this round executes: (1) referees for routes 02 to 06; (2) hereditary rigidity of the smallest quadric chain and of the sieve-tower square; (3) S0131 via Smith exponents of realised thin phase patterns at $M=4$; (4) the single-class log tower law as the first provable piece of S0171.

## Routes (one agent each; file `NN-name.md` in this folder; ledger ids as listed)

| # | file | route | targets | ids |
|---|---|---|---|---|
| 01 | `01-tower-rank.md` | **Are the known log towers rank-attaining?** Decide $\chi$ of the tower targets: rigid tower $t_1^{\otimes m}$ (S0154), sieve tower $t_2^{\otimes m}$ (S0134), quadric Hadamard target $Q=s\vert_{\{q=0\}}$ (S0170's open clause $\chi(Q)=2^d$). Prove for the families, or refute with an explicit cheaper decomposition. Exact computation at the smallest cases ($m=2$, $d=2$) is wanted as ground truth. If a tower is rank-attaining, compute $e^{\min}$ of its target over other optimal spans. | S0134, S0154, S0170 | S0360 to S0379 |
| 02 | `02-tall-towers.md` | **Tall towers and the single-class law.** (a) Prove the single-class log tower law: a single valuation class $J$ whose carry is rank-attaining (S0165, S0169) has lattice exponent $\le2\log_2\vert J\vert$ (the minimality-restricted form of S0106; quadric Hadamard towers are tight). (b) Construct the smallest **quadric chain** explicitly and decide its hereditary rigidity (S0172: a "yes" is the counterexample shape). (c) S0147, the $K\le3$ exchange lemma, using S0146 and S0148. | S0171 (single class), S0172, S0147 | S0380 to S0399 |
| 03 | `03-invariant-subwebs.md` | **Invariant sub-webs.** S0209: does every rank-attaining decomposition of depth $>0$ contain a Pauli-invariant sub-web, of size $\ge2$, that contains a deepest piece? Candidate "no": a rigid rank-attaining deep span (sieve tower if S0134 holds; coordinate with route 01 through the files only). If the answer is "no" in general, find the largest class where it is "yes" (for example targets with a Pauli symmetry, or the layer $\mathbf 1_{\Lambda_5}$ via S0204/S0206/S0210), and say what recursion S0203 then gives. Secondary: S0149, S0211. | S0209, S0149, S0211 | S0400 to S0419 |
| 04 | `04-exchange-depth-growth.md` | **How large can $a_{\max}$ be?** S0187: the least $M$ with $a_{\max}(V)\ge3$ (between 4 and 8), and whether $a_{\max}\le\lfloor\log_2\dim V\rfloor+1$. S0131: rigid $\Rightarrow a_{\max}\le2\log_2M$, via Smith exponents of realised thin phase patterns (S0135), starting at $M=4$. S0106: growth of $A(M)$ (any super-logarithmic family, or a log upper bound for some natural class). Small-dimensional exhaustive search over spans is wanted as ground truth. | S0187, S0131, S0106 | S0420 to S0439 |
| 05 | `05-referee-r25-03.md` | **Referee** of round 25 route 03 (`attacks/round25-exchange/03-compression.md`). Core: S0151 (exchange-stable decompositions exist), S0152 (reduction to totally deep webs), S0153 (profile), S0155 ($E^*$ implies the bound). Then S0143, S0144, S0145, S0146, S0148, S0158 as time permits; S0141, S0142 are coordinator-verified and need only a check. | as listed | S0440 to S0459 |

Later referees (wave 2, launched as slots free): round 25 route 06 (S0201 to S0208, S0210; ids S0460 to S0479), route 04 (S0161 to S0176; S0480 to S0499), route 02 (S0122 to S0136; S0500 to S0519), route 05 (S0180 to S0185; S0520 to S0539).

## Known adversaries and test cases (test every claim against them)

Everything listed in `attacks/round25-exchange/00-brief.md` ("Known adversaries for depth"), plus: the sieve pair (rank-attaining, depth 2, hereditarily rigid, extra $\mathbb F_2$-dependence, S0168 refuted); the rigid 2-qubit span $V_1$ and $t_1$ (S0105: $e^{\min}(V_1,t_1)=1$ but $e^{\min}(t_1)=0$); the mod-4 sieve span (S0242); the deep chain (excluded from rank-attaining decompositions by S0208).

## Required reading (in this order; read only what your route needs)

1. `ledger/README.md` (the protocol) and `ledger/INDEX.md` (every card; cite by id).
2. `attacks/round25-exchange/REPORT.md` in full, and `attacks/round25-exchange/00-brief.md`.
3. Cards of your targets and everything in their `uses:`, in `ledger/cards/`.
4. By route: 01: `attacks/round25-exchange/02-rigid-spans.md` (sieve tower), `01-basis-exchange.md` and `08-referee-01.md` (rigid tower, S0105), `04-F2-dependence.md` (S0170). 02: `04-F2-dependence.md` and `03-compression.md`. 03: `06-projections.md` and `02-rigid-spans.md`. 04: `01-basis-exchange.md`, `08-referee-01.md`, `02-rigid-spans.md`, `05-small-rank-ground-truth.md`. 05: `03-compression.md` in full and the cards it cites.

## Deliverables

- Your route file, with a one-line **Status** at the top, claims labelled **Proved** / **Sketch** / **Conjecture** / **Refuted** / **Question** / **Computed** (finite exact computation, with the script path), and a closing **Hand-back** section (main results with labels; what it says about the exchange law; next step; needs from other routes).
- **Cards** in `ledger/cards/`, one per statement, from your id block only, following `ledger/TEMPLATE.md` exactly (frontmatter, `## Statement` / `## Description` / `## Evidence` / `## History`). Filename `S0xxx-short-slug.md`. `status: proved` only with a full proof in your route file and `proofs: [attacks/round26-towers/NN-name.md]`; `stated` for conjectures and questions; `uses:` lists every card the statement or proof depends on. **Search `ledger/INDEX.md` before stating** and reuse ids. Do not create cards for isolated finite values; a finite computation gets a card only when it settles a stated card or refutes one.
- **Settling an existing open card.** Never edit any card's `## Statement`. The builder forbids `proved` on conjecture and question cards. So: write the answer (or proof) as a new theorem-kind card from your block; then on the old card set `status: deprecated` and `superseded_by: S0xxx` (your answer card) if you answered a question or proved a conjecture, or `status: refuted` if you refuted a conjecture (counterexample in `## Evidence`). In both cases append to `## Evidence` and `## History` ("2026-10-05 answered by S0xxx, round 26 route NN"). Cards you target are marked `claimed` by the coordinator; leave that status alone unless you settle the card.
- Referee (05 and wave 2): verdict per card, Correct / Correct after fixes / Gap / Wrong, with a re-derivation. On Correct: add your file to `referees:` and set `status: refereed`. On Wrong: `refuted` (proof and statement wrong) or `deprecated` with `superseded_by:` a corrected card from your block (statement wrong in range or form).

## Rules

- **Tools.** Read, write and edit files freely. Save every script whose output you cite as `scripts/r26_NN_<name>.py` (NN = your route number) and record the exact command and output in your route file. Claims rest on exact arithmetic (integers, Gaussian integers, $\mathbb Z[\omega]$), never on floating-point tolerances alone. Never request a sandbox bypass.
- **Compute (user's instruction, 2026-10-05): heavy computations run on the brev box, never on the laptop.** Locally you may only run quick checks (one process, under about 30 seconds, small memory). Everything else goes to the box `stabrank-r26` (32 cores, 125 GB RAM, python3 + numpy, gcc), reachable as `ssh stabrank-r26` from the shell. Workflow:
  1. `rsync -a scripts/r26_NN_* stabrank-r26:~/stabrank-research/scripts/` (sync only your own files; other repo files are already there under `~/stabrank-research`);
  2. `ssh stabrank-r26 'cd ~/stabrank-research && nohup python3 scripts/r26_NN_x.py ARGS > logs/r26_NN_x.log 2>&1 &'` for anything long (use `multiprocessing` or several processes for parallel work; you share the 32 cores with up to four other agents, so use at most 8 at a time);
  3. poll with `ssh stabrank-r26 'tail -n 20 ~/stabrank-research/logs/r26_NN_x.log'` while you keep reasoning, then copy the log back: `rsync -a stabrank-r26:~/stabrank-research/logs/r26_NN_x.log attacks/round26-towers/data/`.
  C (`gcc -O2`) is available for hot loops; keep the C source in `scripts/` too.
- **Never** run `git`, never run `ledger/build.py` (it rewrites cards; the coordinator runs it), never edit generated files (`INDEX.md`, `FRONTIER.md`, `GRAPH.md`, `graph.dot`), and never edit other routes' files or cards outside your id block, except to append Evidence/History to the cards you settle.
- **Write early and often.** Create your route file within your first few steps; append in pieces of at most about 150 lines, keep the Status line current. (Round 25 lost agents to the output cap; a half-finished file is recoverable, an unwritten one is not.)
- Math in `$...$` (Obsidian vault). No Unicode math symbols. Plain ASCII in card titles.
- Cite ledger ids and round-25 route items; do not re-prove refereed items. Be honest: a wrong **Proved** label is the main risk this project has; label anything not fully checked as **Sketch**.
- You may not launch agents.
