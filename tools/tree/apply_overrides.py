"""Ужывае tools/tree/overrides.json да static/data/tree.json (замена апошняга радка-месца)."""
import json,re,os
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
o=json.load(open(os.path.join(R,'tools/tree/overrides.json')))
p=os.path.join(R,'static/data/tree.json'); d=json.load(open(p))
for x in d['people']:
    v=o.get(str(x['id']))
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
