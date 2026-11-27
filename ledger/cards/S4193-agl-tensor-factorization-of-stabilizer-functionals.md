---
id: S4193
aliases: [S4193]
kind: theorem
title: AGL_k(F_2) x mu_4 tensor normal form of full-support stabilizer functionals and factored-contraction descent
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round36-referee
uses: [S0001, S1320, S1680, S1681, S1684]
assumes: []
concludes: []
related: [S2181, S1322, S1546, S2180, S2182, S2183]
proofs: [attacks/round30-structure/26-general-lossless-lifts.md, attacks/round36-referee/referee-N41.md, attacks/round36-referee/Y3-note.md#n2]
referees: [attacks/round37-referee/referee-R33.md]
superseded_by:
tags: [lossless-lift, ancilla-contraction, functional-classification, subspace-quotient, tensor-factorization, round36]
lean:
statement_sha: 389fc4b59d9a7f5f
---

## Statement

Let $\varphi\in\mu_4^{2^k}$ be a full-support $k$-ancilla stabilizer state ([[S1681]]). Write $\varphi(y)=\lambda i^{\ell(y)}(-1)^{q(y)}$ with $\lambda\in\mu_4$, $\ell:\mathbb F_2^k\to\mathbb F_2$ linear (viewed with values in $\{0,1\}$), and $q:\mathbb F_2^k\to\mathbb F_2$ quadratic with $q(0)=0$ and polarization $\Omega(u,v)=q(u+v)+q(u)+q(v)$.

1. **Normal form.** There are an invertible affine map $A\in\mathrm{AGL}_k(\mathbb F_2)$ (CNOT and $X$ gates on the ancillas, which permute $\{0,1\}^{2^{n+k}}$) and $\lambda'\in\mu_4$ such that
$$\varphi\circ A=\lambda'\cdot\varphi_{\rm core}\otimes\varphi_{\rm CZ}^{\otimes r}\otimes(1,-1)^{\otimes\epsilon}\otimes(1,1)^{\otimes s},$$
where $\varphi_{\rm CZ}=(1,1,1,-1)$, $\epsilon\in\{0,1\}$, $r,s\ge0$, and $\varphi_{\rm core}$ has size $k_0\in\{0,1,2\}$:
   - $k_0=0$: $\varphi_{\rm core}=1$, when $\ell=0$;
   - $k_0=1$: $\varphi_{\rm core}=(1,\pm i)$, when $\ell\ne0$ and $\mathrm{rad}(\Omega)\not\subseteq\ker\ell$;
   - $k_0=2$: $\varphi_{\rm core}=(1,1,i,-i)$, when $\ell\ne0$ and $\mathrm{rad}(\Omega)\subseteq\ker\ell$.

   At $k=2$ the partitions $k_0+2r+\epsilon+s=2$ give the six $\mathrm{AGL}_2(\mathbb F_2)\times\mu_4$ classes of [[S1681]]. For every odd $k\ge1$ there is $A\in\mathrm{GL}_k(\mathbb F_2)$ with $\varphi\circ A=\varphi_{k-1}\otimes\varphi_1$, $\varphi_1\in\{(1,1),(1,-1),(1,\pm i)\}$.
2. **Factored-contraction descent.** Suppose $\varphi=\varphi_j\otimes\varphi_{k-j}$ ($1\le j<k$) and $\tilde t\in\{0,1\}^{2^{n+k}}$ is a $k$-ancilla $0/1$ lift of $c\in\mathbb Z[i]^{2^n}$ through $\varphi$. Put $t^{(j)}(x,u):=\sum_{w\in\mathbb F_2^{k-j}}\varphi_{k-j}(w)\tilde t(x,u,w)$ on $\mathbb F_2^n\times\mathbb F_2^j$. Then:
   - the entries of $t^{(j)}$ lie in $\{\sum_w\varphi_{k-j}(w)\beta_w:\beta\in\{0,1\}^{2^{k-j}}\}$, $\Phi_{\varphi_j}t^{(j)}=c$, and $\chi(c)\le\chi(t^{(j)})\le\chi(\tilde t)$;
   - if $\tilde t$ is a lift of $c$ in $V$ ([[S1680]]) with slices $b_z=\Phi_{\varphi_z}\tilde t$, then $t^{(j)}$ is a lift of $c$ in $V$ through $\varphi_j$, whose $2^j$ slices are $\Phi_{(\varphi_j)_u}t^{(j)}=b_{(u,0)}$, $u\in\mathbb F_2^j$;
   - viewing $\tilde t$ on $\mathbb F_2^{n+j}\times\mathbb F_2^{k-j}$, it is a $(k-j)$-ancilla $0/1$ lift of $t^{(j)}$ through $\varphi_{k-j}$.

## Description

Successor of [[S2181]], refuted by referee N41, whose counterexample is $\varphi=(1,-1,-1,-1)$. It is fixed by $\mathrm{GL}_2(\mathbb F_2)$ and is not in the sealed list: the elliptic form cannot be reduced by linear maps, and subcase 2b of route 26 has the same defect when $q(e_1)=1$. Changes:

- $A$ is affine and the unit $\lambda$ may change. Translation by $c$ adds $\Omega(\cdot,c)+\ell(c)\ell$ to $q$, which removes the elliptic blocks.
- "Irreducible" is dropped: $(1,1,i,-i)$ is $\mathrm{GL}_2$-equivalent to $(1,i)\otimes(1,-i)$.
- "Lifts in $V$" is dropped from the parenthetical on $A$: only what is proved is kept.
- In clause 2 the factor $2^{k-j}$ is removed. It belongs to route 26's normalisation $b_z=2^{-k}\sum\dots$, not to [[S1680]]'s $b_z=\Phi_{\varphi_z}\tilde t$; at $u=0$ the sealed factor would give $2^{k-j}c\ne c$.
- The normal form $i^\ell(-1)^q$ comes from [[S0001]], not from [[S0144]], which is the even-cancellation lemma.

The odd-$k$ sentence needs only $\mathrm{GL}_k$ and stands as sealed. Proof of clause 1: `attacks/round36-referee/Y3-note.md`, N2. Clause 2: [[S1320]](1) and $\Phi_\varphi=\Phi_{\varphi_j}\circ\Phi_{\varphi_{k-j}}$; the slice identity is direct, as in [[S1684]](1).

## Evidence

- `attacks/round30-structure/26-general-lossless-lifts.md`, Theorems 2.1, 2.2.
- `attacks/round36-referee/referee-N41.md`, S2181.
- `attacks/round36-referee/Y3-note.md`, N2.

## History

- 2026-10-30 created in round 36 by agent Y3 as the successor of S2181.
- 2026-10-30 Created by Y3 as the successor of S2181. attacks/round36-referee/Y3-report.md.
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R33.md`): Correct. Translation law (T) and all three core cases re-derived; six classes confirmed by an orbit count of the 32 phases. Odd-$k$ split, contraction law and slice identity check directly. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
