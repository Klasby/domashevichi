#!/usr/bin/env python3
"""Генеруе content/*.<lang>.md з tools/tr/<lang>.py. Запуск: python3 tools/build_content.py"""
import importlib.util, json, os, re, glob
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
C=os.path.join(ROOT,'content')
def fm(**k):
    return '---\n'+''.join(f'{a}: {json.dumps(b,ensure_ascii=False)}\n' for a,b in k.items() if b is not None)+'---\n'
def loc(l,s):
    return re.sub(r'\]\(/(?!img/)', f'](/{l}/', s)
def w(path,text):
    os.makedirs(os.path.dirname(path),exist_ok=True); open(path,'w').write(text)
def born_md(l):
    import sys; sys.path.insert(0,os.path.join(ROOT,'tools')); from tree_i18n import BORN,BORN_IDS
    h,src,names=BORN[l]
    return f'## {h}\n\n'+''.join(f'- [{nm}](#p{i})\n' for nm,i in zip(names,BORN_IDS))+f'\n*{src}*\n\n'
for f in sorted(glob.glob(os.path.join(ROOT,'tools/tr/*.py'))):
    l=os.path.basename(f)[:-3]
    sp=importlib.util.spec_from_file_location(l,f); m=importlib.util.module_from_spec(sp); sp.loader.exec_module(m); D=m.D
    w(f'{C}/_index.{l}.md', fm(title=D['site'])+'\n'+loc(l,D['home']))
    tl='\n'.join(f'{{{{< tl y={json.dumps(y,ensure_ascii=False)} src={json.dumps(loc(l,s),ensure_ascii=False)} >}}}}{loc(l,t)}{{{{< /tl >}}}}' for y,t,s in D['tl'])
    w(f'{C}/historyja.{l}.md', fm(title=D['hist'][0],description=D['hist'][1])+'\n'+loc(l,D['hist'][2])+'\n\n<ul class="timeline">\n'+tl+'\n</ul>\n')
    for sec,key,items in [('uladalniki','own',['korbuty','nejhof-lei','fon-molery']),('dakumenty','docs',['niab-147-3-18473','notaryus-1914','dziennik-1938','aftanazy','bundesarchiv','karta-1913'])]:
        t,body=D[key]; w(f'{C}/{sec}/_index.{l}.md', fm(title=t)+'\n'+loc(l,body))
        for i,slug in enumerate(items,1):
            t,d,body=D[slug]; w(f'{C}/{sec}/{slug}.{l}.md', fm(title=t,description=d,weight=i)+'\n'+loc(l,body))
    t,d,h,caps=D['foto']
    imgs=['1916-sjadziba','1915-18-hanak','1916-vioska','1916-marketenderei','1916-palianichycy']
    g='\n'.join(f'{{{{< fig src="/img/{im}.jpg" cap={json.dumps(c,ensure_ascii=False)} >}}}}' for im,c in zip(imgs,caps))
    w(f'{C}/foto.{l}.md', fm(title=t,description=d)+f'\n## {h}\n\n<div class="gallery">\n{g}\n</div>\n')
    import sys; sys.path.insert(0,os.path.join(ROOT,'tools')); from tree_i18n import TR,BORN,BORN_IDS
    n=len(json.load(open(os.path.join(ROOT,'static/data/tree.json')))['people'])
    tr=TR[l]
    for k in ['search','parents','spouses','children','siblings','grand','root','surnames','people','none','check']: D['i18n']['tree_'+k]=tr[k]
    t,d,body=D['zhychary']
    rest=body.split('\n\n',1)[1] if '\n\n' in body else ''
    w(f'{C}/zhychary.{l}.md', fm(title=t,description=d)+'\n'+tr['intro'].format(n=n)+'\n\n{{< tree >}}\n\n'+born_md(l)+loc(l,rest))
    t,d,body=D['pra-praekt']; w(f'{C}/pra-praekt.{l}.md', fm(title=t,description=d)+'\n'+loc(l,body))
    w(f'{ROOT}/i18n/{l}.toml', ''.join(f'{k} = {json.dumps(v,ensure_ascii=False)}\n' for k,v in D['i18n'].items()))
    print(l,'ok')
