# Агульны сьпіс жыхароў: запісы з іншых крыніц (акрамя генэалягічнага дрэва),
# па алфавіце разам з дрэвам; крыніца кожнага запісу паказваецца асобна.
import json, os, re
import tr_mysh1841 as M

# Подпіс крыніцы «генэалягічнае дрэва» (без спасылкі)
TREE = {
'be':'Генэалягічнае дрэва А. Клачко','ru':'Генеалогическое древо А. Клочко','uk':'Родовідне дерево А. Клачко',
'pl':'Drzewo genealogiczne A. Kłaczki','lt':'A. Klačkos giminės medis','en':"A. Klachko's family tree",
'es':'Árbol genealógico de A. Klachko','de':'Stammbaum von A. Klatschko','fr':'Arbre généalogique d’A. Klatchko',
'ja':'A・クラチコの家系図','zh':'A. 克拉奇科的家谱','ar':'شجرة عائلة أ. كلاتشكو'}
# Сказ, які ставіцца перад заўвагай да сьпісу
NOTE = {
'be':'Усе вядомыя жыхары з усіх крыніц — па алфавіце прозьвішчаў; крыніца кожнага запісу пазначаная асобна.',
'ru':'Все известные жители из всех источников — по алфавиту фамилий; источник каждой записи указан отдельно.',
'uk':'Усі відомі мешканці з усіх джерел — за абеткою прізвищ; джерело кожного запису вказане окремо.',
'pl':'Wszyscy znani mieszkańcy ze wszystkich źródeł — alfabetycznie według nazwisk; źródło każdego wpisu podano osobno.',
'lt':'Visi žinomi gyventojai iš visų šaltinių — pavardžių abėcėlės tvarka; kiekvieno įrašo šaltinis nurodytas atskirai.',
'en':'All known residents from all sources, in alphabetical order of surname; the source of each entry is shown separately.',
'es':'Todos los vecinos conocidos de todas las fuentes, por orden alfabético de apellido; la fuente de cada entrada figura aparte.',
'de':'Alle bekannten Bewohner aus allen Quellen, alphabetisch nach Nachnamen; die Quelle jedes Eintrags steht gesondert.',
'fr':'Tous les habitants connus, toutes sources confondues, par ordre alphabétique des noms ; la source de chaque entrée figure à part.',
'ja':'すべての資料に見える住民を姓の順に並べた。各項目の出典は別欄に示す。',
'zh':'来自所有资料的已知村民，按姓氏排序；每条记录的来源单独列出。',
'ar':'جميع السكان المعروفين من كل المصادر، مرتبين أبجدياً حسب اسم العائلة؛ ومصدر كل قيد مبيّن على حدة.'}
SRC_H = {'be':'Крыніца','ru':'Источник','uk':'Джерело','pl':'Źródło','lt':'Šaltinis','en':'Source','es':'Fuente',
'de':'Quelle','fr':'Source','ja':'出典','zh':'来源','ar':'المصدر'}

CONJ = re.compile(r'\s+(і|и|and|&)\s+')

def _sep(name): return '・' if '・' in name else ('·' if '·' in name else ' ')

def flip(name, l):
    """«Імя Імя-па-бацьку Прозьвішча (?)» → «Прозьвішча (?) Імя Імя-па-бацьку»"""
    s=_sep(name); t=[x for x in name.strip().split(s) if x]
    q=''
    if t and t[-1]=='(?)': q=' (?)'; t=t[:-1]
    if len(t)<2: return name.strip()
    return t[-1]+q+s+s.join(t[:-1])

def flip_pair(name, l):
    m=CONJ.search(name)
    if not m: return flip(name,l)
    a,c,b=name[:m.start()],m.group(1),name[m.end():]
    if len(a.split())==1:   # «Данііл і Ганна Дзошкавы» — агульнае прозьвішча
        t=b.split(); q=''
        if t[-1]=='(?)': q=' (?)'; t=t[:-1]
        return f'{t[-1]}{q} {a} {c} {" ".join(t[:-1])}'
    return f'{flip(a,l)} {c} {flip(b,l)}'

def extra(l, D):
    srcs=[{'t':TREE[l],'u':''}]
    people=[]
    # 1841
    srcs.append({'t':M.T[l][1],'u':f'/{l}/dakumenty/myshch-1841/'}); k=len(srcs)-1
    _,_,roles,_=M.R[l]; roles=dict(roles,m=M.RR[l][0],w=M.RR[l][1],d=M.RR[l][2])
    def nm(ru,be,la): return be if l=='be' else (ru if l in('ru','uk') else la)
    P=M.P; i=0
    while i<len(P):
        a,b,c,r,n=P[i]; name=nm(a,b,c); nums=', '.join(map(str,n))
        book={'m':'m','w':'m','d':'d'}.get(r,'b')
        refs=[{'t':str(x),'u':f'/{l}/dakumenty/myshch-1841/#r-{book}{x}'} for x in n]
        if r=='p' and i+1<len(P) and P[i+1][3]=='c':
            ch=nm(*P[i+1][:3]); info=f'{roles["p"]}; {roles["c"]}: {ch}'; i+=2
        else:
            info=f'{roles[r]}'; i+=1
        people.append({'n':flip_pair(name,l),'i':info,'r':refs,'s':k})
    # 1798–1801, Сталовіцкі касьцёл
    import tr_stv1798 as S
    srcs.append({'t':S.T[l][0],'u':f'/{l}/dakumenty/stvalovichy-1798/'}); k=len(srcs)-1
    for n_,inf in S.people(l): people.append({'n':flip_pair(n_,l),'i':inf,'s':k})
    import tr_mysh_cath as MC
    srcs.append({'t':MC.T[l][0],'u':f'/{l}/dakumenty/myshch-kasciol-1799/'}); k=len(srcs)-1
    for n_,inf in MC.people(l): people.append({'n':flip_pair(n_,l),'i':inf,'s':k})
    # 1875 і 1938 — з тэксту старонкі «Жыхары»
    body=D['zhychary'][2].split('\n\n',1)[1]
    m=re.search(r'\*\*(.+?)\*\*\s*[,，—]?\s*(.+?)\s*—\s*\[[^\]]+\]\((/dakumenty/[^)]+)\)',body)
    srcs.append({'t':D['niab-147-3-18473'][0],'u':f'/{l}{m.group(3)}'})
    # Той самы чалавек, што і ў дрэве (id 19, Кірдзюк Міхаіл Антонавіч) — пацьвердзіў аўтар, сьнежань 2026
    people.append({'id':19,'n':flip(m.group(1),l),'i':(lambda t:t[:1].upper()+t[1:])(m.group(2).strip(' ,，،—。')),'s':len(srcs)-1})
    srcs.append({'t':D['dziennik-1938'][0],'u':f'/{l}/dakumenty/dziennik-1938/'}); k=len(srcs)-1
    for nm_,inf in re.findall(r'^- (.+?)\s*[(（](.+?)[)）]\s*$',body,re.M):
        people.append({'n':flip(nm_,l),'i':inf,'s':k})
    return {'src':srcs,'people':people}

def write(ROOT,l,D):
    p=os.path.join(ROOT,f'static/data/extra.{l}.json')
    json.dump(extra(l,D),open(p,'w'),ensure_ascii=False)
