---
id: S41362
aliases: [S41362]
kind: theorem
title: multi-Pauli code-projector R5, uniform directional ball-size cap, and multi-scale packing rigidity for W_m (x) Phi and PBIL_eta (non-NORM-BASED in (a)-(c), NORM-BASED in (d))
status: refereed
priority: archived
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S0004, S36780, S37700, S40721, S41042, S41123, S41125, S41240]
assumes: []
concludes: []
related: [S37942, S38980, S40801, S41041, S41043, S41363]
proofs: [attacks/round62-dicke-beyond-32-25/25-bounded-distance-connectivity-and-shell-pruning.md]
referees: [attacks/round62-dicke-beyond-32-25/29-referee-25.md]
superseded_by:
tags: [W-state, product, Pauli-projection, code-projector, directional, ball-size, packing, rigidity, PBIL, NORM-BASED, round62]
lean:
statement_sha: 01a8d61575ecff1b
---

## Statement

Use $T^{(0)}(L_0), \bar T_A^{(0)}(L_0), M_w^{L_0}, d_A^{L_0}$ from [[S40721]] and [[S41042]], and write $G_a^{(2 s)} := \chi(W_a \otimes \Phi) - \chi(W_{a - 2 s} \otimes \Phi)$ and $\alpha(\mathcal G_{s - 1}(\bar T_A^{(0)}(L_0)))$ for the maximum number of elements of $\bar T_A^{(0)}(L_0)$ at pairwise $d_A^{L_0}$-distance $\ge s$.
- (a) *(Multi-Pauli code-projector R5 and exact killing expectation; pure algebra, non-NORM-BASED.)* Let $a \ge 3$, $\Phi \ne 0$ on a disjoint register $R$, and $T$ an optimal decomposition of $W_a \otimes \Phi$. Let $G \le \mathcal P_{A \sqcup R}$ be any abelian group of Hermitian signed Paulis with $-I \notin G$ and $|G| = 2^s$ ($1 \le s \le \lfloor (a - 1)/2 \rfloor$) such that $V := X(G)_A \le \mathbb F_2^A$ has $\dim V = s$ and minimum Hamming weight $\ge 2$ (every $v \in V \setminus \{0\}$ has $|v| \ge 2$). Writing $\overline{G} \le \mathbb F_2^{2(a + |R|)}$ for the unsigned symplectic image of $G$:
  1. there exists $D \subseteq A$ with $|D| \le 2 s \le a - 1$ such that $|v_D| \ge 2$ for all $v \in V \setminus \{0\}$, and for every character $\chi \in \widehat{G}$, $\Pi_\chi := \frac{1}{2^s}\sum_{Q \in G} \chi(Q) Q$ satisfies $\langle 0_D | \Pi_\chi(W_a \otimes \Phi) = 2^{-s} W_{A \setminus D} \otimes \Phi$;
  2. for every stabilizer state $w$ on $A \sqcup R$, $\Pr_{\chi \in \widehat{G}}[\Pi_\chi w = 0] = 1 - 2^{-\dim(\overline{G} \cap L_w)}$;
  3. consequently,
     $$\sum_{w \in T} \big(1 - 2^{-\dim(\overline{G} \cap L_w)}\big) \ \le \ \chi(W_a \otimes \Phi) - \chi(W_{a - |D|} \otimes \Phi) \ \le \ G_a^{(2 s)}.$$
- (b) *(Uniform directional ball-size cap; 100% non-NORM-BASED.)* For every integer $a \ge 3$, nonzero $\Phi$ on $R$, optimal decomposition $T$ of $W_a \otimes \Phi$, Lagrangian $L_0 \le \mathbb F_2^{2|R|}$, and integer $1 \le s \le \lfloor (a - 1)/2 \rfloor$: for every $u \in T^{(0)}(L_0)$ with $\pi_u^A \ge s$ if $T$ is odd-canonicalized on $A$ ([[S41125]](d)) — or with $\pi_u^A \ge s + 1$ for arbitrary optimal $T$ —
  $$\big|B_{d_A^{L_0}}(u,\, s - 1) \cap T^{(0)}(L_0)\big| \ \le \ 2 G_a^{(2 s)}$$
  (and $\le 2 G_a^{(2 s)} - 1$ whenever $s \ge 2$ and $G_a^{(2 s)} \ge 1$).
- (c) *(Multi-scale packing rigidity on $W_m \otimes \Phi$ and `PBIL_\eta`; 100% non-NORM-BASED, all ranks $K$.)*
  1. For every integer $m \ge 12$, nonzero $\Phi$ ($g = \chi(\Phi) \ge 1$, $K = \chi(W_m \otimes \Phi) \le \frac{m g}{24}$), and every integer $1 \le s \le \min(\lfloor \frac{m g}{8 K} \rfloor,\, \lfloor \frac{m}{8} \rfloor)$, at some stage $a \in (\frac{m}{2}, m]$, $G_a^{(2 s)} \le \frac{6 s K}{m}$, and on every odd-canonicalized optimal decomposition $T$ of $W_a \otimes \Phi$, every $u \in T^{(0)}(L_0)$ with $\pi_u^A \ge s$ obeys $|B_{d_A^{L_0}}(u, s - 1) \cap T^{(0)}(L_0)| \le \frac{12 s K}{m}$ and
     $$\mathbb E_{L_0}\!\left[\alpha\big(\mathcal G_{s - 1}(\bar T_A^{(0)}(L_0))\big)\right] \ > \ \frac{m g}{80\, s K}.$$
  2. Let $\Psi \ne 0$ on $R$ ($g = \chi(\Psi)$), $f(c) = \chi(\Psi \otimes W_c)$, $c \ge 8$, $\eta \in (0, \frac{1}{4}]$, and $f(c) < (1 + \eta) g$. For every integer $1 \le s \le \lfloor c/4 \rfloor$, on every odd-canonicalized optimal decomposition $T$ of $\Psi \otimes W_c$, every $u \in T^{(0)}(L_0)$ with $\pi_u^C \ge s$ obeys $|B_{d_C^{L_0}}(u, s - 1) \cap T^{(0)}(L_0)| < 2 \eta g$ and $\mathbb E_{L_0}[\alpha(\mathcal G_{s - 1}(\bar T_C^{(0)}(L_0)))] > \frac{3}{20 \eta}$. Moreover, if $c \ge 16$ and $1 \le s \le \lfloor c/8 \rfloor$, then at some $c' \in (\frac{c}{2}, c]$, on every odd-canonicalized optimal decomposition $T$ of $\Psi \otimes W_{c'}$, every $u \in T^{(0)}(L_0)$ with $\pi_u^C \ge s$ obeys $|B_{d_C^{L_0}}(u, s - 1) \cap T^{(0)}(L_0)| < \frac{12 s \eta g}{c}$ and $\mathbb E_{L_0}[\alpha(\mathcal G_{s - 1}(\bar T_C^{(0)}(L_0)))] > \frac{c}{40\, s \eta}$.
- (d) *(NORM-BASED upgrade via [[S41240]](b.2).)* There exists an absolute constant $C > 0$ such that for every integer $m \ge 16$, nonzero $\Phi$ ($g = \chi(\Phi) \ge 1$, $K = \chi(W_m \otimes \Phi) \le \frac{m g}{24}$), and every integer $1 \le s \le \min(\lfloor \frac{m g}{8 K} \rfloor,\, \lfloor \frac{m}{16} \rfloor)$, at least $\lceil \frac{m}{24} \rceil \ge 1$ stages $a \in (\frac{m}{2}, m]$ simultaneously satisfy $G_a^{(2)} \le \frac{24 K}{m}$, $G_a^{(2 s)} \le \frac{24 s K}{m}$, and on every odd-canonicalized optimal decomposition $T$ of $W_a \otimes \Phi$,
  $$\mathbb E_{L_0}\!\left[\alpha\big(\mathcal G_{s - 1}(\bar T_A^{(0)}(L_0))\big)\right] \ \ge \ \frac{m^3 g}{s K^{5/2}}\, 2^{-C\sqrt{\log_2(2 m g)}}.$$

## Description

Generalizes single-Pauli R5 ([[S37700]] Lemma D0(iv)) to arbitrary rank-$s$ abelian code projectors $\Pi_\chi = \frac{1}{2^s}\sum_{Q \in G} \chi(Q) Q$ whose $A$-block $X$-projection $V = X(G)_A$ has dimension $s$ and minimum Hamming weight $\ge 2$. Picking an information set $I \subseteq A$ ($|I| = s$) of $V$ and one extra witness coordinate $p_i \in A \setminus I$ per basis vector $u_i \in V$ yields $D = I \cup \{p_i\}$ of size $\le 2 s$ such that every $v \in V \setminus \{0\}$ satisfies $|v_D| \ge 2$, killing all $Q \in G \setminus \{I\}$ on $W_a \otimes \Phi$ under $\langle 0_D |$. Averaging over $\chi \in \widehat{G}$ gives the exact killing identity $\sum_{w \in T}(1 - 2^{-\dim(\overline{G} \cap L_w)}) \le G_a^{(2 s)}$: unlike single-Pauli R5 (which only kills terms sharing one Pauli), $\Pi_\chi$ simultaneously kills half of every term at codimension $\le s - 1$ from $\overline{G}$. Instantiating $G \le M_u^{L_0}$ proves the uniform directional ball-size cap $|B_{d_A^{L_0}}(u, s - 1) \cap T^{(0)}(L_0)| \le 2 G_a^{(2 s)}$ around every fat term $u$ — ruling out dense single-ball concentration that [[S41123]](b)'s global covering bounds leave open — and forces multi-scale packing numbers $\alpha(\mathcal G_{s - 1})$ across all radii $s$ simultaneously (at layer 2 and $K = m^{6/5}$, $\frac{m}{s} 2^{-O(\sqrt{\log m})}$ terms at pairwise distance $\ge s$ for all $1 \le s \le c m^{4/5}$). Parts (a)–(c) are 100% non-NORM-BASED; part (d) is NORM-BASED via [[S41240]](b.2).

## Evidence

- `attacks/round62-dicke-beyond-32-25/25-bounded-distance-connectivity-and-shell-pruning.md`, Section 1.3 (Theorem 1.3).

## History

- 2026-11-25 created in round 62 (wave 5) by line 25.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
