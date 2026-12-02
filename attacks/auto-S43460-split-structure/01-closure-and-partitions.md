# 01 Closure lemma and partition angles

Agent C, run 24, 2026-12-02.

Notation. $\phi_1,\dots,\phi_k$ are unit stabilizer states on $n$ qubits, $\Phi=[\phi_1\cdots\phi_k]$,
$G=\Phi^*\Phi$ their Gram matrix, $V=\mathrm{span}\{\phi_i\}$. For $I\subseteq[k]$, $V_I$ is the span of
$\phi_i$, $i\in I$, and $z_I$ is the restriction of $z\in\mathbb C^k$ to $I$. $c(A,B)$ is the
Friedrichs cosine of the card. Call the list *closed* if every stabilizer state lying in $V$ is a
scalar multiple of some $\phi_i$.

## Lemma 1 (dimension slack)

Let $s=2\lceil k/2\rceil-\dim V\ge0$. If $V\subseteq A+B$ with $A,B$ each spanned by at most
$\lceil k/2\rceil$ vectors, then $\dim(A\cap B)+(\dim(A+B)-\dim V)\le s$.

*Proof.* $\dim A+\dim B=\dim(A+B)+\dim(A\cap B)$ and $\dim A+\dim B\le2\lceil k/2\rceil=\dim V+s$. $\square$

**Corollary 1 (closed lists).** Let $k$ be even, the list independent and closed. Then case (b) of
S43460 holds for $V$ with loss $L$ if and only if there is $I\subseteq[k]$ with $|I|=k/2$ and
$1/(1-c(V_I,V_{I^c}))\le L$.

*Proof.* Here $s=0$, so $A\cap B=0$ and $A+B=V$; in particular $A,B\subseteq V$ and
$\dim A=\dim B=k/2$. So $A$ is spanned by exactly $k/2$ independent stabilizer states, each lying in
$V$, hence each a multiple of a list element; the same holds for $B$. Two of these $k$ list elements
coincide only if $A\cap B\ne0$ or a spanning set is dependent, so they are $k$ distinct elements,
that is, all of them, split as $I\sqcup I^c$ with $A=V_I$, $B=V_{I^c}$. The converse is immediate. $\square$

So on closed lists the freedom in choosing $A$ and $B$ is only the choice of a balanced partition.

## Lemma 2 (angle of a partition)

For subspaces with $A\cap B=0$, not both zero,
$$1-c(A,B)=\min_{a\in A,\,b\in B,\,(a,b)\ne0}\frac{\|a+b\|^2}{\|a\|^2+\|b\|^2}.$$

*Proof.* Here $P_{A\cap B}=0$ and $c=\max|\langle a,b\rangle|$ over unit $a\in A$, $b\in B$.
Then $\|a+b\|^2\ge\|a\|^2+\|b\|^2-2c\|a\|\|b\|\ge(1-c)(\|a\|^2+\|b\|^2)$. Equality: take unit
maximisers and rotate the phase of $b$ so that $\langle a,b\rangle=-c$; the ratio is $(2-2c)/2$. $\square$

## Lemma 3 (a near-null vector crossing every cut)

Let $\lambda_1\le\lambda_2\le\dots$ be the eigenvalues of $G$, $z$ a unit eigenvector for $\lambda_1$,
and $\mu=\lambda_2$. For every $I$ with $V_I\cap V_{I^c}=0$,
$$1-c(V_I,V_{I^c})\ \le\ \frac{\lambda_1}{2\mu\,\|z_I\|^2\,\|z_{I^c}\|^2}.$$

*Proof.* Put $a=\Phi_Iz_I$, $b=\Phi_{I^c}z_{I^c}$, so $a+b=\Phi z$ and $\|a+b\|^2=\lambda_1$. For $x$
supported on $I$, expanding in eigenvectors, $\|\Phi x\|^2\ge\mu(\|x\|^2-|\langle z,x\rangle|^2)$, and
$|\langle z,x\rangle|^2=|\langle z_I,x\rangle|^2\le\|z_I\|^2\|x\|^2$. With $x=z_I$ this gives
$\|a\|^2\ge\mu\|z_I\|^2(1-\|z_I\|^2)=\mu\|z_I\|^2\|z_{I^c}\|^2$, and likewise for $b$. Lemma 2. $\square$

**Corollary 2.** Let $k$ be even and the list independent and closed. Suppose every $I$ with
$|I|=k/2$ has $\theta\le\|z_I\|^2\le1-\theta$. Then every instance of case (b) for $V$ has loss
$1/(1-c)\ge2\mu\theta(1-\theta)/\lambda_1$. In particular, if $\lambda_1\le2^{-k^{1/2}}$ while
$\mu\theta(1-\theta)\ge k^{-O(1)}$, case (b) fails at every $\gamma<\frac12$, and SPLIT for such
$V$ is case (a), $\tau_{\rm stab}(V)\le2^{Ck^\gamma}$, alone.

## What this says

- The card's remark that $A$, $B$ "must be chosen freely" is right only for lists that are
  dependent, of odd length, or not closed. For independent closed lists of even length, (b) is a
  partition split, and a spread near-null vector of the Gram matrix rules it out.
- By S40887, $\tau_{\rm stab}(V)\ge\xi(v)/\|v\|^2$ for $v\in V$, so (a) fails on $V$ only if
  $\tau_{\rm stab}$ exceeds the extent of every vector of $V$ by $2^{k^{1/2}}$, or EXT fails.

Next: is there a closed independent list with a spread near-null vector at
$\lambda_1\le2^{-k^{1/2}}$ and $\mu\ge k^{-O(1)}$? If none exists, (b) via partitions suffices on
closed lists; if one exists, decide (a) on it.
