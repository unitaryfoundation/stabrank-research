---
id: S2345
slug: general-mu0-high-deep-slicing-and-spanning-tree-codimension-drop
title: General-mu0 high-deep slicing inequality and spanning-tree codimension drop
kind: theorem
status: refuted
referees: [attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
priority: high
tags: [dicke-state, multiplicity-truncation, slicing-inequality, spanning-tree, codimension-drop]
uses: [S0001, S0041, S0047, S0052, S0065, S0620, S1620, S1920, S2102, S2140, S2142]
assumes: []
concludes: []
updated: 2026-04-13
proofs: [attacks/round31-argon/03-dicke-code-merging-multiplicity.md, attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
round: attacks/round31-argon
date: 2026-10-22
superseded_by: S4060
related: [S4060, S4061]
statement_sha: 5f88e546ba09b8ae
---

## Statement

Let $n > 2k \ge 6$, let $t = \mathbf{1}_{W_k} = \sum_{\nu=1}^r c_\nu s_\nu$ be a stabilizer decomposition of the Dicke state $D^n_k$, let $T_* \in \{k, \dots, n\}$ be a dimension cutoff with low/high split $L = \{\nu : \dim A_\nu \le T_*\}$, $H = \{\nu : \dim A_\nu > T_*\}$, and let $H_{\mathrm{deep}} = \{l \in H : e_l \ge e_{\mathrm{sh}} + 1\}$ for a shallow threshold $e_{\mathrm{sh}} \ge 0$.

1. **(General-$\mu_0$ low-intersection slicing inequality)** For any integer $\mu_0 \ge 1$, suppose that after exchanging or pruning the deep coefficients on $\mathbb{F}_2^n \setminus (U_{\le T_*} \cup \operatorname{Ov}_{\mu_0+1}(H_{\mathrm{deep}}))$, the deep piece is represented on $\mathbb{F}_2^n \setminus (U_{\le T_*} \cup \operatorname{Ov}_{\mu_0+1}(H_{\mathrm{deep}}))$ by a family of high flats $H'_{\mathrm{hi}}$ ($\dim A > T_*$) with coefficients in $\varpi^{-e_{\mathrm{hi}}} R$ together with a family of low intersection flats $\mathcal{F}_{\mathrm{lo}}(H_{\mathrm{deep}}, \mu_0, T_*)$ ($\dim F \le T_*$). Let $\mathcal{F}_{\mathrm{lo}}^{\max}(H_{\mathrm{deep}}, \mu_0, T_*)$ be the inclusion-maximal elements of $\mathcal{F}_{\mathrm{lo}}(H_{\mathrm{deep}}, \mu_0, T_*)$, and set
   $$
   e_* := \max(e_{\mathrm{sh}}, e_{\mathrm{hi}}), \qquad N_{\mathrm{eff}} := \left\lfloor \frac{e_*}{2} \right\rfloor + 2, \qquad E_{\mathrm{ov}} := \operatorname{Ov}_{\mu_0+1}(H_{\mathrm{deep}}) \setminus \left(U_{\le T_*} \cup \bigcup_{F \in \mathcal{F}_{\mathrm{lo}}^{\max}} F\right).
   $$
   If every flat $A \in H'_{\mathrm{hi}}$ satisfies $\dim A \ge a_{N_{\mathrm{eff}}} + \lceil 5k/2 \rceil$, then
   $$
   \binom{n}{k} \le \Bigl(|L| + \bigl|\mathcal{F}_{\mathrm{lo}}^{\max}(H_{\mathrm{deep}}, \mu_0, T_*)\bigr|\Bigr) D_k(T_*) + h_{E_{\mathrm{ov}}}(k),
   $$
   where $D_k(T) = \sum_{j=0}^{\lfloor k/2 \rfloor} \binom{k}{2j}\binom{T-k+j}{j} \le 2^{k-1}\binom{T}{\lfloor k/2 \rfloor}$ is the exact flat-slice maximum of S2140 and $h_{E_{\mathrm{ov}}}(k) = |E_{\mathrm{ov}} \cap W_k|$.

2. **(Spanning-tree codimension drop for multi-flat intersections)** For any subset $T \subseteq H_{\mathrm{deep}}$ with $|T| = t \ge 2$ and non-empty intersection $A_T := \bigcap_{l \in T} A_l \ne \emptyset$, and for any spanning tree $\mathcal{T} = (T, E(\mathcal{T}))$ rooted at $l_1 \in T$,
   $$
   \dim A_{l_1} - \dim A_T = \mathrm{codim}_{A_{l_1}}(A_T) \le \sum_{(u,v) \in E(\mathcal{T})} \mathrm{codim}_{A_u}(A_u \cap A_v).
   $$
   In particular, if $T$ is connected by pairwise intersections of relative codimension at most $c_*$, then $\dim A_T \ge \dim A_{l_1} - (t-1)c_*$. Therefore, whenever $\dim A_{l_1} > T_* + (\mu_0 - 1)c_*$, every such $t$-wise intersection ($t \le \mu_0$) automatically satisfies $\dim A_T > T_*$ and cannot contribute to $\mathcal{F}_{\mathrm{lo}}^{\max}(H_{\mathrm{deep}}, \mu_0, T_*)$.

## Proof / Evidence

**Part 1.** Set $U_{\mathrm{lo}}^* := U_{\le T_*} \cup \bigcup_{F \in \mathcal{F}_{\mathrm{lo}}^{\max}(H_{\mathrm{deep}}, \mu_0, T_*)} F$. Every flat making up $U_{\mathrm{lo}}^*$ has dimension at most $T_*$, and there are at most $|L| + |\mathcal{F}_{\mathrm{lo}}^{\max}(H_{\mathrm{deep}}, \mu_0, T_*)|$ such flats. By S0047 and S2140, every affine flat $F$ with $\dim F \le T_*$ satisfies $h_F(k) = |F \cap W_k| \le D_k(\dim F) \le D_k(T_*)$, so the union bound gives
$$
h_{U_{\mathrm{lo}}^*}(k) \le \Bigl(|L| + \bigl|\mathcal{F}_{\mathrm{lo}}^{\max}(H_{\mathrm{deep}}, \mu_0, T_*)\bigr|\Bigr) D_k(T_*).
$$
On the complement $\mathbb{F}_2^n \setminus (U_{\mathrm{lo}}^* \cup E_{\mathrm{ov}})$, the Dicke indicator $\mathbf{1}_{W_k}(x)$ agrees with $\sum_{l \in H_{\mathrm{sh}}} c_l s_l(x) + \sum_{A \in H'_{\mathrm{hi}}} \tilde{c}_A s_A(x)$, where every coefficient lies in $\varpi^{-e_*} R$ with $\lfloor e_*/2 \rfloor + 2 = N_{\mathrm{eff}}$ and every flat has dimension $\ge a_{N_{\mathrm{eff}}} + \lceil 5k/2 \rceil$. Applying the $2$-adic Baker-Campbell-Hausdorff / Polynomial Method theorem S0052 (with exception set $E = U_{\mathrm{lo}}^* \cup E_{\mathrm{ov}}$) shows that $\mathbf{1}_{W_k}$ must vanish identically outside $U_{\mathrm{lo}}^* \cup E_{\mathrm{ov}}$, i.e., $W_k \subseteq U_{\mathrm{lo}}^* \cup E_{\mathrm{ov}}$. Taking cardinalities on $W_k$ gives $\binom{n}{k} \le h_{U_{\mathrm{lo}}^*}(k) + h_{E_{\mathrm{ov}}}(k)$.

**Part 2.** Since $A_T = \bigcap_{l \in T} A_l \ne \emptyset$, the direction subspace of $A_T$ is $W_T = \bigcap_{l \in T} W_l$. For each directed edge $e = (u,v) \in E(\mathcal{T})$ of the spanning tree $\mathcal{T}$ rooted at $l_1$, consider the quotient map $\pi_e: W_{l_1} \to W_u / (W_u \cap W_v)$ restricted to $W_u \cap W_{l_1}$ (or more generally, view $W_l^\perp \subseteq (\mathbb{F}_2^n)^*$). In the dual space $(\mathbb{F}_2^n)^*$, $W_T^\perp = \sum_{l \in T} W_l^\perp$. Since $\mathcal{T}$ is a connected spanning tree on $T$ rooted at $l_1$, every vertex $l \in T$ is reached from $l_1$ by a path in $\mathcal{T}$, so
$$
W_T^\perp = W_{l_1}^\perp + \sum_{(u,v) \in E(\mathcal{T})} \bigl((W_u^\perp + W_v^\perp) / W_u^\perp\bigr),
$$
where $\dim\bigl((W_u^\perp + W_v^\perp)/W_u^\perp\bigr) = \dim(W_u \cap W_v)^\perp - \dim W_u^\perp = \mathrm{codim}_{W_u}(W_u \cap W_v) = \mathrm{codim}_{A_u}(A_u \cap A_v)$. Subadditivity of dimension yields $\dim W_T^\perp - \dim W_{l_1}^\perp \le \sum_{(u,v) \in E(\mathcal{T})} \mathrm{codim}_{A_u}(A_u \cap A_v)$, which is $\dim A_{l_1} - \dim A_T \le \sum_{(u,v) \in E(\mathcal{T})} \mathrm{codim}_{A_u}(A_u \cap A_v)$.

## Obstructions / Notes

- When $\mu_0 = 2$, S2343 proves that $\mathcal{F}_{\mathrm{lo}}^{\max}(H_{\mathrm{deep}}, 2, T_*) = \emptyset$ (zero low intersection flats are created!), so the first term is simply $|L| D_k(T_*)$.
- For $\mu_0 \ge 3$, Part 2 shows that any low intersection flat in $\mathcal{F}_{\mathrm{lo}}^{\max}(H_{\mathrm{deep}}, \mu_0, T_*)$ must come from a tuple $T$ whose spanning-tree codimension drop exceeds $\dim A_{l_1} - T_*$.

## Evidence

Refuted in round 35: the counterexample is in `attacks/round35-repair/referee-X4.md`, under this card.

## History

- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-X4.md`): Wrong. (1) reads $\binom nk\le0$ on an explicit decomposition, because $h$ is an in-layer count. Its $D_k$ is no slice maximum, and shallow high flats have no dimension hypothesis. (2) stands. |
- 2026-10-30 attacks/round35-repair/W3-D-report.md: clause 1 false in-layer (X4 Example E); true form is S4060 with S0041's $D_k$, Hilbert $h$, every high piece above threshold. Clause 2 stands, recarded as S4061.
