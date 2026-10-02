# Round 3-W (8 Sept 2026): $\chi(W_n)=\Omega(n)$?

Four agents on the W-state test of Conjecture H. **Outcome: solved exactly, $\chi(W_n)=\lceil n/2\rceil$.**

- `00-brief.md` — problem, verified facts F1–F9 (reduction $\chi(W_n)=\chi(g_{n-1})$, $2\lceil\log_2n\rceil$ cap for linearity-blind arguments, restriction behaviour, arithmetic setup), routes, rules, literature (LIMDD heuristics, extent of $W_6$).
- `01-restriction-linear.md` — **route W1: the solution.** Lemma A (projection–separation, general), Lemma B ($X$-sparsity of $g_n$), Theorem 1 ($\chi(g_n)\ge\min(n+1,\chi(g_{n-2})+1)$), Theorem 2 (weighted family / Pauli-sum class), Remark C (class closed under Pauli projections), open lemmas (Dicke, generic weights, many terms per step).
- `02-arithmetic-digits.md` — route W2: $\mathbb F_2$ affine-subspace rank of $\mathbf 1_E$ is $\lceil n/2\rceil$ (via $D_a$), lowest-digit lemma, carry obstruction; independent verification of W1.
- `03-certificates.md` — route W3 (certificates; redirected to verification).
- `04-computation.md` — route W4 (exact small values as numerical check), scripts `../../scripts/wstate_*.py`.
- `REPORT.md` — coordinator's verified verdicts.
- `logs/` — transcripts mirrored by `logs/sync_logs.sh` (`r3W-routeNN-*.transcript.jsonl`), readable versions in `logs/readable/`.
- Paper draft: `../../writeup/wstate/main.tex` (standalone, 10 pp.); study guide for defending it: `../../writeup/wstate/study-guide.tex` (15 pp.).
