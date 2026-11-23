# Round 52, numerics brief (2026-11-22)

The user lifted the no-numerics rule for round 52: finite checks and exact verifications may be computed, on the laptop for small jobs and on the brev box `stabrank-r52` for large ones. All other rules of `00-brief.md` hold (no 2-adic depth arguments, no web, private folders stay private, labels, no edits to `ledger/`).

## Commands (the only Bash forms allowed; anything else interrupts the user)

- Laptop, through the watchdog of `scripts/README-MEMORY.md`, one background job at a time:
  `uv run --with numpy python -u scripts/run_capped.py --gib 2 --floor 10 attacks/round52-first-rungs/numerics/<script>.py ARGS`
- Box `stabrank-r52` (64 vCPUs, 251 GB RAM, Ubuntu, system `python3` 3.10 with numpy 1.21 and sympy 1.9, `g++` 11; no uv): copy with `brev copy <local abs path> stabrank-r52:/home/ubuntu/r52/`, start a job with `brev exec stabrank-r52 "cd /home/ubuntu/r52 && nohup python3 -u run_capped.py --gib 48 <script>.py ARGS > logs/<job>.log 2>&1 &"`, poll with `brev exec stabrank-r52 "tail -n 20 /home/ubuntu/r52/logs/<job>.log"`, copy results back with `brev copy stabrank-r52:/home/ubuntu/r52/<file> <local abs path>`. C++ is allowed for heavy searches (compile on the box with `g++ -O3 -march=native -fopenmp`). On Linux the `--floor` guard is inactive; only `--gib` protects the machine. Each agent uses at most 16 cores and 48 GB on the box (five agents share it); name files with your task prefix.
- No `cd`, pipes, loops, `$var`, `cat`, `grep` or `ls` in Bash: read and search files with Read, Glob, Grep.

Scripts go in `attacks/round52-first-rungs/numerics/`, logs in `attacks/round52-first-rungs/numerics/logs/`. Exact arithmetic (integers, Gaussian integers, `fractions`, or `sympy`) for every claim that enters a card; floating point only for search, with every hit re-verified exactly. Each result file states what was computed, how, the exact verification, and the run time.

## Tasks

| task | ids | what |
|---|---|---|
| NV | S35000–S35029 | exact verification of the explicit constructions of the round: hexad tile $\chi(H_6)\le14$ (S34761), 5-gadget identities (S33000), $h_2(6)=6$ decomposition (S34340), the $W_7$ robust family (S34463), $P_0(4,6)\le6$ and $P_0(4,b)$ product decompositions (S34161, S34280), the pure $\psi_{3,3}$ decomposition (S33252), the $\rho(\mu)$ families for $\mu\le9$ (S34583), the 7-family for $|0\rangle+2|1\rangle$ (S34640), the six-term relation (S34610), the star decomposition (S34734) at small $n$ |
| NC1 | S35030–S35059 | $\rho(6)\in\{5,6\}$ (S34585) exactly; then $\rho(7)$ if cheap |
| NC2 | S35060–S35089 | $P_0(4,8)\in\{7,8\}$ (first open product cell of row 4); $\chi^{(2)}(W_8)=6$? (S34467) |
| NC3 | S35090–S35119 | dimension-5 gadgets (S33506): search for $(a,a-10,5)$-gadgets with 5 terms, $10\le a\le15$; amplifier gadgets $(7,1),(8,2),(9,3)$ (S33832 Q1) |
| NC4 | S35120–S35149 | upper bounds on $\chi(D^n_3)$ for $9\le n\le14$ by search, to see the five-step increments $\Delta_5$ behind W$_\epsilon$ (S34220) |

Every result is refereed by a second agent before it is reported.
