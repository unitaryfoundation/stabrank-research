# Attack on super-quadratic stabilizer-rank lower bounds — working directory

Started 5 Sept 2026. Goal and rules: `00-brief.md`. Literature status: `../LITERATURE.md` and `../literature/`.

## Layout
- `00-brief.md` — shared problem statement, known facts, honesty rules given to every agent.
- `01`–`10-*.md` — one report per attack route (written incrementally by the route agents; a file marked "WORK IN PROGRESS" was cut off before its final pass):
  1. degree-3 sparsity vs rank (Labib Problem 6.1, full-space quadratic phases)
  2. affine-subspace supports without the pigeonhole loss
  3. fidelity–rank inverse question ($g(r)=\inf\{F(\psi):\chi(\psi)\le r\}$)
  4. coefficient control / Gram-matrix condition numbers of stabilizer families
  5. Barnes–Wall Diophantine approximation of $|H\rangle^{\otimes n}$
  6. super-multiplicativity of approximate rank for generic tensor products (MT exit route)
  7. permutation symmetry / Schur–Weyl constraints
  8. Galois conjugates and 2-adic valuations of minimal decompositions
  9. robust rank of product states at exponentially small $\delta$, transferred via T-count
  10. barrier theorems and new reductions
- `logs/readable/route0N-*.md` — **human-readable logs** (agent reasoning, tool calls, result previews), regenerated every 60 s; read these to follow progress live.
- `logs/` — full JSONL transcripts of every agent, mirrored every 60 s by `logs/sync_logs.sh` (source: `~/.claude/projects/.../subagents/*.jsonl`, which persists on disk anyway) (`route0N-*.transcript.jsonl`; `other-*` are the literature-survey and LaTeX-conversion agents). If a report file is incomplete, the transcript has everything the agent did. To read a transcript, extract the `text` fields (they are large; grep for `"type":"text"` or search for "Proved"/"Lemma").
- `REPORT.md` (to be written by the coordinator after review) — verdict per route, verified lemmas, remaining open lemmas.

## Recovery from a dead session
1. Read `00-brief.md`, then each `0N-*.md`.
2. For any route whose report is missing or marked WORK IN PROGRESS, mine `logs/route0N-*.transcript.jsonl`.
3. Re-verify every claim labelled **Proved** before relying on it; agents were instructed to be honest but wrong "Proved" labels are the main risk.
4. The crux identified before the attack began (see `../LITERATURE.md` §2 and §7): all difficulty is cancellation among exponentially large coefficients; the fidelity–rank question (routes 3, 4) is open in both directions and its polynomial version would give exponential bounds.

## Rounds 6-9 (merged from branch `opus5`, 2026-09-14)

Only the results judged tier 1 (new theorems) and tier 2 (records, exact values) were brought to
`main`: the sharp projection-separation lemma and the universal bound
$\chi(\phi^{\otimes n})\ge\lfloor n/2\rfloor+2$ (`writeup/wstate/main.tex`, `round7/17-*`,
`round9-prep/06-phi2.*`), the transfer principle Dicke $\to$ magic state (`round7/21-tcount.md`), the
efficiency principle (`round6/02-many-terms.md`, `round7/19-eta-vs-eps.md`), and the records
$c^\ast\le3/32$, $S(13)\le54$, $S(6)=8$, $\chi(W_3\otimes W_3)=3$, $F(D^n_2)$ exact
(`round6/04,05,06`, `round7/15,16,26,28`, scripts `dicke_*`, `dtop_*`, `sym_*`, `prod_*`, `r15_*`,
`r16_*`, `r26_s13.py`, `r28_f2max.py`).

Left on `opus5` (not merged): the barrier routes (`round6/07,08,11,14`, `round7/18,22-25,27,29,30`),
the conditioning-exponent data (`round7/data/r27_*`), the round-8 persona reviews, `round9`,
`writeup/barriers/`, and `PIPELINE.md`. Known defect carried in `writeup/dicke/main.tex`:
Proposition 4.5 ("$\chi(D^n_k)\le2$ whenever $n\le k+3$") is false for $k\ge4$; the correct
condition is $k\le3$ and $n-k\le3$.
