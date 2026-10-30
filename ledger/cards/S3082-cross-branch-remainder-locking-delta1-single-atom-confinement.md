---
id: S3082
title: "Cross-Branch Remainder Locking and Single-Atom Confinement for Gap-One 3-Cells"
kind: theorem
status: refuted
priority: high
tags: [dicke-state, stabilizer-rank, 3-cells, gap-one, cross-branch-locking, atom-confinement]
uses: [S0001, S0041, S0164, S2343, S2401, S2402, S2682, S2683, S3750, S3923]
related: [S0023, S0351, S0622]
proofs: [attacks/round31-argon/40-shifted-cutoff-iterated-shell-slicing-k5.md]
created: 2026-10-22
history:
  - {date: 2026-10-22, author: round31-argon-40, summary: "Prove cross-branch remainder locking on delta = 1 3-cells between Q_12(+i) and Q_12(-i), establishing either extra leader congruence modulo varpi^{-(e_sh+1)} R or single-atom confinement."}
superseded_by: S3924
statement_sha: 366f55d41ae2eb74
---

## Statement

Let $(l_1, l_2)$ be a leader pair at common depth $e_1 = e_2 = e_3 + 1$ ($\delta = 1$, $e_3 \ge e_{\mathrm{sh}} + 3$) with $u_1 \equiv u_2 \equiv 1 \pmod{\varpi^2}$, and assume $s_{12} \ge 1$ so that any active $\delta = 1$ third piece lies on branches $b = 3$ ($Q_{12}(+i)$) and/or $b = 4$ ($Q_{12}(-i)$) (`S2682`, `S2683`).

1. **Cross-Branch Phase Identity:** The intrinsic branch phases satisfy
   $$\eta_4(l_1, l_2) = -i\,\eta_3(l_1, l_2), \qquad \overline{\eta_4(l_1, l_2)} = +i\,\overline{\eta_3(l_1, l_2)}.$$
2. **Cross-Branch Coefficient Difference Identity:** If $l_3$ is locked to $(l_1, l_2)$ on branch $b = 3$ ($\Omega_{\{l_1, l_2, l_3\}, 3}^\circ \setminus \Lambda_k \ne \varnothing$) and $l'_3$ is locked to $(l_1, l_2)$ on branch $b = 4$ ($\Omega_{\{l_1, l_2, l'_3\}, 4}^\circ \setminus \Lambda_k \ne \varnothing$), then
   $$c_{l_3} - c_{l'_3} = -\tilde{c}_{l_3}^{(3)} + \tilde{c}_{l'_3}^{(4)} + i\overline{\eta_3}\varpi\,(c_{l_1} - c_{l_2}) \equiv i\overline{\eta_3}\varpi\,(c_{l_1} - c_{l_2}) \pmod{\varpi^{-e_{\mathrm{sh}}} R}.$$
3. **Single-Piece Dual-Branch Rigidity vs. Single-Atom Confinement:** If a **single** third piece $l_3 = l'_3$ has both $\Omega_{T, 3}^\circ \setminus \Lambda_k \ne \varnothing$ and $\Omega_{T, 4}^\circ \setminus \Lambda_k \ne \varnothing$, then:
   - The leader difference satisfies the enhanced congruence
     $$c_{l_1} - c_{l_2} \in \varpi^{-(e_{\mathrm{sh}} + 1)} R, \qquad u_1 - u_2 \in \varpi^{e_3 - e_{\mathrm{sh}}} R,$$
   - Under the canonical residue decomposition $c_l = \varpi^{-e_l} + \varpi^{-e_{\mathrm{sh}}} g_l$ with $r_l \equiv g_l \pmod{\varpi^{e_l - e_{\mathrm{sh}}}}$ (`S2683`), all three residues are simultaneously locked:
     $$r_{l_1} \equiv r_{l_2} \equiv r_{l_3} \pmod{\varpi^{e_3 - e_{\mathrm{sh}} - 1} R},$$
   - And the branch-locked residuals on $b = 3$ and $b = 4$ agree modulo $\varpi^{-e_{\mathrm{sh}}} R$: $\tilde{c}_{l_3}^{(3)}(l_1, l_2) - \tilde{c}_{l_3}^{(4)}(l_1, l_2) \in \varpi^{-e_{\mathrm{sh}}} R$.
   Conversely, if $v_\varpi(c_{l_1} - c_{l_2}) < -(e_{\mathrm{sh}} + 1)$ (i.e., $2 \le v_\varpi(u_1 - u_2) < e_3 - e_{\mathrm{sh}}$), then no single 3-cell $T = \{l_1, l_2, l_3\}$ can meet both $Q_{12}(+i) \setminus \Lambda_k$ and $Q_{12}(-i) \setminus \Lambda_k$: the pure core $\Omega_T^\circ \setminus \Lambda_k$ is **strictly confined to a single atom** $Q_{12}(+i)$ or $Q_{12}(-i)$ of the leader pair $A_{l_1} \cap A_{l_2}$.

## Proof Sketch

From Theorem `S3081`(2), $\eta_3 = -(-1)^{\varepsilon_1}i^{s_{12}}$ and $\eta_4 = (-1)^{\varepsilon_1}i^{s_{12}-1} = -i\eta_3$, giving (1). Subtracting the two locking equations $c_{l_3} = \tilde{c}_{l_3}^{(3)} - \overline{\eta_3}(c_{l_1} + i c_{l_2})$ and $c_{l'_3} = \tilde{c}_{l'_3}^{(4)} - i\overline{\eta_3}(c_{l_1} - i c_{l_2})$ and using $1 - i = -i\varpi$ and $i - 1 = i\varpi$ gives $-\overline{\eta_3}((1-i)c_{l_1} + (i-1)c_{l_2}) = i\overline{\eta_3}\varpi(c_{l_1} - c_{l_2})$, proving (2). Setting $l_3 = l'_3$ makes the left side $0$, so $\varpi(c_{l_1} - c_{l_2}) \in \varpi^{-e_{\mathrm{sh}}} R$, i.e., $c_{l_1} - c_{l_2} \in \varpi^{-(e_{\mathrm{sh}}+1)} R$, which forces $r_{l_1} \equiv r_{l_2} \equiv r_{l_3} \pmod{\varpi^{e_3 - e_{\mathrm{sh}} - 1}}$ (`S2683`).

## Verification

Full proof in `attacks/round31-argon/40-shifted-cutoff-iterated-shell-slicing-k5.md` (Theorem S3082).

## Evidence

Refuted in round 35: the counterexample is in `attacks/round35-repair/referee-R14.md`, under this card.

## History

- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R14.md`): Wrong. Residue bullet false ($c_1=c_2=\varpi^{-4}+1$, $c_3=\varpi c_1$: $g_1=1$, $g_3=\varpi$); clause 2 fails for unnormalized third piece; sketch's $\eta$ algebra false. True under route normalization. |
- 2026-10-30 attacks/round35-repair/W2-H-report.md: Wrong; residue bullet false, unnormalized third piece fails; S3924 has the difference formula and leader congruence; route's moreover $\epsilon_{12}=0$ dropped, exponent one short.
