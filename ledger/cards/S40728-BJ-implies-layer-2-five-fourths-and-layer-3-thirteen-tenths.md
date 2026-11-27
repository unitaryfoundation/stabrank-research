---
id: S40728
aliases: [S40728]
kind: theorem
title: BJ(delta) implies chi(D^n_2) >= n^(min(5/4, 6/(5 - delta)) - o(1)) and chi(D^n_3) >= n^(2/5 (2 + min(5/4, 6/(5 - delta))) - o(1)), and layerwise bounded junk excess at delta_j >= 3/(4^j - 1) implies chi(D^n_k) >= n^(4/3 - 1/3 4^(-(k-1)) - o(1)) (NORM-BASED)
status: refereed
priority: archived
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S0004, S0030, S0314, S37700, S3796, S40726]
assumes: []
concludes: []
related: [S37385, S37820, S40410, S40600, S40601]
proofs: [attacks/round62-dicke-beyond-32-25/09-tdac-dense-clusters-and-tower-window.md]
referees: [attacks/round62-dicke-beyond-32-25/12-referee-09.md]
superseded_by:
tags: [W-state, Dicke, second-layer, third-layer, general-k, reduction, junk-excess, NORM-BASED]
lean:
statement_sha: 3871d4b94559c78f
---

## Statement

(a) If $\mathrm{BJ}(\delta)$ of [[S40410]] holds for some $\delta \in (0, 1]$, then with $\alpha(\delta) = \min\big(\frac{5}{4},\, \frac{6}{5 - \delta}\big) > \frac{6}{5}$ and $\beta(\delta) = \frac{2}{5}(2 + \alpha(\delta)) > \frac{32}{25}$,
$$\chi(W_m \otimes W_m) \ge m^{\alpha(\delta)} 2^{-O(\sqrt{\log m})} \ (m \ge 1), \qquad \chi(D^n_2) \ge n^{\alpha(\delta)} 2^{-O(\sqrt{\log n})} \ (n \ge 2),$$
$$\chi(W_m^{\otimes 3}) \ge m^{\beta(\delta)} 2^{-O(\sqrt{\log m})} \ (m \ge 1), \qquad \chi(D^n_3) \ge n^{\beta(\delta)} 2^{-O(\sqrt{\log n})} \ (n \ge 3),$$
where the implicit constants in $O(\cdot)$ depend only on $m_0$ from [[S40410]]. In particular, for $\delta \ge \frac{1}{5}$ this yields $\chi(D^n_2) \ge n^{5/4 - o(1)}$ and $\chi(D^n_3) \ge n^{13/10 - o(1)}$.
(b) More generally, for any fixed integer $k \ge 2$, if for every layer $j \in \{2, \dots, k\}$ there exists $m_0^{(j)}$ such that for all $m \ge m_0^{(j)}$ and $a \in [\lceil m/2 \rceil, m]$ some optimal decomposition $T$ of $W_a \otimes W_m^{\otimes(j - 1)}$ satisfies $N_{\mathrm{junk}}(T) \le |T|^{1 - \delta_j}$ (in the notation of [[S40726]]) with $\delta_j \ge \frac{3}{4^j - 1}$ (e.g. $\delta_2 \ge \frac{1}{5}$, $\delta_3 \ge \frac{1}{21}$), then with $\alpha_k = \frac{4}{3} - \frac{1}{3} 4^{-(k - 1)}$ ($\alpha_2 = \frac{5}{4}$, $\alpha_3 = \frac{21}{16} = 1.3125$, $\alpha_4 = \frac{85}{64} \approx 1.3281$),
$$\chi(W_m^{\otimes k}) \ge m^{\alpha_k} 2^{-O_k(\sqrt{\log m})} \ (m \ge 1), \qquad \chi(D^n_k) \ge n^{\alpha_k} 2^{-O_k(\sqrt{\log n})} \ (n \ge k).$$

## Description

Strictly sharpens [[S40601]] under the exact same layer-2 bounded-junk-excess conjecture [[S40410]] via geometric-bucketed thin-frame local closure ([[S40726]]), raising the conditional layer-2 cap from $16/13 \approx 1.2308$ to $5/4 = 1.2500$, the conditional layer-3 bound from layer-2 [[S40410]] alone from $84/65 \approx 1.2923$ to $13/10 = 1.3000$, and the layerwise bounded-junk-excess layer-3 bound from $220/169 \approx 1.3018$ to $21/16 = 1.3125$ (and general layer $k$ to $\frac{4}{3} - \frac{1}{3} 4^{-(k - 1)}$). NORM-BASED via [[S40726]] and [[S37700]].

## Evidence

`attacks/round62-dicke-beyond-32-25/09-tdac-dense-clusters-and-tower-window.md`, Section 1.6 (Corollary 1.8).

## History

- 2026-11-25 created in round 62 (wave 2) by line 09.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
