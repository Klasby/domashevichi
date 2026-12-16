import json,re,collections
d=json.load(open('tree.json')); P={p['id']:p for p in d['people']}; root=d['root']
def lab(r):
    r=r.lower()
    if not r: return None
    if any(k in r for k in ['брат','сестра']): return 0
    if 'сын' in r or 'дочь' in r or 'племянн' in r: return -1
    if 'внук' in r or 'внучк' in r: return -2
    if 'отец' in r or 'мать' in r or 'дядя' in r or 'тётя' in r or 'тетя' in r: return 1
    if 'дед' in r or 'бабушка' in r: return 2+r.count('пра')
    return None
blood={}
RELW=re.compile(r'^(Сестра|Брат|Сын|Дочь|Двоюродн\S* \S+|Троюродн\S* \S+|Четвероюродн\S* \S+|Племянни\S+)$')
for p in d['people']:
    if not p['rel'] and p['lines'] and RELW.match(p['lines'][-1]): p['rel']=p['lines'].pop()
for p in d['people']:
    g=lab(p['rel'])
    if g is not None: blood[p['id']]=g
blood[root]=0
gen=dict(blood)
for _ in range(6):
    for p in d['people']:
        i=p['id']
        if i in gen: continue
        for s in p['spouses']:
            if s in gen: gen[i]=gen[s]; break
        else:
            for c in p['children']:
                if c in gen: gen[i]=gen[c]+1; break
            else:
                for q in p['parents']:
                    if q in gen: gen[i]=gen[q]-1; break
Y={c['id']:c['hy'] for c in json.load(open('cards_f.json'))}
for p in d['people']:
    if p['id'] not in gen:
        best=min(blood,key=lambda b:abs(Y[b]-Y[p['id']])); gen[p['id']]=blood[best]
# places vocabulary: lines right after a date line
places=set()
for p in d['people']:
    L=p['lines']
    for a,b in zip(L,L[1:]):
        if re.search(r'\d',a) and not re.search(r'\d',b): places.add(b)
remove=set(); young=set()
for p in d['people']:
    i=p['id']; g=gen.get(i)
    if i==root or g is None or g>0: continue
    if i not in blood: remove.add(i)      # муж/жонка ў маім пакаленьні і ніжэй
    else: young.add(i)
for i in young:
    p=P[i]; out=[]
    for l in p['lines']:
        if re.search(r'\d',l) or l in places: break
        out.append(l)
    p['lines']=out; p['rel']=''
d['people']=[p for p in d['people'] if p['id'] not in remove]
for p in d['people']:
    for k in ('spouses','parents','children'): p[k]=[x for x in p[k] if x not in remove]
json.dump(d,open('tree_pub.json','w'),ensure_ascii=False)
print('removed',len(remove),[ ' '.join(P[i]['lines'][:2]) for i in list(remove)[:8]],'names-only',len(young),'unknown gen',sum(1 for p in d['people'] if p['id'] not in gen))
for i in list(young)[:6]: print(P[i]['lines'])
