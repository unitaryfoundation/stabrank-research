---
id: S3831
aliases: [S3831]
kind: proposition
title: Stratified overlap bound plus an off-layer Hilbert term gives a low-piece and rank lower bound
status: refereed
priority: normal
date: 2026-10-30
round: attacks/round35-repair
uses: [S0047, S2240, S2342, S2880, S3829]
assumes: []
concludes: []
related: [S2726, S2345, S2346, S3743]
proofs: [attacks/round35-repair/W2-C-note.md#s3831]
referees: [attacks/round37-referee/referee-R06.md]
superseded_by:
tags: [dicke, high-deep-locus, overlap, slicing, successor]
lean:
statement_sha: d1316c26da0a2976
---

## Statement

Let $n\ge k\ge2$, $N=\binom nk$, $a_N=\lceil\log_2N\rceil$, $T_*=a_N-1+\lceil5k/2\rceil$, $D_k(T)=\binom T{\le k}$. Let $\mathbf 1_{\Lambda_k}=\sum_{l=1}^Mc_l\tau_l\mathbf 1_{A_l}$ be an exact stabilizer decomposition with $c_l\in\mathbb Q(i)$, and take $e_{\mathrm{sh}}=0$ and $L$, $U_{\le T_*}$, $H_{\mathrm{deep}}$ as in [[S2240]]. Put $E:=\mathrm{Ov}_3(H_{\mathrm{deep}})\setminus U_{\le T_*}$, $Y:=E\cap\Lambda_k$, $E_{\mathrm{off}}:=E\setminus\Lambda_k$, and let $\rho$ be the right-hand side of [[S3829]] at $\mu=t=3$ for this $Y$, restricted to the $T$ with $A_T\cap Y\ne\emptyset$. Let $h$ be the Hilbert function of [[S0047]]. If
$$\rho+h_{E_{\mathrm{off}}}(k)\ \le\ (1-\delta)\binom nk$$
for some $\delta\in(0,1]$, then $|L|\ge\delta\binom nk/D_k(T_*)$. In particular, if $M=\chi(D^n_k)$, then
$$\chi(D^n_k)\ \ge\ \frac{\delta\binom nk}{D_k(T_*)}=\Omega_{k,\delta}\big((n/\log n)^k\big).$$

## Description

Corrected form of clause 3 of the deprecated [[S2726]]. Three changes.
1. The hypothesis is at a stated decomposition, and the rank bound needs that decomposition to attain the rank. The root named no decomposition. Read literally, the decomposition into points has $H_{\mathrm{deep}}=\emptyset$, right side $0$, $\delta=1$, and would give an open statement with no hypothesis (`attacks/round35-repair/referee-R06.md`).
2. The term $h_{E_{\mathrm{off}}}(k)$ is new. The slicing inequality holds with the Hilbert function of $E$, including off-layer points, and in-layer counts do not bound it (the gap of [[S3104]]; `attacks/round35-repair/referee-R11.md`, conditions on S3000). This goes beyond the repair R06 proposed, which read $h$ as a layer count from the sealed [[S2345]]. When $E\subseteq\Lambda_k$ the term vanishes.
3. $D_k$ is the Hilbert count $\binom T{\le k}$ of [[S0047]], so the power of $\log n$ is $k$ (as in [[S3100]]), not $\lfloor k/2\rfloor$. The root's slice constant is not supported by closure.

The input is refereed [[S2880]](3), which holds at $k\ge2$ and $n\ge k$, so the range $k\ge3$, $n>2k$ of [[S2345]] is not needed. Compare the capped form [[S3743]].

## Evidence

Proof: `attacks/round35-repair/W2-C-note.md`, section S3831.

## History

- 2026-10-30 created in round 35 by agent W2-C as successor of S2726, clause 3.
- 2026-10-30 attacks/round35-repair/W3-E-report.md: the one citation is the arithmetic $D_k(T_*)=O_k((\log n)^k)$; edge dropped.
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R06.md`): Correct. S2880(3) at $e_{\mathrm{sh}}=0$ with cover $E$, subadditivity of $h$, $h_Y(k)\le\lvert Y\rvert$, S3829 at $\mu=t=3$. Threshold and $D_k$ match S2880 and S0041. |
