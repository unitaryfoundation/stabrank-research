"""Verify Section 33 without a search or a numerical optimizer."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from math import comb, gcd, lcm
from pathlib import Path
import json

import verify_balance as b
import verify_masks23 as mask
from verify_balance import G, R, SCALE, check, m, n, old, p, v, w

GOAL = 2609775000
PRICE = Q(140985247715595591140434445204940398438901,2211851313800000000)
UNIT = 1<<27
# An exact denominator for all the single-path charges.
R_CONTROLS = Q("1.31453608")
DEN = lcm(R.numerator,R_CONTROLS.numerator)*G


def left_action(recipe, tables, cutoff=R):
    if len(recipe)==1 and recipe[0][0]==-1:
        u,g,r,k,x,y = recipe[0]
        check((g,r,k)==(0,0,-1) and (x,y)!=b.Z,"whole direction")
        return (x,y),0,None
    # Record the change in the number of zeros as a function of the
    # current literal coefficient. A missing shift costs nothing.
    entries = {(h,g,r):(k,x,y) for h,g,r,k,x,y in recipe}
    check(len(entries)==len(recipe)>0,"one action per prefix")
    live = Counter({(0,0,0):1})
    fee = Q(0)
    count = defaultdict(Counter)
    for h in range(max(key[0] for key in entries)+1):
        check(h<25,"nonempty suffix")
        children = Counter()
        for key,mult in live.items():
            _,g,r = key
            if key not in entries:
                for dx,dy in ((0,0),(1,0),(1,1)):
                    children[h+1,g+dx,(r+dy)%4] += mult
                continue
            k,x,y = entries.pop(key)
            check(0<=k<len(tables) and (x,y)!=b.Z,"mask index and direction")
            if tables[k] is None:
                size,trims,copies,hist = 25-h,0,1,p.histogram(25-h,[0])
            else:
                size,trims,copies,hist = tables[k]
            check(size==25-h,"suffix length")
            fee += mult*copies*p.cost(size-trims,v.base.kind((x,y)),cutoff)
            for a,row in enumerate(hist):
                for z,reps in p.counts(g,r,a):
                    value = v.dot(z,(x,y))
                    if not value:
                        continue
                    for j,c in enumerate(row,1):
                        if c:
                            count[z][j*value] += c*mult*reps
                            count[z][0] -= c*mult*reps
        live = children
    check(not entries and (fee*DEN).denominator==1,"prefix coverage and price")
    check(all(-s[0]<=n[z] and sum(s.values())==0 for z,s in count.items()),
          "disjoint prefixes")
    return None,int(fee*DEN),count


def options(cutoff=R):
    templates,actions,indices,tests = json.loads(
        Path(__file__).with_name("cross.json").read_text())
    check(v.ints([templates,actions,indices,tests]),"integer input")
    tables = [p.template(*u) for u in templates]
    bank = [left_action(a,tables,cutoff) for a in actions]
    out = {}
    nc = nr = 0
    for j,cols in indices:
        check(1<=j<=730 and j not in out,"distinct product")
        obj = {}
        for x,y,ids in cols:
            t = x,y
            check(t in n and t not in obj and ids,"distinct column")
            obj[t] = []
            for k,u in ids:
                check(0<=k<len(bank) and u,"nonzero factor")
                obj[t].append((bank[k],u))
                nr += bank[k][0] is not None
            nc += 1
        out[j] = obj
    print(len(templates),"templates,",len(actions),"actions,",len(out),
          "products,",nc,"columns,",nr,"direction changes")
    return out,tests


def right_rules(j,left,children,recipes,jobs):
    # Earlier corrections on the right have prefix length zero for
    # these products. One mask family per nonreserved left label.
    out = {}
    for z,(_,row) in left.items():
        ref = (j,)+z
        if ref in children or ref not in jobs:
            continue
        recipe = recipes[jobs[ref]]
        check(len(recipe)==1 and recipe[0][:3]==[0,0,0],"right rules")
        _,_,_,k,x,y = recipe[0]
        d = gcd(*row.values())
        if next(row[t] for t in n if row[t])<0:
            d = -d
        check(UNIT%SCALE==0,"integer scaling")
        scale = (UNIT//SCALE)*d
        out[z] = k,(x*scale,y*scale)
    return out


def gains(j,cols,args,matrices,moves,templates,recipes,jobs):
    _,_,left,right,children,cut = args
    rules = right_rules(j,left,children,recipes,jobs)
    A,B = moves.get(j,({},{}))
    V = matrices.get(j,((0,)*4,(0,)*4))[1]
    results = {}
    for t,candidates in cols.items():
        current = b.shifted(right[t],b.apply(V,t),B.get(t,b.Z))
        raw = {}
        for z,(_,row) in left.items():
            raw[z] = UNIT*((0 if (j,)+z in children else row[t])
                           -v.dot(A.get(z,b.Z),t)-v.dot(B.get(t,b.Z),z))
        plans = []
        for (r,fee,counts),scale in candidates:
            if r is not None:
                x,y = r[0]*scale,r[1]*scale
                after = (UNIT*current[0]+x,UNIT*current[1]+y)
                fee = (w.norm(after,cut)-w.norm(current,cut))*(DEN//G)
                changes = {z:{u:n[z],0:-n[z]} for z in n if (u:=v.dot(z,(x,y)))}
            else:
                changes = {z:{scale*l:c for l,c in a.items()}
                           for z,a in counts.items()}
            # For a fixed right word the saving is a constant plus
            # one function of the hit count of each right template.
            base = -fee
            adjust = defaultdict(Counter)
            for z,count in changes.items():
                a = raw[z]
                if z not in rules:
                    base += DEN*count.get(a,0)
                    continue
                k,vec = rules[z]
                delta = v.dot(t,vec)
                size,masks = templates[k]
                if size==-1:
                    base += DEN*count.get(a-delta,0)
                    continue
                check(size==25,"right length")
                init = count.get(a,0)
                base += DEN*init
                for h in range(1,len(masks)+1):
                    val = count.get(a-h*delta,0)-init
                    if val:
                        adjust[k][h] += DEN*val
            plans.append((base,{k:d for k,d in adjust.items() if any(d.values())}))
        results[t] = plans
    return results


def joint_histogram(family,templates):
    # The low bits of a state are the masks still possible, the high
    # bits count the completed masks in each family. A mask shared by
    # several families adds one to every relevant digit.
    weight = Counter()
    for i,k in enumerate(family):
        masks = templates[k][1]
        check(len(masks)<128,"seven-bit count")
        for e in masks:
            weight[e] += 1<<(7*i)
    size = len(weight)
    rewards = [v<<size for v in weight.values()]
    live = {(1<<size)-1:1}
    for bit in range(25):
        touch = sum(1<<i for i,e in enumerate(weight) if e>>bit&1)
        done = sum(1<<i for i,e in enumerate(weight) if e.bit_length()==bit+1)
        out = {}
        add = {0:0}
        for state,val in live.items():
            hit = state & done
            if hit not in add:
                remaining,delta = hit,0
                while remaining:
                    u = remaining & -remaining
                    delta += rewards[u.bit_length()-1]
                    remaining -= u
                add[hit] = delta
            # Choose A, or choose a non-A position without its sign.
            a = (state & ~done)+add[hit]
            other = state & ~touch
            out[a] = out.get(a,0)+val
            out[other] = out.get(other,0)+(val<<26)
        live = out
    # Counts for h non-A positions occupy digit h in base 2^26.
    check(sum(live.values())==(1+(1<<26))**25,"all subsets")
    return {code>>size:val for code,val in live.items()}


def support(plans):
    return frozenset(k for _,change in plans for k in change)


def credits(tasks,templates,cutoff=R):
    need = defaultdict(list)
    for j,columns in tasks.items():
        keys = frozenset(k for plans in columns.values() for k in support(plans))
        need[keys].append(j)
    large = sorted((s for s in need if not any(s<t for t in need)),
                   key=lambda s:(len(s),sorted(s)))
    out = Counter()
    for i,fam in enumerate(large):
        family = sorted(fam)
        hist = joint_histogram(family,templates)
        same = [s for s in need if s<=fam]
        indices = [j for s in same for j in need.pop(s)]
        batch = defaultdict(list)
        for j in indices:
            for t,plans in tasks[j].items():
                h = 27-v.dot(t,t).bit_length()
                a,rem = divmod(n[t],comb(25,h))
                check(not rem,"sign count")
                batch[h,support(plans)].append((j,t,a,plans))
        for (h,keys),entries in batch.items():
            # Positions alone determine the right mask hits. All sign
            # patterns contributing to this label have the same price.
            offsets = {k:7*family.index(k) for k in sorted(keys)}
            dist = Counter()
            if not keys:
                dist[()] = comb(25,h)
            else:
                for code,val in hist.items():
                    freq = (val>>(26*h))&((1<<26)-1)
                    if freq:
                        dist[tuple((code>>s)&127 for s in offsets.values())] += freq
            check(sum(dist.values())==comb(25,h),"right histogram")
            for j,t,a,plans in entries:
                amount = 0
                example = Counter()
                for hits,freq in dist.items():
                    row = dict(zip(offsets,hits))
                    best = 0
                    for ix,(cost,functions) in enumerate(plans,1):
                        score = cost+sum(d[row[k]] for k,d in functions.items())
                        if score>best:
                            best,winner = score,ix
                    if j==178 and t==(-32,-32):
                        example[row[3],winner if best else 0,best//DEN] += freq
                    amount += freq*best
                if j==31 and t==(-64,0):
                    check(n[t]==17972236800 and amount*a==42299456532480000000*DEN,
                          "row 31 example")
                if j==178 and t==(-32,-32):
                    u,e = (48301952,16704001965) if cutoff==R else (48301629,16703988363)
                    check(a==8128 and example=={(0,2,u):2742339,
                          (1,1,e):510303,(2,3,u):16017,
                          (3,0,0):101},"row 178 example")
                    print("Row 178",dict(example))
                out[j] += amount*a
        if i%10==0:
            print("Count",i+1,"of",len(large),flush=True)
        del hist
    check(not need and out.keys()==tasks.keys(),"all changes counted")
    return {j:k//DEN for j,k in out.items()}


def deduct(data,values):
    table,old_prices,lower = data
    out = []
    for j,(i,k,a,c,s,refs) in enumerate(table,1):
        s += values.get(j,0)*G**2
        check(0<=a*c-s,"joint price")
        out.append((i,k,a,c,s,refs))
    # p.strengthen recomputes the self-product bounds after the deduction.
    return out,old_prices,lower


def build(cutoff=R, controls=None):
    check(cutoff in (R,R_CONTROLS),"certified cutoff")
    v.q = v.flag_test(feedback=True)
    check(G*v.q==131506699,"control price")
    roots,base = v.starting_point()
    cut,change = old.op.costs(roots,cutoff)
    rows = json.loads(Path(__file__).with_name("pairs730.json").read_text())[0]
    check(v.ints(rows) and len(rows)==730,"product rows")
    recipes,tables,jobs,_ = p.inputs()
    matrices,moves,_ = b.inputs()
    masks = json.loads(Path(__file__).with_name("prefix.json").read_text())[0]
    requests,groups = options(cutoff)
    tasks = {}
    selected = matrices.keys()|moves.keys()
    reserved = {tuple(k) for row in rows for k in row[:2]}
    prices,dist = {},{}
    done = set()

    def observe(k,residual):
        if k in jobs:
            track = k[0] in moves and k not in reserved
            shifts = {t:Counter({0:n[t]}) for t in n} if track else None
            prices[k] = p.recipe(recipes[jobs[k]],tables,residual,cutoff,shifts)
            if track:
                check(all(min(c.values())>=0 and sum(c.values())==n[t]
                          for t,c in shifts.items()),"complete shift histogram")
                dist[k] = shifts

    def reprice(j,*args):
        if controls is not None:
            controls(j,args,matrices,moves,requests)
        if j in requests:
            tasks[j] = gains(j,requests[j],args,matrices,moves,masks,recipes,jobs)
        if j not in selected:
            return 0
        done.add(j)
        value = b.reprice_row(j,*args,matrices,moves,dist)
        dist.clear()
        return value

    for z,(_,residual) in roots.items():
        observe((0,)+z,residual)
    data = w.products(rows,roots,cut,observe,reprice)
    check(done==selected and prices.keys()==jobs.keys(),"all corrections applied")
    check(tasks.keys()==requests.keys(),"rows")
    changes = credits(tasks,masks,cutoff)
    table,values,lower = p.strengthen(deduct(data,changes),prices)
    direct = {k[1:]:price for k,price in prices.items() if k[0]==0 and k not in values}
    extra = sum(m[z]*a for z,a in direct.items())
    expected = 6406766382033655 if cutoff==R else 6406756785267535
    check(len(direct)==30 and extra==expected,"separate prefix saving")
    used = set(direct)
    for x,y,masks in json.loads(Path(__file__).with_name("directions.json").read_text()):
        z = x,y
        check(z in roots and z not in used and (0,)+z not in values,"separate root")
        extra += old.saving(z,masks,roots[z][1],cutoff)
        used.add(z)
    return (table,values,lower),prices,base+change-extra,groups


def verify():
    data,prices,initial,groups = build()
    w.verify_tests(*data,groups,GOAL)
    mask.verify()
    total = initial-Q(GOAL*3**48,10**12)-mask.SAVING
    check(total==PRICE,"final exact price")
    rate = Q("0.394555395762")
    two = v.base.ln(Q(2))
    bound = v.base.ln(total/2**75)
    check(v.base.ln(R)[1]<rate*two[0],"lower branch")
    check((192*Q("0.394555395761")-75)*two[1]<bound[0]
          and bound[1]<(192*rate-75)*two[0],"logarithm")
    print("Budget",total)
    print("Exact T exponent below 0.394555395762")
    print("PASS")
    return data,prices


if __name__=="__main__":
    verify()
