"""Private numerical candidate generation, followed by separate exact checking.

Example: python search.py --profile 5 2 --trials 100 --target 13
No floating residual is accepted as a mathematical certificate.
"""
import argparse
import json
import math
from pathlib import Path
import time
import sys
import numpy as np
from block_dictionary import dictionary, values_on_weights


def pursuit(A, D, rng, temperature=0.0, initial=()):
    chosen = list(initial)
    Q = np.linalg.qr(A[:, chosen])[0] if chosen else np.zeros((A.shape[0], 0), complex)
    for _ in range(A.shape[0] - len(chosen)):
        R = D - Q @ (Q.conj().T @ D)
        if np.linalg.norm(R) < 1e-8:
            break
        V = A - Q @ (Q.conj().T @ A)
        norm2 = np.sum(abs(V)**2, axis=0)
        score = np.sum(abs(V.conj().T @ R)**2, axis=1) / np.maximum(norm2, 1e-30)
        score[norm2 < 1e-12] = -np.inf
        if temperature:
            score += temperature * max(1e-12, float(np.max(score))) * rng.gumbel(size=len(score))
        j = int(np.argmax(score))
        chosen.append(j)
        q = V[:, j] / np.sqrt(norm2[j])
        Q = np.column_stack((Q, q))
    return chosen


def pursuit_fast(A, D, rng, temperature=0.0, initial=()):
    """The same greedy scores, maintained by rank-one projection updates.

    Floating arithmetic only selects a candidate. A separate exact verifier
    remains mandatory, as for the original pursuit implementation.
    """
    chosen = list(initial)
    Q = np.linalg.qr(A[:, chosen])[0] if chosen else np.zeros((A.shape[0], 0), complex)
    residual = D - Q @ (Q.conj().T @ D)
    projected = Q.conj().T @ A
    norms = np.sum(abs(A)**2, axis=0) - np.sum(abs(projected)**2, axis=0)
    cross = A.conj().T @ residual
    for _ in range(A.shape[0] - len(chosen)):
        if np.linalg.norm(residual) < 1e-8:
            break
        score = np.sum(abs(cross)**2, axis=1) / np.maximum(norms, 1e-30)
        score[norms < 1e-12] = -np.inf
        if temperature:
            score += temperature * max(1e-12, float(np.max(score))) * rng.gumbel(size=len(score))
        j = int(np.argmax(score))
        vector = A[:, j] - Q @ (Q.conj().T @ A[:, j])
        # Reorthogonalize to control accumulated cancellation in the scores.
        vector -= Q @ (Q.conj().T @ vector)
        norm = np.linalg.norm(vector)
        if norm < 1e-10:
            norms[j] = 0
            continue
        q = vector / norm
        h = q.conj() @ A
        c = q.conj() @ residual
        cross -= h.conj()[:, None] * c[None, :]
        norms -= abs(h)**2
        residual -= q[:, None] * c[None, :]
        chosen.append(j)
        norms[chosen] = 0
        Q = np.column_stack((Q, q))
    return chosen


def prune(A, D, chosen, rng):
    chosen = list(chosen)
    for j in rng.permutation(chosen):
        keep = [k for k in chosen if k != j]
        X = np.linalg.lstsq(A[:, keep], D, rcond=1e-11)[0]
        if np.linalg.norm(A[:, keep] @ X - D) < 1e-8:
            chosen = keep
    return chosen


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--profile', type=int, nargs='+', required=True)
    parser.add_argument('--trials', type=int, default=100)
    parser.add_argument('--target', type=int, required=True)
    parser.add_argument('--seed', type=int, default=0)
    parser.add_argument('--real', action='store_true')
    parser.add_argument('--initial', type=Path)
    parser.add_argument('--drop', type=int, default=4)
    parser.add_argument('--fast-pursuit', action='store_true')
    parser.add_argument('--progress-every', type=int, default=0)
    parser.add_argument('--output-tag', default='')
    args = parser.parse_args()
    if len(args.profile) > 2:
        sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'tile_pair_search'))
        if args.real:
            from tile_dictionary import dictionary as general_dictionary
        else:
            from complex_dictionary import dictionary as general_dictionary
        A,terms,rows = general_dictionary(args.profile)
        A = A.astype(complex)
    else:
        A, terms, rows = dictionary(args.profile)
    if args.real:
        keep = []
        for j in range(A.shape[1]):
            v = A[:, j]
            v = v / v[np.flatnonzero(v)[0]]
            if not np.any(v.imag):
                keep.append(j)
        A, terms = A[:, keep], [terms[j] for j in keep]
    n = sum(args.profile)
    D = np.array([[int(sum(w) == k) for k in range(n+1)] for w in rows], complex)
    print(json.dumps(dict(profile=args.profile, dictionary=A.shape[1], rows=len(rows))), flush=True)
    rng = np.random.default_rng(args.seed)
    best = A.shape[0]+1
    current = []
    if args.initial:
        term_ids = {json.dumps(t,sort_keys=True):j for j,t in enumerate(terms)}
        initial_terms = json.loads(args.initial.read_text())['terms']
        missing = [t for t in initial_terms if json.dumps(t,sort_keys=True) not in term_ids]
        ray_ids = {}
        if missing:
            def ray_key(v):
                w = v / v[np.flatnonzero(v)[0]]
                return tuple((int(z.real), int(z.imag)) for z in w)
            ray_ids = {ray_key(A[:,j]): j for j in range(A.shape[1])}
        for t in initial_terms:
            key = json.dumps(t,sort_keys=True)
            if key in term_ids:
                current.append(term_ids[key])
            else:
                current.append(ray_ids[ray_key(values_on_weights(args.profile,t,rows))])
        assert len(current) == len(set(current)), 'Initial rays must be distinct'
        best = len(current)
    start = time.monotonic()
    for trial in range(args.trials):
        # Different positive row weights alter the search geometry, never span.
        if trial % 3 == 0:
            weights = np.ones(len(rows))
        elif trial % 3 == 1:
            weights = np.sqrt([math.prod(math.comb(b,z) for b,z in zip(args.profile,w)) for w in rows])
        else:
            weights = np.exp(rng.normal(0, 0.6, len(rows)))
        Aw = A * weights[:, None]
        Dw = D * weights[:, None]
        initial = []
        if current:
            remove = set(map(int,rng.choice(current,min(args.drop,len(current)),replace=False)))
            initial = [j for j in current if j not in remove]
        method = pursuit_fast if args.fast_pursuit else pursuit
        chosen = method(Aw, Dw, rng, 0 if trial < 2 else 0.02 + 0.15*rng.random(),initial)
        chosen = prune(Aw, Dw, chosen, rng)
        if args.initial and (len(chosen) <= len(current) or
                             (len(chosen) <= best+1 and rng.random() < 0.05)):
            current = chosen
        if len(chosen) < best:
            best = len(chosen)
            obj = dict(n=n, profile=args.profile, terms=[terms[j] for j in chosen],
                       provenance=dict(method='numerical simultaneous pursuit; requires exact verification',
                                       trial=trial, seed=args.seed, dictionary_size=A.shape[1]))
            if args.initial:
                obj['provenance']['initial'] = str(args.initial)
                obj['provenance']['drop'] = args.drop
            suffix = '_real' if args.real else ''
            if args.output_tag:
                suffix += '_' + args.output_tag
            path = Path(__file__).parent / f'candidate_m{n}_r{best}{suffix}.json'
            path.write_text(json.dumps(obj, indent=2)+'\n')
            print(json.dumps(dict(trial=trial, terms=best, elapsed=time.monotonic()-start, candidate=str(path))), flush=True)
        if best <= args.target:
            break
        if args.progress_every and (trial + 1) % args.progress_every == 0:
            print(json.dumps(dict(progress_trials=trial+1, best_candidate_size=best,
                                  current_size=len(current), elapsed=time.monotonic()-start)), flush=True)
    print(json.dumps(dict(finished=True, trials=trial+1, seed=args.seed,
                          real_only=args.real, best_candidate_size=best,
                          target_reached=best <= args.target,
                          elapsed=time.monotonic()-start)), flush=True)


if __name__ == '__main__':
    main()
