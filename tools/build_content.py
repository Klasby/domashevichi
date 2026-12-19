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
    import tr_resid
    return f'## {h}\n\n<p class="born-note">{tr_resid.NOTE[l]} {src}</p>\n\n{{{{< born >}}}}\n'
for f in sorted(glob.glob(os.path.join(ROOT,'tools/tr/*.py'))):
    l=os.path.basename(f)[:-3]
    sp=importlib.util.spec_from_file_location(l,f); m=importlib.util.module_from_spec(sp); sp.loader.exec_module(m); D=m.D
    w(f'{C}/_index.{l}.md', fm(title=D['site'])+'\n'+loc(l,D['home']))
    import sys; sys.path.insert(0,os.path.join(ROOT,'tools')); import tr_extra as X
    KEYS=[1800,1850,1875,1877,1895,1915,1924]
    items=[(k,y,t,s) for k,(y,t,s) in zip(KEYS,D['tl'])]+[(k,y,t,X.src(l,n)) for k,y,t,n in X.T[l]['e']]+[(k,y,t,__import__('tr_parks').src(l)) for k,y,t in __import__('tr_parks').T[l]['e']]+[(1881,'1881',__import__('tr_sgkp').TL[l],__import__('tr_sgkp').src(l))]+[(1798,'1798–1801',__import__('tr_stv1798').tl(l),__import__('tr_stv1798').src(l))]+[(1841,'1841',__import__('tr_mysh1841').tl(l),__import__('tr_mysh1841').src(l))]+[(1859,'1859',__import__('tr_snm1859').tl(l),__import__('tr_snm1859').src(l))]+__import__('tr_area').items(l)+[(k,y,t,s) for k,y,t,s,sc in __import__('tr_area2').items(l)]+[(1916.5,__import__('tr_baran').tl(l)[0],__import__('tr_baran').tl(l)[1],__import__('tr_baran').src(l))]+__import__('tr_zyskar').items(l)
    items.sort(key=lambda x:x[0])
    # Разьдзел «Падзеі»: артыкулы з поўнымі тэкстамі; у храналёгіі — коратка + спасылка
    import tr_padzei as PZ, tr_zyskar as ZY, tr_baran as BR
    full={k:(y,__import__('tr_titles').title(l,k),t,s) for k,y,t,s in items}
    zc=ZY.C[l][3]; zh=PZ.G[l][3]
    def zblock(sec,idx,ps): return f'## {zh}\n\n'+''.join(f'- {zc[sec][2][i]}\n' for i in idx)+'\n{{< src >}}'+ZY.src(l,*ps)+'{{< /src >}}'
    bt=BR.T[l]
    EXTRA={'zy_stv':zblock(0,[0,1,2,3],(340,341)),'zy_1771':zblock(0,[4],(340,341)),'zy_bar':zblock(2,[0,1,2,3],(333,)),
      'vogel':f'## {bt[3]}\n\n'+''.join(f'- {b}\n' for b in bt[6])+f'\n{{{{< fig src="{BR.IMG}" cap={json.dumps(bt[7],ensure_ascii=False)} >}}}}\n\n{{{{< src >}}}}'+BR.src(l)+'{{< /src >}}'}
    pt,pintro=PZ.index(l); w(f'{C}/padzei/_index.{l}.md', fm(title=pt)+'\n'+loc(l,pintro)+'\n')
    for slug,wt,ks,ex in PZ.ART:
        t,d,body=PZ.article(l,slug,full,EXTRA)
        w(f'{C}/padzei/{slug}.{l}.md', fm(title=t,description=d,weight=wt)+'\n'+loc(l,body))
    items=[(k,y,(PZ.SHORT[k][l] if k in PZ.SHORT else t)+(' '+PZ.link(l,PZ.KEY2ART[k]) if k in PZ.KEY2ART else ''),s) for k,y,t,s in items]
    AREA={1916.5}|__import__('tr_area').KEYS|__import__('tr_area2').KEYS|__import__('tr_zyskar').KEYS
    tl='\n'.join(f'{{{{< tl y={json.dumps(y,ensure_ascii=False)} t={json.dumps(__import__('tr_titles').title(l,k),ensure_ascii=False)} scope="{"a" if k in AREA else "v"}" src={json.dumps(loc(l,s),ensure_ascii=False)} >}}}}{loc(l,t)}{{{{< /tl >}}}}' for k,y,t,s in items)
    w(f'{C}/historyja.{l}.md', fm(title=D['hist'][0],description=D['hist'][1])+'\n'+loc(l,D['hist'][2])+'\n\n{{< tlfilter >}}\n\n<ul class="timeline">\n'+tl+'\n</ul>\n')
    for sec,key,items in [('uladalniki','own',['korbuty','nejhof-lei','fon-molery']),('dakumenty','docs',['niab-147-3-18473','notaryus-1914','dziennik-1938','aftanazy','bundesarchiv','karta-1913'])]:
        t,body=D[key]; w(f'{C}/{sec}/_index.{l}.md', fm(title=t)+'\n'+loc(l,body))
        import sys; sys.path.insert(0,os.path.join(ROOT,'tools')); import tr_extra2 as X2
        E=X2.X[l]; fig=f'{{{{< fig src="{X2.IMG}" cap={json.dumps(E["cap"],ensure_ascii=False)} >}}}}'
        def extra(slug,body):
            if slug=='bundesarchiv':
                import tr_album; return body.rstrip().rsplit('\n\n',1)[0]+'\n\n'+tr_album.block(l)
            if slug=='aftanazy':
                import tr_aftmap; mp=f'{{{{< fig src="{tr_aftmap.IMG}" cap={json.dumps(tr_aftmap.CAP[l],ensure_ascii=False)} >}}}}'
                return body.replace('\n\n',f'\n\n{fig}\n\n{mp}\n\n',1)+'\n'+E['aft']
            if slug=='korbuty': return body.replace('{{< src','\n'+fig+'\n\n'+E['korb']+'\n\n{{< src',1)
            if slug=='nejhof-lei': return body.replace('{{< src',E['lej']+'\n\n{{< src',1)
            if slug=='fon-molery': return body.replace('{{< src',E['mol']+'\n\n{{< src',1)
            return body
        for i,slug in enumerate(items,1):
            t,d,body=D[slug]
            if slug=='karta-1913':
                import tr_karta; t,d,body=tr_karta.page(l)
            w(f'{C}/{sec}/{slug}.{l}.md', fm(title=t,description=d,weight=i)+'\n'+loc(l,extra(slug,body)))
        if sec=='dakumenty':
            t,dsc,tag,intro,h1,h2,h3,note=E['spis']
            body=f'<span class="tag">{tag}</span> {X2.SPIS}.\n\n{intro}\n\n| {h1} | {h2} | {h3} |\n|---|---|---|\n'+''.join(f'| {a} | {b} | {c} |\n' for a,b,c in X2.ROWS)+f'\n*{note}*\n'
            w(f'{C}/dakumenty/spis-szlachty-1992.{l}.md', fm(title=t,description=dsc,weight=8)+'\n'+body)
            import tr_baran; t,dsc,body=tr_baran.card(l)
            body=body.split('\n- ',1)[0].rstrip()+'\n\n'+__import__('tr_padzei').G[l][4]+' ['+__import__('tr_padzei').A['1915-1918-front'][l][0]+'](/padzei/1915-1918-front/).\n'
            w(f'{C}/dakumenty/baranowitschi-1925.{l}.md', fm(title=t,description=dsc,weight=11)+'\n'+loc(l,body))
            import tr_sgkp; t,dsc,body=tr_sgkp.card(l)
            w(f'{C}/dakumenty/sgkp-1881.{l}.md', fm(title=t,description=dsc,weight=10)+'\n'+loc(l,body))
            import tr_stv1798; t,dsc,body=tr_stv1798.card(l)
            w(f'{C}/dakumenty/stvalovichy-1798.{l}.md', fm(title=t,description=dsc,weight=6)+'\n'+loc(l,body))
            import tr_mysh1841; t,dsc,body=tr_mysh1841.card(l)
            w(f'{C}/dakumenty/myshch-1841.{l}.md', fm(title=t,description=dsc,weight=7)+'\n'+loc(l,body))
            import tr_snm1859; t,dsc,body=tr_snm1859.card(l)
            w(f'{C}/dakumenty/snm-1859.{l}.md', fm(title=t,description=dsc,weight=7)+'\n'+loc(l,body))
            import tr_zvychai; t,dsc,body=tr_zvychai.card(l)
            w(f'{C}/dakumenty/apisanne-1879.{l}.md', fm(title=t,description=dsc,weight=12)+'\n'+loc(l,body))
            import tr_parks; t,dsc,body=tr_parks.card(l)
            w(f'{C}/dakumenty/parki-2008.{l}.md', fm(title=t,description=dsc,weight=9)+'\n'+loc(l,body))
            import tr_zyskar
            t,dsc,body=tr_zyskar.card(l); w(f'{C}/dakumenty/zyskar-1913.{l}.md', fm(title=t,description=dsc,weight=9)+'\n'+loc(l,body))
            t,dsc,body=tr_zyskar.card_thesis(l); w(f'{C}/dakumenty/zalinauskaite-2019.{l}.md', fm(title=t,description=dsc,weight=13)+'\n'+loc(l,body))
            t,dsc,body=tr_zyskar.card_wiki(l); w(f'{C}/dakumenty/wiki-novaja-mysh.{l}.md', fm(title=t,description=dsc,weight=14)+'\n'+loc(l,body))
        if sec=='dakumenty':
            import sys; sys.path.insert(0,os.path.join(ROOT,'tools')); import tr_extra as X
            src=open(os.path.join(ROOT,'tools/tree/translit.py')).read().split("src=json.load")[0]
            ns={'__file__':os.path.join(ROOT,'tools/tree/translit.py')}; exec(src,ns)
            t,dsc,tag,intro,b1,b2,h1,h2,note=X.T[l]['card']
            def nm(e):
                if l in ('be','ru','uk'): return e
                name,rest=e.split(' (',1); yr=rest.split(')')[0]
                base='en' if l in ('ja','zh','ar') else l
                return ' '.join(ns['lat_be'](x,base) for x in name.split())+f' ({yr})'
            body=f'<span class="tag">{tag}</span> {X.BOOK}.\n\n{intro}\n\n- {b1}\n- {b2}\n\n## {h1}\n\n'+''.join(f'- {nm(e)}\n' for e in X.SOLDIERS)+f'\n## {h2}\n\n'+''.join(f'- {nm(e)}\n' for e in X.PARTISANS)+f'\n*{note}*\n'
            body=X.link_pages(l,body)+X.scans_block(l,[int(f[2:5]) for f in sorted(os.listdir(os.path.join(ROOT,'static/img/pamiac-2000')))])
            w(f'{C}/dakumenty/pamiac-2000.{l}.md', fm(title=t,description=dsc,weight=7)+'\n'+loc(l,body))
    t,d,h,caps=D['foto']
    import sys; sys.path.insert(0,os.path.join(ROOT,'tools')); import tr_extra2 as X2
    caps=[X2.X[l]['cap']]+list(caps)
    imgs=['aftanazy-1915','1916-sjadziba','1915-18-hanak','1916-vioska','1916-marketenderei']
    caps=caps[:5]
    g='\n'.join(f'{{{{< fig src="/img/{im}.jpg" cap={json.dumps(c,ensure_ascii=False)} >}}}}' for im,c in zip(imgs,caps))
    import tr_album
    w(f'{C}/foto.{l}.md', fm(title=t,description=d)+f'\n## {h}\n\n<div class="gallery">\n{g}\n</div>\n\n'+tr_album.block(l))
    import sys; sys.path.insert(0,os.path.join(ROOT,'tools')); from tree_i18n import TR,BORN,BORN_IDS
    n=0
    tr=TR[l]
    for k in ['search','parents','spouses','children','siblings','grand','root','surnames','people','none','check']: D['i18n']['tree_'+k]=tr[k]
    t,d,body=D['zhychary']
    import tr_resid; tr_resid.write(ROOT,l,D); D['i18n']['source']=D['i18n'].get('source') or tr_resid.SRC_H[l]
    w(f'{C}/zhychary.{l}.md', fm(title=t,description=d)+'\n'+born_md(l))
    t,d,body=D['pra-praekt']; w(f'{C}/pra-praekt.{l}.md', fm(title=t,description=d)+'\n'+loc(l,body))
    import tr_zvychai; t,d,body=tr_zvychai.page(l); w(f'{C}/zvychai.{l}.md', fm(title=t,description=d)+'\n'+loc(l,body.rstrip()+'\n'+__import__('tr_zyskar').zvychai(l)))
    w(f'{ROOT}/i18n/{l}.toml', ''.join(f'{k} = {json.dumps(v,ensure_ascii=False)}\n' for k,v in {**D['i18n'],**__import__('tr_tlf').keys(l),**__import__('tr_zvychai').keys(l),'nav_sources':__import__('tr_krynicy').H[l]['title'],'nav_events':__import__('tr_padzei').G[l][0]}.items()))
    print(l,'ok')
# Старонка «Крыніцы» (зьбіраецца з першых радкоў старонак у content/dakumenty)
import tr_krynicy
for f in sorted(glob.glob(os.path.join(ROOT,'tools/tr/*.py'))):
    l=os.path.basename(f)[:-3]
    t,dsc,body=tr_krynicy.page(l,C)
    w(f'{C}/krynicy.{l}.md', fm(title=t,description=dsc)+'\n'+loc(l,body))
