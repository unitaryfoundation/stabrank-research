---
id: S38850
aliases: [S38850]
kind: lemma
title: W-tower stall is hereditary under parity projection and restriction to sub-blocks, and capped growth under a fixed-size W_l block implies TG-prime for m >= max(m_0, l) (corrects S38641)
status: refereed
priority: normal
date: 2026-11-23
round: attacks/round59-bk-star
uses: [S0001, S0004, S38251]
assumes: []
concludes: []
related: [S38641, S38190, S38251, S38646, S38645, S38721, S0350, S0366, S0368, S0339]
proofs: [attacks/round59-bk-star/08-referee-02.md, attacks/round59-bk-star/02-entangled-regime.md]
referees: [attacks/auto-S38850-referee-wtower-stall/referees.md#01-referee-s38850]
superseded_by:
tags: [W-tower, restriction, parity, hereditary, stall]
lean:
statement_sha: cadfaf22735470fd
---

## Statement

Let $\Psi\ne0$ be a vector on qubits $R$, $C$ a disjoint block of $m\ge2$ qubits, $W_I=\sum_{i\in I}|e_i\rangle$ for $I\subseteq C$, and $T$ a finite set of stabilizer states on $C\cup R$ whose span contains $W_m\otimes\Psi$.
(a) $\Pi=\frac12(I-Z_C^{\otimes m})$ fixes $W_m\otimes\Psi$. If $|T|=\chi(W_m\otimes\Psi)$, the vectors $\Pi t$ ($t\in T$) are nonzero and pairwise non-parallel, their span contains $W_m\otimes\Psi$, each is supported on odd-weight strings of $C$, and $\langle e_i|_C\Pi t=\langle e_i|_Ct$ for every $i$.
(b) For nonempty $I\subseteq C$, $R_I=\langle0|_{C\setminus I}\otimes I_R$ sends stabilizer states to stabilizer states or $0$ and $R_I(W_m\otimes\Psi)=W_I\otimes\Psi$. Hence $\chi(W_l\otimes\Psi)\le\chi(W_{l'}\otimes\Psi)$ for $1\le l\le l'\le m$, and at most $|T|-\chi(W_{|I|}\otimes\Psi)\le|T|-\chi(\Psi)$ elements $t\in T$ have $R_It=0$.
(c) Suppose every $t\in T$ is supported on odd-weight strings of $C$, and put $S_t=\{i\in C:\ e_i\in\pi_C(\mathrm{supp}\,t)\}$. If $I\subseteq S_t$, then the $C$-projection of the support of $R_It$ is exactly the set of odd-weight strings of $\mathbb F_2^I$. For $I$ a uniformly random $l$-subset of $C$, $\mathbb E\,|\{t\in T:I\not\subseteq S_t\}|\le l\,(|T|-\chi(\Psi))$.
(d) Fix $l\ge3$, $\delta>0$, $\epsilon\in(0,1]$ and $m_0$. Suppose that for all integers $m\ge\max(m_0,l)$ and $1\le j\le\frac{3\log_2m}{\log_2(1+\delta)}$,
$$\chi\big(W_l\otimes W_m^{\otimes j}\big)\ \ge\ \min\big\{(1+\delta)\chi(W_m^{\otimes j}),\ m^{2+\epsilon}\big\}.$$
Then $\chi(W_m^{\otimes(j+1)})\ge\min\{(1+\delta)\chi(W_m^{\otimes j}),m^{2+\epsilon}\}$ for the same $m$ and $j$, i.e. TG$'$ ([[S38190]]) holds with $\delta,\epsilon$ and $\max(m_0,l)$.

## Description

This is S38641 with two repairs.
- (d) of S38641 claimed TG$'$ "with the same constants" for every $m\ge m_0$. The proof needs $l\le m$, and at $m=2$ TG$'$ fails ($W_2$ is a stabilizer state) while the hypothesis holds ($\chi(W_3\otimes W_2^{\otimes j})=2$).
- The hypothesis of (d) is now capped, which is weaker.

Proof.
- (a): $W_m$ has odd weight, and $\Pi$ is a Pauli projector. The nonzero $\Pi t$ span $W_m\otimes\Psi$, so by minimality all $|T|$ are nonzero and non-parallel.
- (b): contraction with a computational stabilizer bra; $\langle0^{C\setminus I}|W_m=W_I$. The nonzero $R_It$ span $W_I\otimes\Psi$.
- (c): $\pi_C(\mathrm{supp}\,t)\cap\mathbb F_2^I$ is a flat inside the odd strings of $I$ and contains their affine hull. For the expectation, use the union bound and $\sum_t(m-n_t)\le m(|T|-\chi(\Psi))$ (S38251(a), valid for any spanning set).
- (d): by (b), $\chi(W_m^{\otimes(j+1)})\ge\chi(W_l\otimes W_m^{\otimes j})$ for $m\ge l$.

Meaning.
- At a stall ($|T|<(1+\delta)\chi(\Psi)$) the same terms, restricted, give stalls for every $W_l$, $2\le l\le m$, with the same excess $|T|-\chi(\Psi)$.
- At $j=1$ the hypothesis of (d) with $l=3$ is equivalent, for some $\delta>0$ and large $m$, to $\lambda(3)>\frac12$ ([[S0350]]; open, [[S0368]]; predicted by [[S0339]]).
- An argument whose maps factor through the weight-$\le l$ part of the new block proves its bound for the relaxed rank $\rho_l$ of [[S38646]], and $\rho_l(m;\Psi)\ge\chi(W_l\otimes\Psi)$. So such arguments prove something *implied by* the hypothesis of (d), not something stronger.
- The claim of S38641's Description that "arguments using boundedly many units at once prove growth under a fixed W block" is false. Theorem S (S38252) uses 3-unit maps and works only for large $m$.

## Evidence

`attacks/round59-bk-star/08-referee-02.md` §1.2 (corrections); `attacks/round59-bk-star/02-entangled-regime.md` §1.2 (Lemma 2).

## History

- 2026-11-23 created in round 59 by referee 08 of line 02; supersedes S38641 (Statement (d) unproved for $m_0<l$).
- 2026-11-23 adopted into the ledger from round 59 (`attacks/round59-bk-star/`); proved; no independent referee yet.
- 2026-12-02 agent B (pull request 57): fresh-context referee (`attacks/auto-S38850-referee-wtower-stall/referees.md#01-referee-s38850`), given the Statement, both proof files and the cards used: Correct. Each clause re-derived; in (b) the bound $l'\le m$ is not needed for monotonicity; in (c) the expectation bound uses the slice count of [[S38251]](a), which holds for every spanning set and every $m$ (S38251 added to `uses`); (d) matches TG$'$ of [[S38190]] with $m_0'=\max(m_0,l)$. Notes are cosmetic ($I$ used for both a subset and the identity). Status set to refereed.
