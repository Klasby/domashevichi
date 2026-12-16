import json,re,collections
cards=json.load(open('cards_f.json')); g=json.load(open('graph.json')); fam=json.load(open('new/fam2.json'))
C={c['id']:c for c in cards}
par={int(k):set(v) for k,v in g['par'].items()}; sp={int(k):set(v) for k,v in g['sp'].items()}
flag=set()
# resolve ambiguous multi-parent families
for f in fam:
    P=[m[0] for m in f['members'] if m[1]=='bot']; K=[m[0] for m in f['members'] if m[1]=='top']
    if len(P)>=2:
        xs=[C[i]['hx'] for i in P]
        if max(xs)-min(xs)<40: continue
        if len(P)==2 and P[1] in sp.get(P[0],set()): continue
        for k in K:
            if k in P: continue
            best=min(P,key=lambda p:abs((C[p]['hx']+C[p]['hw']/2)-(C[k]['hx']+C[k]['hw']/2)))
            ps={best}
            if len(sp.get(best,set()))==1: ps|=sp[best]
            par[k]=ps; flag.add(k)
def cl(l):
    l=re.sub(r"^(?:[оo'`‘’.,]\s+|['`‘’])",'',l.strip()); l=re.sub(r'\s+[оo.,]$','',l); l=re.sub(r',$','',l)
    l=re.sub(r'^[\s_—=|«»\-.,]+','',l); l=re.sub(r'[\s_—=|«»]+$','',l)
    l=l.replace('Киелач','Кислач').replace('Матая','Матач').replace('Кирлюк','Кирдюк').replace('Каляла','Каляда').replace('Молчаль','Молчадь')
    if l.endswith(')') and '(' not in l and not re.search(r'\d',l): l='('+l
    if l.startswith('(') and ')' not in l and not re.search(r'\d|Около|После|До|Между|Предпол|\?',l): l=l+')'
    return l.strip()
people=[]
for c in cards:
    raw=[]
    for l in c['lines']:
        if raw and raw[-1].startswith('(') and ')' not in raw[-1] and not re.search(r'\d|Около|После|До|Между|Предпол',raw[-1]): raw[-1]=raw[-1]+' '+l
        else: raw.append(l)
    lines=[cl(l) for l in raw]; lines=[l for l in lines if l and re.search(r'[А-Яа-яЁё0-9?]',l)]
    out=[];inb=False
    for l in lines:
        if inb:
            out[-1]=out[-1]+('' if out[-1].endswith('-') else ' ')+l
            if out[-1].count('(')<=out[-1].count(')'): inb=False
            continue
        if l.startswith('(') and re.search(r'\d|Около|После|До|Между|Предпол|\?',l) and l.count('(')>l.count(')'):
            out.append(l); inb=True; continue
        out.append(l)
    lines=out
    rel=c['rel']; 
    if c['sex']=='root': rel=''
    rel=re.sub(r'[«»<>\[\]|_]','',rel).strip()
    m=re.search(r'«?Сестра»?',' '.join(c['lines']))
    people.append(dict(id=c['id'],sex=c['sex'],lines=lines,rel=rel,
        parents=sorted(par.get(c['id'],[])),spouses=sorted(sp.get(c['id'],[])),check=c['id'] in flag))
ch=collections.defaultdict(set)
for p in people:
    for q in p['parents']: ch[q].add(p['id'])
for p in people: p['children']=sorted(ch[p['id']],key=lambda i:C[i]['hx'])
root=[p['id'] for p in people if p['sex']=='root'][0]
json.dump(dict(root=root,people=people),open('tree.json','w'),ensure_ascii=False)
print(len(people),'root',root,'flag',len(flag))
print(collections.Counter(p['rel'] for p in people).most_common(80))
