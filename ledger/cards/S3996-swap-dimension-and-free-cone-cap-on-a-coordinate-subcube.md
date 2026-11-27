---
id: S3996
aliases: [S3996]
kind: theorem
title: Downward-induction swap-dimension and free-cone cap on a coordinate subcube
status: refereed
priority: normal
date: 2026-10-30
round: attacks/round35-repair
uses: [S2303, S2620, S2722, S2761, S2882, S3020, S3995]
assumes: []
concludes: []
related: [S3183, S2763, S2883]
proofs: [attacks/round31-argon/45-free-cone-subcube-self-reduction-induction.md#sec-4]
referees: [attacks/round37-referee/referee-R07.md]
superseded_by:
tags: [Dicke, coordinate-subcube, swap-dimension-pruning, downward-induction, round35]
statement_sha: 9180764174155260
---

## Statement

In the setting of [[S3995]], let $r := |F_{\mathrm{full}}^H(\mathcal{Q})|$, $g := \sum_{l \in F_{\mathrm{full}}^H(\mathcal{Q})} c_l \tau_l$ on $\mathcal{Q}$, and $U := \bigcup_{l \in L(\mathcal{Q})} W_l$. Set $r_{\mathrm{eff}} := 0$ if $g \equiv 0$ on $\mathcal{Q}$, and $r_{\mathrm{eff}} := r$ otherwise. With $\psi_*$ from [[S3020]], $\mu_0 \ge 1$ and $1 \le m \le \mu_0 + 1$, let
$$d_{\mathrm{cut}}(m) := T_* + \sum_{s=m}^{\mu_0} \psi_*(r_{\mathrm{eff}} + s) + (\mu_0 - m + 1)\big(\lceil \log_2 M \rceil + 2\big).$$
Let $\emptyset \ne T' \subseteq H_{\mathrm{prop}}$ with $|T'| \le \mu_0$, let $y_0 \in (C_{T'} \setminus U) \cap \Lambda_k^{s_0}$, and put $E_0 := E_{\ker}(y_0)$. Suppose $\dim(E_0 \cap W_{l''}) \le d_{\mathrm{cut}}(|T'| + 1)$ for every $l'' \in H_{\mathrm{prop}} \setminus T'$ with $E_0 \cap W_{l''} \not\subseteq U$. Then $\dim E_0 \le d_{\mathrm{cut}}(|T'|) - 1$, and consequently, with $d := d_{\mathrm{cut}}(|T'|)$,
$$s_0^{\mathcal{Q}}(W_{T'}) + d_{\mathrm{pair}}^{\mathcal{Q}}(W_{T'}) \le d + k - 1, \qquad s_{\max}^{\mathcal{Q}}(W_{T'}) \le d + k,$$
$$\big|W_{T'} \cap \Lambda_k^{s_0}\big| \le \binom{d + k - 1}{k}\mathbf{1}_{0 \in W_{T'}} + (d + k)\binom{s_0}{k-1}.$$

## Description

Successor of [[S3183]](2) with the false case removed. What was wrong with the root: it also set $r_{\mathrm{eff}} = 0$ "when working on $H_{\mathrm{prop}}^{\mathrm{deep}}$ under $g_{\mathrm{full},\mathcal{Q}}^{\mathrm{deep}} \in \varpi^{-e_{\mathrm{sh}}}R$". The route needs a deep cell sum outside $\varpi^{-e_{\mathrm{sh}}}R$ at $y_0$, but at a deep cell point that sum is integral. Counterexample (referee R18): $k = T_* = 2$, $e_{\mathrm{sh}} = 0$, $n = s_0 = 30$, $\mu_0 = 2$, $y_0 = e_1 + e_2$, $G = y_0 + \langle e_3, e_4, e_5\rangle$, $B = \{y_{30} = 0\}$, pieces $\mathbf{1}_z$ for $z \in \Lambda_2 \setminus \{y_0\}$, $\mathbf{1}_G$, $-\mathbf{1}_z$ for $z \in G \setminus \{y_0\}$, and $\pm\varpi^{-1}\mathbf{1}_B$. The sealed claim gives $\dim E_{\ker} \le 15$; the truth is $27$. That case is dropped, and the deep web has no successor.

Proof. Every $l \in F_{\mathrm{full}}^H(\mathcal{Q}) \sqcup T'$ contains $E_0$. Put $h := g + \sum_{l \in T'} c_l \tau_l$, which on $E_0$ is a sum of $r_{\mathrm{eff}} + |T'|$ Clifford phases (when $g \equiv 0$, drop the $r$ phases of $g$). Since $y_0 \notin U$ lies in the cell, $h(y_0) = \mathbf{1}_{\Lambda_k}(y_0) = 1 \ne 0$. So $|\mathrm{supp}_{E_0} h| \ge 2^{\dim E_0 - \psi_*(r_{\mathrm{eff}} + |T'|)}$ by [[S2620]](1),(3) and [[S2303]](2) on $E_0$. Any $y \in E_0$ outside $\{y_0\} \cup U \cup \bigcup_{l''}(E_0 \cap W_{l''})$ is in the cell, off $U$, and off $\Lambda_k$ by [[S3995]](2), so $h(y) = 0$. Hence
$$2^{\dim E_0 - \psi_*(r_{\mathrm{eff}} + |T'|)} \le 1 + |L(\mathcal{Q})| 2^{T_*} + |H_{\mathrm{prop}} \setminus T'|\, 2^{d_{\mathrm{cut}}(|T'|+1)} \le M\, 2^{d_{\mathrm{cut}}(|T'|+1)},$$
which gives $\dim E_0 \le d_{\mathrm{cut}}(|T'|) - 2$. The caps follow from the dimension bound in [[S3995]](2) and $s_{\max}^{\mathcal{Q}} \le d_{\mathrm{pair}}^{\mathcal{Q}} + 1$; the layer bound from [[S2722]](2).

Remarks. A non-empty cell at $y_0$ forces $T'$ to be flat-closed in $H_{\mathrm{prop}}$, so the root's hypothesis on flat-closed supersets $T''$ is this one, read through $E_0 \cap W_{l''} = E_0 \cap W_{\overline{T' \cup \{l''\}}}$. The root's last clause, $O_{k,\mu_0}(d^k)$ when $\dim W_{T'} \le d$, is [[S2420]](1) and needs no successor.

## Evidence

- `attacks/round31-argon/45-free-cone-subcube-self-reduction-induction.md`, Theorem 4.1(2) and its proof.
- `attacks/round35-repair/referee-R18.md`, notes on S3183: this case proved; counterexample for the deep case.

## History

- 2026-10-30 created in round 35 by agent W2-K, successor of S3183(2), deep case dropped.
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R07.md`): Correct. Support bound on $E_0$, count $\le M 2^{d_{\mathrm{cut}}(|T'|+1)}$, $d_{\mathrm{cut}}(m) - d_{\mathrm{cut}}(m+1)$ identity, and caps all check; the Description's proof gives $\dim E_0 \le d_{\mathrm{cut}}(|T'|) - 2$. |
