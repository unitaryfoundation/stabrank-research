---
id: S4007
aliases: [S4007]
kind: theorem
title: Terminal-subcube rank inequality for the adaptive cascade under a non-free rest bound
status: refuted
priority: high
date: 2026-10-30
round: attacks/round35-repair
uses: [S3997, S3999, S4006]
assumes: []
concludes: []
related: [S3187, S0023, S0045, S0622, S0623]
proofs: [attacks/round35-repair/W2-K-note.md#sec-6, attacks/round31-argon/45-free-cone-subcube-self-reduction-induction.md#thm-81]
referees: []
superseded_by: S4047
tags: [dicke, three-regime-slicing, subcube-cascade, conditional-transfer, round35]
statement_sha: 53588bc883bdeb38
---

## Statement

In the setting of [[S4006]], let $M \ge 3$ and $\delta_0 \in (0, 1/4]$. Run a cascade of [[S3997]] with this $T_*$, $t = 1$ and $s_1(m) = \lfloor \alpha m \rfloor$, $\alpha := (3\delta_0/M)^{1/k}$, and let it stop at step $R$ on $\mathcal{Q}_R \cong \mathbb{F}_2^{n_R}$. Suppose $\mathcal{Q} = \mathcal{Q}_R$ satisfies the core-regularity conditions of [[S4006]], the classes there being computed in the whole decomposition $[M]$, and suppose
$$\big|\mathrm{Ov}_3^{\mathrm{shift}}(\mathcal{F})\big| + \big|\Delta_3^{\mathrm{in},(\ge 2)}\big| + h_{\Delta_3^{\mathrm{out}}}(k) \le (1 - 2\delta_0)\binom{n_R}{k}.$$
Then $|L(\mathcal{Q}_R)|\, D_k(T_*) \ge \delta_0\binom{n_R}{k}$, and
$$M^{R+1} D_k(T_*) \ge \delta_0 (3\delta_0)^R \Big(1 - \frac{k-1}{n_R}\Big)^{k} \binom{n}{k}, \qquad\text{so}\qquad M \ge \delta_0\, 2^{-k/(R+1)}\left(\frac{\binom{n}{k}}{D_k(T_*)}\right)^{\!1/(R+1)}.$$

## Description

Route Theorem 8.1(2), the honest form of [[S3187]]. What was wrong with the root: (i) it dropped core-regularity and the term $h_{\Delta_3^{\mathrm{out}}}(k)$, so its Hub-Elimination step has no input (referee R19; "S3115" is not a card); (ii) it claims the cascade terminates at $r \le R$ for a fixed $R$ whenever $M \le 3\delta_0(n/k)^{k/(R+1)}$, which nothing proves: the cascade can run for up to $\min(M,n)$ steps. Here $R$ is whatever step the cascade stops at, and the conclusion depends on it. (iii) "Full-support pieces eliminated up to a phantom defect" is unproved, and [[S2622]] does not give it; the hypothesis here is core-regularity instead. (iv) The range is $\delta_0 \le 1/4$, as in the route.

With $M = \chi(D^n_k)$, $T_* = O_k(\log n)$ and $D_k(T_*) = \Theta_k((\log n)^k)$, the last display is $\chi(D^n_k) = \Omega_{k,\delta_0}((n/\log n)^{k/(R+1)})$, uniformly in $R$. This is the route's boxed line. It beats $n^2$ at $k = 5$ for $R \le 1$ and at $k = 7$ for $R \le 2$, which would feed [[S0623]]. It is **conditional**: no decomposition is known to meet the hypotheses, and neither the bound on $R$ nor the rest bound is proved anywhere. The card is a reduction in words only; no open card is its exact hypothesis, so it has no `assumes` field.

Proof. By [[S3999]](2) with $\mu = 3$, $t = 1$, applied to $K = F_{\mathrm{prop}}^{\mathrm{deep}}(\mathcal{Q}_R)$, $|\mathrm{Ov}_3^{\mathrm{cone}}(\mathcal{F})| \le \delta_0\binom{n_R}{k}$ and $n_R \ge \alpha^R n$. Here $K \subseteq F_{\mathrm{prop}}^H(\mathcal{Q}_R)$ because a piece proper on $\mathcal{Q}_R$ was never full, so never deleted. Insert this and the hypothesis in [[S4006]]. Then $|L(\mathcal{Q}_R)| \le M$ and $\binom{n_R}{k} \ge (1 - \frac{k-1}{n_R})^k\alpha^{Rk}\binom{n}{k}$, with $\alpha^k = 3\delta_0/M$. Finally $n_R > T_* \ge 2k$ and $(3\delta_0)^{R/(R+1)} \ge \delta_0^{R/(R+1)}$ give the last bound.

Route Theorem 8.1(3) is not carded: it claims $O_{k,\mu_0}((\log n)^k)$ at $r_{\mathrm{eff}} = O(\log^2 n)$, but then $\psi_*(r_{\mathrm{eff}} + s)$ is of order $\log n\sqrt{\log\log n}$. No card uses it.

## Evidence

- `attacks/round35-repair/W2-K-note.md`, section 6.
- `attacks/round31-argon/45-free-cone-subcube-self-reduction-induction.md`, Theorem 8.1(2) and its proof.
- `attacks/round35-repair/referee-R19.md`, notes on S3187.

Refuted in round 35: the counterexample is in `attacks/round35-repair/W3-B-report.md`, under this card.

## History

- 2026-10-30 created in round 35 by agent W2-K, carding route Theorem 8.1(2) in place of S3187.
- 2026-10-30 attacks/round35-repair/W3-B-report.md: first conclusion false by X2 Example E ($R=0$, $L$ empty, $0\ge66/4$); rests on S4006. Counterexample in attacks/round35-repair/W3-B-note.md section 4.
