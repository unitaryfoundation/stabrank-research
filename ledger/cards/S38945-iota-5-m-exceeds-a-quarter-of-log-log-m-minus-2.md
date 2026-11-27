---
id: S38945
aliases: [S38945]
kind: theorem
title: iota_5(m) > (1/4) log2 log2 m - 2; more generally any vector constant alpha on units and constant beta != alpha on 5-sets has stabilizer rank above (1/4) log2 log2 m - 2
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round59-bk-star
uses: [S0001, S0004, S38940, S38943, S38944]
assumes: []
concludes: []
related: [S38645, S38646, S38941, S38946, S38947]
proofs: [attacks/round59-bk-star/09-imitation-rank.md]
referees: [attacks/round59-bk-star/16-referee-09.md]
superseded_by:
tags: [W-state, imitation-rank, Ramsey, mod-4, weight, lower-bound]
lean:
statement_sha: 24955fe5ce2a3f52
---

## Statement

Let $\varphi\in\mathbb C^{2^m}$ satisfy $\langle e_a|\varphi\rangle=\alpha$ for every unit vector $e_a$ and $\langle 1_S|\varphi\rangle=\beta$ for every $S\subseteq[m]$ with $|S|=5$, where $\alpha\ne\beta$. Then $\chi(\varphi)>\frac14\log_2\log_2m-2$. In particular $\iota_r(m)\ge\iota_5(m)>\frac14\log_2\log_2m-2$ for every $r\ge5$.

## Description

Proof. Write $\varphi=\sum_{j\le k}c_js_j$ and take $I$ from S38943. Colour each edge $ab$ of $I$ by $(\beta^j_{ab})_{j\ \mathrm{live}}\in\mathbb F_2^k$. A zero-sum 5-clique $S\subseteq I$ would give $\varphi(1_S)=\varphi(e_a)$ for $a\in S$. So $|I|\le\mathrm{ZS}(k)$, and S38943 and S38944 give $\log_2m<8(k+1)12^k$, which fails for $k\le\frac14\log_2\log_2m-2$.

This quantifies referee 08's R4 (round 59: $\iota_5\to\infty$ via 5-uniform Ramsey, iterated-logarithm rate) to a doubly logarithmic rate. It reads only weights $1$ and $5$.

Subfamilies, same proof:
- terms whose supports all contain the odd coset: $m\le4^k\mathrm{ZS}(k)$, so $k\ge\log_2\log_2m-O(\log\log\log m)$;
- in addition all $\beta^j=0$: $m\le4^{k+1}$.

Consequences:
- Reading weights $\le5$ separates $W_m$ from all states of rank $\le k$ once $m\ge2^{2^{4k+8}}$.
- Weights $\le4$ never do, because of $f_4$ (rank 2).
- The true order of $\iota_5(m)$, between this bound and $\lceil m/2\rceil$, is Question S38947.

## Evidence

`attacks/round59-bk-star/09-imitation-rank.md` §1.4 Theorem 5 and Remarks.

## History

- 2026-11-23 created in round 59 by line 09.
- 2026-11-23 adopted into the ledger from round 59 (`attacks/round59-bk-star/`); refereed by attacks/round59-bk-star/16-referee-09.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
