---
id: S2664
aliases: [S2664]
kind: theorem
title: "Iterated top-shell valuation induction from E_max down to e_sh and cumulative shell-defect formula"
status: refereed
priority: archived
date: 2026-10-22
created: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S0041, S2342, S2660, S2661, S2663, S4120]
assumes: []
concludes: []
related: [S2343, S2506, S2665, S2666, S2669]
proofs: [attacks/round31-argon/19-top-shell-valuation-induction.md, attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
referees: [attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md, attacks/round36-referee/referee-N06.md]
superseded_by:
tags: [valuation-induction, top-shell, shell-defect, depth-descent, dicke-state, round31]
statement_sha: f6fb8fd638cce5e7
---

## Statement

Let $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M c_l s_l$ on $\mathbb{F}_2^n$, fix $T_* \ge k$ and an integer shallow cutoff $e_{\mathrm{sh}} \ge 0$, and let $E_{\max} = \max_{l \in H}(-v_\varpi(c_l))$. Starting from $c_l^{(E_{\max})} := c_l$, iterate the top-shell coefficient shift of [[S2663]] downward for $e = E_{\max}, E_{\max}-1, \dots, e_{\mathrm{sh}} + 1$: at step $e$, let $H_{=e}^{\mathrm{eff}} := \{l \in H : -v_\varpi(c_l^{(e)}) = e\}$, normalize $c_l^{(e)} s_l = \varpi^{-e}(1 + \varpi^3 r_l^{(e)}) s_l^{(e)}$ ($r_l^{(e)} \in R$) for $l \in H_{=e}^{\mathrm{eff}}$ via [[S2342]](1), set $\Sigma_e^{\mathrm{eff}}(x) := \sum_{l \in H_{=e}^{\mathrm{eff}}} s_l^{(e)}(x)$, and define $c_l^{(e-1)} := c_l^{(e)} - \varpi^{-e}\omega_l^{(e)} \in \varpi^{-(e-3)} R$ for $l \in H_{=e}^{\mathrm{eff}}$ and $c_l^{(e-1)} := c_l^{(e)}$ for $l \in H \setminus H_{=e}^{\mathrm{eff}}$. Put $c_l^{\mathrm{sh}} := c_l^{(e_{\mathrm{sh}})}$ and $\widetilde{G}_H^{\mathrm{sh}}(x) := \sum_{l \in H} c_l^{\mathrm{sh}} s_l(x)$. Then:

1. **(Flat-Preserving Shallow Reduction and Exact Shell-Defect Expansion):**
   Every terminal coefficient satisfies $c_l^{\mathrm{sh}} \in \varpi^{-e_{\mathrm{sh}}} R$ ($l \in H$) on the original high flats $\{A_l\}_{l \in H}$, and at every $x \in \mathbb{F}_2^n$:
   $$\sum_{l \in H} c_l s_l(x) - \widetilde{G}_H^{\mathrm{sh}}(x) = \sum_{e = e_{\mathrm{sh}}+1}^{E_{\max}} \varpi^{-e} \Sigma_e^{\mathrm{eff}}(x).$$
2. **(Exact Pointwise Agreement Off the Cumulative Shell-Defect Locus $\mathcal{E}_{\mathrm{sh}}$):**
   Let $\mathcal{N}_e^{\mathrm{eff}} := \{x \in \mathbb{F}_2^n \setminus (U_{\le T_*} \cup \mathcal{E}_{>e}) : \Sigma_e^{\mathrm{eff}}(x) \ne 0\}$ (where $\mathcal{E}_{>e} = \bigcup_{m=e+1}^{E_{\max}} \mathcal{N}_m^{\mathrm{eff}}$) and $\mathcal{E}_{\mathrm{sh}} := \bigcup_{e=e_{\mathrm{sh}}+1}^{E_{\max}} \mathcal{N}_e^{\mathrm{eff}}$. Then at every $x \in \mathbb{F}_2^n \setminus (U_{\le T_*} \cup \mathcal{E}_{\mathrm{sh}})$,
   $$\widetilde{G}_H^{\mathrm{sh}}(x) = \sum_{l \in H} c_l^{\mathrm{sh}} s_l(x) = \mathbf{1}_{\Lambda_k}(x).$$
3. **(Inductive Even-Parity and Mod-$\varpi^3$ Laws at Every Step $e$):**
   For every $e \in [e_{\mathrm{sh}}+1, E_{\max}]$ and every $x \in \mathbb{F}_2^n \setminus (U_{\le T_*} \cup \mathcal{E}_{>e})$, the active effective shell size $|T_{=e}^{\mathrm{eff}}(x)| = |\{l \in H_{=e}^{\mathrm{eff}} : x \in A_l\}|$ is **even**; and whenever $e \ge 3$, $\Sigma_e^{\mathrm{eff}}(x) + \varpi \Sigma_{e-1}^{\mathrm{eff}}(x) + \varpi^2 \Sigma_{e-2}^{\mathrm{eff}}(x) \equiv 0 \pmod{\varpi^3 R}$, so every $x \in \mathcal{N}_e^{\mathrm{eff}}$ satisfies either $|T_{=e}^{\mathrm{eff}}(x)| \ge 4$ or ($|T_{=e}^{\mathrm{eff}}(x)| = 2$ and $T_{=e-1}^{\mathrm{eff}}(x) \cup T_{=e-2}^{\mathrm{eff}}(x) \ne \emptyset$).

## Description

Proved in `attacks/round31-argon/19-top-shell-valuation-induction.md` Section 5 (Theorem 5.1). Inducts the top-shell shift $c_l^{(e)} \mapsto c_l^{(e)} - \varpi^{-e}\omega_l^{(e)}$ from $e = E_{\max}$ down to $e_{\mathrm{sh}} + 1$, collapsing the $\varpi$-adic depth of the entire high web $H$ to $\le e_{\mathrm{sh}}$ on the original flats $\{A_l\}_{l \in H}$ and expressing the exact pointwise error as $\sum_{e=e_{\mathrm{sh}}+1}^{E_{\max}} \varpi^{-e} \Sigma_e^{\mathrm{eff}}(x)$.

## Evidence

- `attacks/round31-argon/19-top-shell-valuation-induction.md` §5 (Theorem 5.1).

## History

- 2026-10-22 created in round 31 wave 2 by agent 19.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N06.md`): Minor. Telescoping, parity and the mod-$\varpi^3$ law check. $\Sigma_{e-1}^{\mathrm{eff}},\Sigma_{e-2}^{\mathrm{eff}}$ are undefined when $e\le e_{\mathrm{sh}}+2$; read them as depth shells of $c^{(e)}$. |
- 2026-10-30 Round 36: needs clause 3 of S2662 at each step, which stands; re-pointed to S4120, and S2240 dropped per N06; attacks/round36-referee/Z5-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
