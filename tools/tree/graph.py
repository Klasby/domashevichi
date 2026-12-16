import json,collections
cards=json.load(open('cards_f.json')); fam=json.load(open('new/fam2.json'))
C={c['id']:c for c in cards}
par=collections.defaultdict(set); sp=collections.defaultdict(set)
for f in fam:
    P={i for i,s in f['members'] if s=='bot'}; S={i for i,s in f['members'] if s in('left','right')}; K={i for i,s in f['members'] if s=='top'}
    K-=P
    if len(P)>1:
        ps=sorted(P,key=lambda i:C[i]['hy']); xs=[C[i]['hx'] for i in ps]
        if max(xs)-min(xs)<40: P={ps[0],ps[-1]}
    if P:
        for k in K: par[k]|=P
    elif S and K:
        for k in K: par[k]|=S
        if len(S)==2: a,b=S; sp[a].add(b); sp[b].add(a)
    elif len(S)==2:
        a,b=S; sp[a].add(b); sp[b].add(a)
for a in cards:
    for b in cards:
        if a is b: continue
        if abs((a['hy']+a['hh'])-b['hy'])<=10 and min(a['hx']+a['hw'],b['hx']+b['hw'])-max(a['hx'],b['hx'])>min(a['hw'],b['hw'])*0.5:
            sp[a['id']].add(b['id']); sp[b['id']].add(a['id'])
for k in list(par):
    if len(par[k])==1:
        p=next(iter(par[k]))
        if len(sp[p])==1: par[k]|=sp[p]
def nm(i): return ' '.join(C[i]['lines'][:3])
print('with parents',len(par),'with spouse',len(sp))
print('parents>2',[ (nm(k),[nm(p) for p in v]) for k,v in par.items() if len(v)>2][:5])
for k,v in par.items():
    if v=={311,345} or 311 in v: print('child of 311:',k,nm(k),C[k]['rel'])
def anc(i,d=0):
    print('  '*d+nm(i),'|',C[i]['rel'])
    for p in sorted(par.get(i,[])): anc(p,d+1)
import sys; sys.setrecursionlimit(50)
try: anc(311)
except RecursionError: print('CYCLE')
json.dump({'par':{k:sorted(v) for k,v in par.items()},'sp':{k:sorted(v) for k,v in sp.items()}},open('graph.json','w'))
