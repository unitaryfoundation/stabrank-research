---
id: S3606
aliases: [S3606]
kind: definition
title: substitution of order j for the six-ray line and its cost c (Bevins recursion, abstract form)
status: stated
priority: normal
created: 2026-10-27
date: 2026-10-27
round: attacks/round33-xenon
uses: [S3600]
assumes: []
concludes: []
related: [S3612]
proofs: []
referees: []
superseded_by:
tags: [definition, word-dictionary, substitution, round33, xenon]
statement_sha: 9ca87051efbf6018
---

## Statement

For the six-ray line (S3600) with $u=|0\rangle+\omega|1\rangle$, a *substitution of order* $j\ge2$ is a linear map $\Phi:\mathbb C^2\to(\mathbb C^2)^{\otimes j}$ with $\Phi(u)=u^{\otimes j}$. The *word rank* of a vector $w\in(\mathbb C^2)^{\otimes j}$ is the least number of product stabilizer states (words) whose span contains $w$; the *cost* of $\Phi$ is $c(\Phi)=\max_{d\in L}\mathrm{wordrank}(\Phi(d))$ over the six letters $d$. Since $\Phi$ is determined by $\Phi(|0\rangle)$ and $\Phi(|1\rangle)$ subject to $\Phi(|0\rangle)+\omega\Phi(|1\rangle)=u^{\otimes j}$, a substitution is a choice of $x=\Phi(|0\rangle)$ with $y=\Phi(|1\rangle)=(u^{\otimes j}-x)/\omega$, and its six images are $x$, $y$, $x\pm y$, $x\pm iy$.

## Description

The abstract form of Bevins's second trick for the face-centre state (S3612): there a linear $E$ on the two-dimensional dictionary with $E(v)=v^{\otimes5}$ and every letter image an 8-word combination gives $R_{k+4}\le8R_k$. Replacing one tensor factor of a word identity by its image multiplies the word count by at most the cost and adds $j-1$ qubits (S3607), so a substitution of order $j$ and cost $c$ certifies $\rho\le c^{1/(j-1)}$. Beating the QPG exponent $\log_2(3)/4$ through the six-ray line needs $c<3^{(j-1)/4}$.

## Evidence

attacks/round33-xenon/01-hword-dictionaries.md, Sections 1 and 5; attacks/round33-xenon/data/hword/README.md ("Substitutions").

## History

- 2026-10-27 created in round 33 (xenon).
