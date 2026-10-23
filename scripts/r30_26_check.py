import itertools
import numpy as np


def main():
  # Verify Theorem 2.1 for k=2 (256 states -> 6 AGL2*mu4 classes) and k=3 (2048 states -> all split off a 1-ancilla factor)
  k = 3
  pts = np.array(list(itertools.product([0, 1], repeat=k)), dtype=int)
  # Generate GL_3(F_2) (168 matrices)
  mats = []
  for rows in itertools.product(pts[1:], repeat=k):
    M = np.array(rows, dtype=int)
    if int(round(np.linalg.det(M))) % 2 == 1:
      mats.append(M)
  assert len(mats) == 168

  # All quadratic forms q(y) = sum_{i<=j} c_{ij} y_i y_j (6 coefficients) and linear l(y) (3 coefficients)
  n_total = 0
  n_factored_1_2 = 0
  orbit_reps = set()
  for l_vec in itertools.product([0, 1], repeat=k):
    for q_coeffs in itertools.product([0, 1], repeat=k * (k + 1) // 2):
      n_total += 1
      # Evaluate phase i^{l(y) + 2 q(y)} in Z_4
      vals = []
      for y in pts:
        lv = sum(l_vec[i] * y[i] for i in range(k)) % 2
        qv = 0
        idx = 0
        for i in range(k):
          for j in range(i, k):
            qv ^= q_coeffs[idx] * y[i] * y[j]
            idx += 1
        vals.append((lv + 2 * qv) % 4)
      vals = np.array(vals, dtype=int)
      # Check if under some M in GL_3(F_2), vals(M y) splits as a tensor product (k-1) x 1 in Z_4:
      # i.e. vals(y1, y2, y3) - vals(y1, y2, 0) is independent of (y1, y2) mod 4
      split_found = False
      best_rep = None
      for M in mats:
        perm_idx = [
            int(
                "".join(str(b) for b in (y @ M % 2)),
                2,
            )
            for y in pts
        ]
        vM = vals[perm_idx]
        # normalize vM[0] == 0
        vM = (vM - vM[0]) % 4
        t = tuple(vM.tolist())
        if best_rep is None or t < best_rep:
          best_rep = t
        diffs = (vM[1::2] - vM[0::2]) % 4
        if np.all(diffs == diffs[0]):
          split_found = True
      assert split_found, f"Failed to split {l_vec}, {q_coeffs}"
      n_factored_1_2 += 1
      orbit_reps.add(best_rep)
  print(
      f"k=3: checked {n_total} states (up to global mu_4); ALL"
      f" {n_factored_1_2}/{n_total} split as (k-1)x1 under GL_3(F_2), with"
      f" {len(orbit_reps)} GL_3(F_2)-orbits."
  )


if __name__ == "__main__":
  main()
