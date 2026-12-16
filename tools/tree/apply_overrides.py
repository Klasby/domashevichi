"""Ужывае tools/tree/overrides.json да static/data/tree.json (замена апошняга радка-месца)."""
import json,re,os
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
o=json.load(open(os.path.join(R,'tools/tree/overrides.json')))
p=os.path.join(R,'tools/tree/data/tree.json'); d=json.load(open(p))
P={x['id']:x for x in d['people']}
for k,v in o.items():
    if k.startswith('_') or 'parents' not in v: continue
    x=P.get(int(k))
    if not x: continue
    for q in x['parents']:
        if q in P and x['id'] in P[q]['children']: P[q]['children'].remove(x['id'])
    x['parents']=v['parents']
for x in d['people']:
    v=o.get(str(x['id']))
    if v and 'parents' in v and len(v)<=2 and 'place' not in v and 'add' not in v: continue
    if not v: continue
    L=x['lines']
    if 'add' in v:
        if v['add'] not in L: L.append(v['add'])
        if v.get('place_add') and v['place_add'] not in L: L.append(v['place_add'])
        x['confirmed']=1; continue
    if v.get('place',1) is None:
        if L and not __import__('re').search(r'\d',L[-1]) and len(L)>3: L.pop()
        continue
    if L and re.search(r'\d',L[-1]) is None and len(L)>3: L[-1]=v['place']
    else: L.append(v['place'])
    x['confirmed']=1
json.dump(d,open(p,'w'),ensure_ascii=False)
