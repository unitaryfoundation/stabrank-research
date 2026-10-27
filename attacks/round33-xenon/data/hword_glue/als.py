"""Projected alternating least squares over word supports.

State: an n x k array of letter indices (n words).  For a position j, with
the other positions fixed, the best continuous factors v_i in C^2 solve the
linear least-squares problem

    min || U_j - T V ||,   U_j = u^{(x)k} reshaped to 2^{k-1} x 2 (axis j last),
                           T = [tails t_i] (2^{k-1} x n),  V = [v_i] (n x 2).

Each v_i is then snapped to a ray (nearest in angle, with a softmax
temperature for exploration), which updates column j of the support.  A full
objective evaluation (least squares on the discrete words) decides acceptance
of the sweep's result; random restarts.
"""

from __future__ import annotations

import math
import random
from typing import Sequence

import numpy as np

import core

RAYN = core.RAYS / np.linalg.norm(core.RAYS, axis=0)  # 2 x 6 unit rays


def words_from_array(arr: np.ndarray) -> list[str]:
    return ["".join(core.LETTERS[x] for x in row) for row in arr]


def tails_matrix(arr: np.ndarray, j: int) -> np.ndarray:
    """2^{k-1} x n matrix of the words with position j deleted."""
    k = arr.shape[1]
    cols = []
    for row in arr:
        w = "".join(core.LETTERS[x] for idx, x in enumerate(row) if idx != j)
        cols.append(core.word_vector(w) if k > 1 else np.array([1.0 + 0j]))
    return np.stack(cols, axis=1)


def target_matrix(k: int, j: int) -> np.ndarray:
    """u^{(x)k} as a 2^{k-1} x 2 matrix with qubit j as the column index."""
    t = core.u_power(k).reshape([2] * k)
    t = np.moveaxis(t, j, -1)
    return t.reshape(-1, 2)


def objective(arr: np.ndarray, tgt: np.ndarray) -> float:
    A = core.words_matrix(words_from_array(arr))
    return core.residual_norm(A, tgt)


def snap(v: np.ndarray, rng: random.Random, temp: float) -> int:
    """Index of the ray closest in angle to v (softmax sampling at temp > 0)."""
    nv = np.linalg.norm(v)
    if nv < 1e-12:
        return rng.randrange(6)
    scores = np.abs(v.conj() @ RAYN) / nv  # cos of the angle, in [0, 1]
    if temp <= 0:
        return int(np.argmax(scores))
    p = np.exp((scores - scores.max()) / temp)
    p /= p.sum()
    r = rng.random()
    acc = 0.0
    for idx, pi in enumerate(p):
        acc += pi
        if r < acc:
            return idx
    return 5


def als_run(
    k: int,
    n: int,
    sweeps: int = 200,
    seed: int = 0,
    temp0: float = 0.08,
    temp1: float = 0.0,
    init: Sequence[str] | None = None,
    tol: float = 1e-8,
    max_mult: int | None = None,
) -> tuple[float, list[str]]:
    rng = random.Random(seed)
    tgt = core.u_power(k)
    if init is not None:
        arr = np.array([[core.LIDX[c] for c in w] for w in init], dtype=int)
        while arr.shape[0] > n:
            arr = np.delete(arr, rng.randrange(arr.shape[0]), axis=0)
        while arr.shape[0] < n:
            arr = np.vstack([arr, np.array([[rng.randrange(6) for _ in range(k)]])])
    else:
        arr = np.array([[rng.randrange(6) for _ in range(k)] for _ in range(n)], dtype=int)
    targets = [target_matrix(k, j) for j in range(k)]
    f = objective(arr, tgt)
    best_f, best = f, arr.copy()
    stale = 0
    for s in range(sweeps):
        if best_f < tol:
            break
        temp = temp0 * (1 - s / max(1, sweeps - 1)) + temp1 * s / max(1, sweeps - 1)
        order = list(range(k))
        rng.shuffle(order)
        for j in order:
            T = tails_matrix(arr, j)
            V, *_ = np.linalg.lstsq(T, targets[j], rcond=None)
            new = arr.copy()
            for i in range(n):
                new[i, j] = snap(V[i], rng, temp)
            if max_mult is not None:
                counts = np.bincount(new[:, j], minlength=6)
                if counts.max() > max_mult:
                    continue
            # reject sweeps that collapse two words onto the same word
            if len({tuple(r) for r in new}) < n:
                continue
            g = objective(new, tgt)
            if g <= f or rng.random() < math.exp(-(g - f) / max(temp, 1e-9) / np.linalg.norm(tgt)):
                arr, f = new, g
                if f < best_f - 1e-12:
                    best_f, best = f, arr.copy()
                    stale = 0
        stale += 1
        if stale > 25:
            # perturb: re-randomise one random word
            i = rng.randrange(n)
            arr[i] = [rng.randrange(6) for _ in range(k)]
            f = objective(arr, tgt)
            stale = 0
    return best_f, sorted(words_from_array(best))
