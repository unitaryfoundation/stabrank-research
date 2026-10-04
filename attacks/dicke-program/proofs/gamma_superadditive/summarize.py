import json, collections, sys
def key(x): return (-1 if x is None else x)
for cell in sys.argv[1:]:
    d=json.load(open(f'kills_{cell}.json'))
    rows=d['rows']; W=lambda f: sum(r['size'] for r in rows if f(r))
    tot=sum(r['size'] for r in rows); print('cell',cell,'orbits',len(rows),'decs',tot,'sec',d['seconds'])
    print(' typeA pred ok all:', all(r['typeA_pred_ok'] for r in rows))
    print(' has typeA L:', W(lambda r:r['has_typeA_L']), ' R:', W(lambda r:r['has_typeA_R']), ' either:', W(lambda r:r['has_typeA_L'] or r['has_typeA_R']), ' typeB:', W(lambda r:r['has_typeB']))
    wc=lambda f: sorted(collections.Counter(f(r) for r in rows for _ in range(r['size'])).items(), key=lambda kv: key(kv[0]) if not isinstance(kv[0],tuple) else kv[0])
    print(' min Jminus L (weighted):', wc(lambda r:r['min_Jminus_L']))
    print(' min Jminus R (weighted):', wc(lambda r:r['min_Jminus_R']))
    print(' best edges any (weighted):', wc(lambda r:r['best_edges_any']['edges']))
    print(' best edges by achieving (uL,uR,|S|):', wc(lambda r:(r['best_edges_any']['uL'],r['best_edges_any']['uR'],len(r['best_edges_any']['S']))))
    print(' best edges drop>=2 (weighted):', wc(lambda r:r['best_edges_drop2']))
    print(' best edges killed>=2 (weighted):', wc(lambda r:r['best_edges_killed2']))
    print(' (max_drop_L,max_drop_R):', wc(lambda r:(r['max_drop_L'],r['max_drop_R'])))
    print(' (max_killed_L,max_killed_R):', wc(lambda r:(r['max_killed_L'],r['max_killed_R'])))
    print(' layer ranks multiset (weighted):', wc(lambda r:tuple(sorted(r['layer_ranks']))))
    print(' max layer rank over all terms:', max(max(r['layer_ranks']) for r in rows))
    print(' utypes present (orbits):', sorted(collections.Counter(tuple(map(tuple,r['utypes'])) for r in rows).items()))
    ub=collections.defaultdict(collections.Counter)
    for r in rows:
        for k,v in r['utype_best_edges'].items(): ub[k][v]+=r['size']
    print(' utype -> best edges hist (weighted):', {k:sorted(v.items(), key=lambda kv:key(kv[0])) for k,v in ub.items()})
