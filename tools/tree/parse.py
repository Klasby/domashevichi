import json,re
cards=json.load(open('cards_ocr.json')); fam=json.load(open('cards/fam.json'))
C={c['id']:c for c in cards}
def norm(t):
    t=t.replace('{','(').replace('}',')').replace('лз','дз').replace('Кирлзюк','Кирдзюк')
    t=re.sub(r'(?m)^2\(',"?(",t); t=re.sub(r'(?<=[\s(\-])2\((?=\d)','?(',t)
    t=t.replace('Прапрапрадел','Прапрапрадед').replace('прадел>','прадед>')
    return t
for c in cards:
    t=norm(c['ocr']); c['txt']=t
    rel=re.findall(r'<([^>]*)>?',t.replace('\n',' '))
    c['rel']=re.sub(r'\s+',' ',rel[0]).strip(' >') if rel else ''
    body=re.split(r'<',t)[0]
    lines=[l.strip() for l in body.split('\n') if l.strip()]
    c['lines']=lines
json.dump(cards,open('cards_p.json','w'),ensure_ascii=False)
# stacked couples
stack=[]
for a in cards:
    for b in cards:
        if a is b: continue
        if abs((a['hy']+a['hh'])-b['hy'])<=10 and min(a['hx']+a['hw'],b['hx']+b['hw'])-max(a['hx'],b['hx'])>a['hw']*0.5:
            stack.append((a['id'],b['id']))
print('stacked',len(stack))
def name(i): return ' '.join(C[i]['lines'][:3])
for f in fam:
    m=f['members']
    if any('Михаил' in C[i]['txt'] and 'Кирдзюк' in C[i]['txt'] for i,_ in m):
        print([(name(i),s) for i,s in m])
