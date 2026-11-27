---
id: S40721
aliases: [S40721]
kind: lemma
title: global R-frame alignment and symmetric directional pseudometric d_B^(L0) - one random Lagrangian L0 on R preserves pi_w^B up to O(sqrt log K) for all K terms and induces a true pseudometric <= delta
status: refereed
priority: archived
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S36780, S40603]
assumes: []
concludes: []
related: [S37745, S40407, S40720, S40722, S40723, S40727]
proofs: [attacks/round62-dicke-beyond-32-25/09-tdac-dense-clusters-and-tower-window.md]
referees: [attacks/round62-dicke-beyond-32-25/12-referee-09.md]
superseded_by:
tags: [Lagrangian, symplectic, directional, pseudometric, Clifford, 2-design]
lean:
statement_sha: 61da32f438ee9f30
---

## Statement

Let $B, R$ be disjoint finite qubit sets ($N_q = |B| + |R|$), and let $T$ be a finite nonempty set of $K = |T|$ stabilizer states on $B \sqcup R$. For any Lagrangian $L_0 \le \mathbb F_2^{2|R|}$ and each $w \in T$, put $M_w^{L_0} = L_w \cap (\mathbb F_2^{2|B|} \times L_0)$, $\widetilde{\pi}_w^B(L_0) = \dim X_B(M_w^{L_0})$ ($X_B$ extracting the $X$-part on $B$), $k_w(L_0) = \dim(L_w \cap (\{0\} \times L_0))$, and for $u, w \in T$ define
$$d_B^{L_0}(u, w) = \max\big(\dim M_u^{L_0},\, \dim M_w^{L_0}\big) - \dim\big(M_u^{L_0} \cap M_w^{L_0}\big).$$
Let $W_w^{(Z)} = \{Q_R \in \mathbb F_2^{2|R|} : \exists P_B \in \mathcal Z_B,\ (P_B, Q_R) \in L_w\}$ ($\mathcal Z_B \le \mathbb F_2^{2|B|}$ the pure-$Z$ Lagrangian on $B$) and $U_w = \{Q_R \in \mathbb F_2^{2|R|} : (0, Q_R) \in L_w\} \subseteq W_w^{(Z)}$. Then:
(a) For every Lagrangian $L_0 \le \mathbb F_2^{2|R|}$ and all $u, w \in T$:
(1) $W_w^{(Z)}$ is isotropic in $(\mathbb F_2^{2|R|}, \omega_R)$, $\dim M_w^{L_0} = |B| + k_w(L_0)$, and $\widetilde{\pi}_w^B(L_0) = \pi_w^B + k_w(L_0) - \dim(W_w^{(Z)} \cap L_0) \in [\pi_w^B - \dim(W_w^{(Z)} \cap L_0),\, \pi_w^B]$;
(2) $d_B^{L_0}$ is a symmetric pseudometric on $T$ (with $d_B^{L_0}(u, w) = 0 \iff M_u^{L_0} = M_w^{L_0}$), obeys $d_B^{L_0}(u, w) \le \delta(u, w)$ everywhere, and makes $\widetilde{\pi}_w^B(L_0)$ $1$-Lipschitz: $|\widetilde{\pi}_u^B(L_0) - \widetilde{\pi}_w^B(L_0)| \le d_B^{L_0}(u, w)$;
(3) if $u = \alpha \otimes \beta_1$ and $w = (P_B \alpha) \otimes \beta_2$ across $B | R$ ($P_B$ any Pauli on $B$, $\beta_1, \beta_2$ arbitrary stabilizer states on $R$), then $L_\alpha \times \{0\} \subseteq M_u^{L_0} \cap M_w^{L_0}$, so $d_B^{L_0}(u, w) \le \max(k_u(L_0), k_w(L_0))$, and for any collection $N$ of such states sharing $L_\alpha$, $\mathrm{codim}_{M_u^{L_0}}(\bigcap_{w \in N} M_w^{L_0}) \le k_u(L_0)$.
(b) Put $t_K = \lceil \sqrt{2\log_2(4 K)} \rceil + 1$. For a uniformly random Lagrangian $L_0 \le \mathbb F_2^{2|R|}$:
(1) with probability at least $3/4$, $0 \le k_w(L_0) \le \dim(W_w^{(Z)} \cap L_0) \le t_K - 1$ holds for all $w \in T$ simultaneously (such an $L_0$ is called $t_K$-good for $T$);
(2) for every subset $T_0 \subseteq T$ and every integer $s \ge 1$, $\mathbb E_{L_0}[|\{w \in T_0 : \dim(W_w^{(Z)} \cap L_0) \ge s\}|] \le 2^{-\binom{s}{2}} |T_0|$ (independent of $K$ and $|R|$).

## Description

Resolves the centred/asymmetric star obstruction of Theorem TDAC ([[S40407]]) without contracting $R$ (which would destroy zero-sum freeness) and without collapsing at maximal entanglement (unlike $L_w \cap (\mathbb F_2^{2|B|} \times \{0\})$, which vanishes at Schmidt rank $2^{|B|}$). Replacing $\{0\}$ by a single global random Lagrangian $L_0 \le \mathbb F_2^{2|R|}$ gives subspaces $M_w^{L_0}$ of dimension $|B| + k_w \ge |B|$ whose $B$-part $X$-projection $\widetilde{\pi}_w^B$ stays within $O(\sqrt{\log K})$ of $\pi_w^B$ for all $K$ terms simultaneously via [[S40603]](b.2), and induces a true symmetric pseudometric $d_B^{L_0} \le \delta$ in which $\widetilde{\pi}_w^B$ is exactly $1$-Lipschitz. Non-NORM-BASED.

## Evidence

`attacks/round62-dicke-beyond-32-25/09-tdac-dense-clusters-and-tower-window.md`, Section 1.2 (Lemma 1.2).

## History

- 2026-11-25 created in round 62 (wave 2) by line 09.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
