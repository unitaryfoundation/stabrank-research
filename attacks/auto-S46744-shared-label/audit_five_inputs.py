"""Independent feasibility check for the integer system in FIVE-INPUTS.md.

Uses OR-Tools CP-SAT. There are 32 rank variables and 80 evaluation
variables, with auxiliary integers to impose the projection lemma.
"""

from functools import cache
from itertools import combinations_with_replacement
from ortools.sat.python import cp_model


@cache
def indices(count, budget):
    return [r for r in combinations_with_replacement(range(1, 9), count)
            if sum(r) <= budget]


def singleton(p, q, c=8):
    if p < 2:
        return False
    if p >= 8 or q >= 2*c:
        return True
    return p >= 4 and q >= c and (p-4)*(q-c) >= 4*c-16


@cache
def limit(e, p, q, a, x):
    """Compute the largest admissible bound. A negative value rejects the row."""
    if e == 0 and a != p:
        return -1
    best = -1
    for row in indices(p-a, a-(x-a)):
        for top in indices(e, 8):
            for h in range(1, 9):
                d = 8-sum(t for t in top if t <= h)
                proj = p-sum(t+1 for t in row if t <= h)
                if d and not singleton(proj, q, d):
                    break
            else:
                best = max(best, p-sum(t+1 for t in row if e*t < 8))
    return best


def table():
    cases = []
    for p in range(3, 9):
        for q in range(5, 17):
            if not singleton(p, q):
                continue
            for e in range(9):
                for a in range((p+1)//2, p+1):
                    group = {}
                    for x in range(a, 3*a-p+1):
                        bound = limit(e, p, q, a, x)
                        if bound >= 0:
                            group.setdefault(bound, []).append(x)
                    for bound, xx in group.items():
                        if len(xx) != max(xx)-min(xx)+1:
                            raise ArithmeticError("gap in a projection table interval")
                        cases.append((e, p, q, a, min(xx), max(xx), bound))
    return cases


def main():
    model = cp_model.CpModel()
    universe = 31
    sites = [1 << j for j in range(5)]
    ranks = [model.new_int_var(1, 31, f"r{s}") for s in range(32)]
    model.add(ranks[0] == 4)
    model.add(ranks[31] == 8)
    model.add(sum(ranks) <= 242)
    for s in range(32):
        if s.bit_count() == 2:
            model.add(ranks[s] + ranks[31-s] >= 11)

    def var():
        return model.new_int_var(0, 32, "")

    cases = table()
    print("Projection table rows", len(cases), flush=True)
    types = [(p, q, a, c) for p in range(3, 9) for q in range(5, 17)
             if singleton(p, q) for a in range(3, 5) for c in range(5, 9)
             if a == 4 or c == 8]
    for j, i in enumerate(sites):
        rest = universe-i
        # Use the complete cube of mixed ranks, with no pair ordering.
        # k and d are the nullity and the codimension at the evaluation.
        evaluation = {s: var() for s in range(32) if not s & i}
        k = {s: ranks[s+i]-a for s, a in evaluation.items()}
        d = {s: ranks[s]-a for s, a in evaluation.items()}
        model.add_allowed_assignments([ranks[i], ranks[rest],
                                       evaluation[0], evaluation[rest]], types)
        if j:
            prev = sites[j-1]
            model.add(32*ranks[prev]+ranks[31-prev] <= 32*ranks[i]+ranks[rest])
        for s, a in evaluation.items():
            model.add(k[s] >= 0)
            model.add(d[s] >= 0)
            model.add(k[s]+d[s] <= a)
            for h in sites:
                if h != i and not s & h:
                    model.add(k[s+h] <= 2*k[s])
                    model.add(d[s] <= 2*d[s+h])
        e = var()
        model.add(e == d[rest])
        caps = []
        for h in sites:
            if h == i:
                continue
            lo, hi, cap = var(), var(), var()
            model.add_allowed_assignments([e, ranks[h], ranks[31-h], evaluation[h],
                                           lo, hi, cap], cases)
            model.add(ranks[i+h] >= lo)
            model.add(ranks[i+h] <= hi)
            caps.append(cap)
        model.add(sum(caps) >= 12)
        for cuts, deficit, b, minimum in [(k, k[rest], 4, 12),
                                          ({s: d[rest-s] for s in d}, d[0], 8, 20)]:
            active = model.new_bool_var("")
            model.add(deficit >= 1).only_enforce_if(active)
            model.add(deficit == 0).only_enforce_if(~active)
            for s in cuts:
                model.add(cuts[s] >= max(1, b >> s.bit_count())).only_enforce_if(active)
            model.add(sum(cuts[h] for h in sites if h != i) >= minimum).only_enforce_if(active)
    solver = cp_model.CpSolver()
    solver.parameters.num_search_workers = 1
    result = solver.solve(model)
    print("Rank total at most 242", solver.status_name(result))
    if result != cp_model.INFEASIBLE:
        if result in (cp_model.OPTIMAL, cp_model.FEASIBLE):
            print([solver.value(r) for r in ranks])
        raise RuntimeError("could not rule out a smaller sum")


if __name__ == "__main__":
    main()
