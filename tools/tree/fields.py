import json,re
cards=json.load(open('cards_p.json'))
FIX=[('Кирлюк','Кирдюк'),('Кирлзюк','Кирдзюк'),('Отеп','Отец'),('дел>','дед>'),('дяля','дядя'),('Прадел','Прадед')]
def clean_rel(r):
    r=re.sub(r'[\[\]_»|]',' ',r); r=re.sub(r'\s+',' ',r).strip()
    for a,b in [('дел','дед'),('дяля','дядя'),('Отеп','Отец'),('Прадел','Прадед')]:
        r=re.sub(a+r'\b',b,r)
    return r
DATEW=re.compile(r'\d|Около|После|До |До\?|Предположительно|\?\(')
for c in cards:
    lines=[l for l in c['lines']]
    lines=[re.sub(r'^[^А-ЯЁA-Z(?]+','',l).strip() for l in lines]
    lines=[l for l in lines if l and not re.fullmatch(r'[\W_]+',l)]
    for a,b in FIX: lines=[l.replace(a,b) for l in lines]
    c['rel']=clean_rel(c['rel'])
    # split
    names=[];dates=[];place=[];state=0
    for l in lines:
        if state==0 and l.startswith('(') and DATEW.search(l): state=1
        if state==0: names.append(l); continue
        if state==1:
            dates.append(l)
            if dates and ''.join(dates).count('(')<=''.join(dates).count(')'): state=2
            continue
        place.append(l)
    # if no date block, last name line may be a place (heuristic: known places)
    PL=['Домашевичи','Барановичи','Минск','Жемчужный','Молчадь','Гродно','Мир','Заполье','Новосибирск','Санкт','Петербург','Москва']
    if state==0 and len(names)>2 and any(p in names[-1] for p in PL): place=[names.pop()]
    sur=names[0] if names else ''
    maiden=[n.strip('()') for n in names[1:] if n.startswith('(')]
    rest=[n for n in names[1:] if not n.startswith('(')]
    # also maiden in surname line? e.g. "(Кирдюк)" as first line -> surname unknown, maiden
    if sur.startswith('('):
        maiden=[sur.strip('()')]+maiden; sur=''
    c['f']=dict(surname=sur,maiden=maiden,given=rest[0] if rest else '',patr=' '.join(rest[1:]),dates=' '.join(dates),place=' '.join(place))
json.dump(cards,open('cards_f.json','w'),ensure_ascii=False)
bad=[c for c in cards if not c['f']['given'] or re.search(r'[^А-ЯЁа-яё\- ?.]',c['f']['surname']+c['f']['given']+c['f']['patr'])]
print(len(bad))
for c in bad[:60]: print(c['id'],c['f'],'|',c['lines'])
