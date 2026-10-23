# Proposed Updates to Existing Cards (Route 23)

Per instructions in `attacks/round30-structure/00-brief.md`, `ledger/` was not modified directly. When merging `attacks/round30-structure/cards-23/`, apply the following status/history updates to existing cards:

## 1. `S1063` (`ledger/cards/S1063-fan-chain-open-question.md`)
- **Recommended status update:** `status: answered` (settled negatively for all $L \ge 2$ and all $s \ge 1$; for $L = 1$, $e \le 4$ is bounded), `superseded_by: S2128`.
- **Add to `related:`** `S2127, S2128, S2129`
- **Add to `## History`:**
  - `2026-10-14 (attacks/round30-structure/23-cell-01-rank.md, S2128): Settled negatively for all L >= 2 and all s >= 1 (both parallel and unpairable leaf quadratics). By the Truncated-Spine Edge Theorem (S2127) applied at cut level k_0 = L - 2 (where the single spine block p_{L-2} has |ch(p_{L-2})| = 1 so Z_{p_{L-2}} = F_{p_{L-1}} is a single flat and beta^{nf}_{L-2} = 0), every 0/1 vector t in V satisfies chi(t) <= M - (L - 1) = 2s + L + 1 < M for all L >= 2 and all s >= 1. Thus no fan chain with L >= 2 ever attains rank M on a 0/1 vector, and fan chains cannot produce unbounded depth for rank-attaining 0/1 vectors.`

## 2. `S1222` (`ledger/cards/S1222-nonflat-internal-zone-obstruction.md`)
- **Recommended status update:** `status: answered` (settled negatively: removing hypothesis `S0920`(ii) does NOT allow polynomial-size rank-attaining $0/1$ chain families with $\omega(\log M)$ depth), `superseded_by: S2129`.
- **Add to `related:`** `S2127, S2128, S2129`
- **Add to `## History`:**
  - `2026-10-14 (attacks/round30-structure/23-cell-01-rank.md, S2129): Settled negatively. By the Truncated-Spine Edge Theorem (S2127) applied at every cut level k_0 in {1, ..., L'} of the active sub-chain, rank-attainment chi(t) = M forces beta_{k_0} >= beta^{nf}_{k_0} >= sum_{k=0}^{k_0 - 1} beta_k for all 1 <= k_0 <= L' (and beta^{br}_{k_0} >= sum_{k=0}^{k_0 - 1} beta_k for all 1 <= k_0 < L', since |ch(p)| <= 1 implies Z_p is a single flat or empty even when Q_{k_0} is non-flat). By induction sum_{k=0}^{L'} beta_k >= 2^{L'} beta_0, so M >= 2^{L'+1} and e^{min}(V, t) <= 2(L'+1) <= 2 log_2 M. Thus S0925 holds with C = 2 on ALL same-mode sign chains satisfying S0920(i),(iii) with arbitrary quadratics and arbitrary leaves.`

## 3. `S0925` (`ledger/cards/S0925-rank-attaining-zero-one-bounded-depth.md`)
- **Add to `related:`** `S2124, S2126, S2127, S2128, S2129`
- **Add to `## History`:**
  - `2026-10-14 (attacks/round30-structure/23-cell-01-rank.md, S2127, S2129): Proved unconditionally with C = 2 (e^{min}(V, t) <= 2 log_2 M) on the entire class of same-mode sign chains satisfying S0920(i),(iii) with arbitrary level quadratics, arbitrary branching profiles, and arbitrary leaf quadratics (removing hypothesis S0920(ii) from S1221 and settling S1063 and S1222 negatively). Also proved Universal Bridge-Forest Gluing and the Forced Cell-Constancy Dichotomy (S2126) for arbitrary Clifford-phase bridge forests.`
