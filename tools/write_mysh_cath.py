# Піша картку «Новамышскі касьцёл, 1799–1801», пункт храналёгіі і жыхароў непасрэдна ў content/ і static/data/
# (build_content.py не запускаецца: частка старонак правіцца ўручную).
import os, re, json, sys
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0,os.path.join(ROOT,'tools'))
import tr_mysh_cath as M
L=['be','ru','uk','pl','lt','en','es','de','fr','ja','zh','ar']
ORIG={'be':'Арыгінал па-лацінску','ru':'Оригинал на латыни','uk':'Оригінал латиною','pl':'Oryginał po łacinie','lt':'Originalas lotyniškai','en':'Latin original','es':'Original en latín','de':'Lateinisches Original','fr':'Original latin','ja':'ラテン語原文','zh':'拉丁文原文','ar':'النص اللاتيني الأصلي'}
VIL={'be':'Дамашэвічы','ru':'Домашевичи','uk':'Дамашевичі','pl':'Domaszewicze','lt':'Damaševičiai','en':'Damashevichy','es':'Damashevichy','de':'Damaschewitschi','fr':'Damachevitchy','ja':'ダマシェヴィチ','zh':'达马舍维奇','ar':'داماشيفيتشي'}
TR=[{ # 23.VI.1799
'be':'Я, той самы (Ігнацы Дзенісевіч, — А. Клачко), пасьля трох абвяшчэньняў і калі не выяўлена кананічных перашкодаў, павянчаў законны шлюб паміж Андрэем Сераным (?), юнаком, і Марыянай Гетманчыкоўнай (?), дзяўчынай. Сьведкі — Сымон Каледа і Тэадор Гарбач.',
'ru':'Я, тот же (Игнаций Денисевич, — А. Клочко), после трёх оглашений и при отсутствии канонических препятствий обвенчал законный брак между Андреем Сераным (?), юношей, и Марианной Гетманчиковной (?), девицей. Свидетели — Симон Каледа и Феодор Горбач.',
'uk':'Я, той самий (Ігнацій Денісевич, — А. Клачко), після трьох оголошень і за відсутності канонічних перешкод повінчав законний шлюб між Андрієм Сераним (?), юнаком, і Маріанною Гетманчиківною (?), дівчиною. Свідки — Симон Каледа і Теодор Горбач.',
'pl':'Ja, tenże (ks. Ignacy Denisewicz — A. Kłaczko), po trzech zapowiedziach i niewykryciu przeszkód kanonicznych pobłogosławiłem prawnie zawarte małżeństwo między Andrzejem Sierasnym (?), młodzieńcem, a Marianną Hetmańczykówną (?), panną. Świadkowie: Szymon Kaleda i Teodor Harbacz.',
'lt':'Aš, tas pats (Ignotas Denisevičius, — A. Klačka), po trijų skelbimų, neradęs kanoninių kliūčių, palaiminau teisėtą santuoką tarp Andriaus Serasnio (?), jaunuolio, ir Marijonos Hetmančykovnos (?), merginos. Liudytojai — Simonas Kaleda ir Teodoras Harbačius.',
'en':'I, the same (Ignacy Denisewicz — A. Klachko), after three banns and no canonical impediment being found, blessed the lawful marriage between Andrzej Sierasny (?), a young man, and Marianna Hetmańczykówna (?), a maiden. Witnesses: Szymon Kaleda and Teodor Harbacz.',
'es':'Yo, el mismo (Ignacy Denisewicz — A. Klachko), tras tres amonestaciones y sin hallarse impedimento canónico, bendije el matrimonio legítimo entre Andrzej Sierasny (?), joven, y Marianna Hetmańczykówna (?), doncella. Testigos: Szymon Kaleda y Teodor Harbacz.',
'de':'Ich, derselbe (Ignacy Denisewicz — A. Klatschko), habe nach dreimaligem Aufgebot und ohne kanonisches Hindernis die rechtmäßige Ehe zwischen Andrzej Sierasny (?), Jüngling, und Marianna Hetmańczykówna (?), Jungfrau, eingesegnet. Zeugen: Szymon Kaleda und Teodor Harbacz.',
'fr':'Moi, le même (Ignacy Denisewicz — A. Klatchko), après trois bans et sans empêchement canonique, ai béni le mariage légitime entre Andrzej Sierasny (?), jeune homme, et Marianna Hetmańczykówna (?), jeune fille. Témoins : Szymon Kaleda et Teodor Harbacz.',
'ja':'私、同人（イグナツィ・デニセヴィチ — A・クラチコ注）は、3回の結婚予告ののち教会法上の障害がないことを確かめ、青年アンジェイ・シェラスヌィ(?)と乙女マリアンナ・ヘトマンチクフナ(?)の正式な結婚を祝福した。証人はシモン・カレダとテオドル・ハルバチ。',
'zh':'我，即上述者（伊格纳齐·杰尼塞维奇——A. 克拉奇科注），经三次公告、未发现教会法障碍，为青年安杰伊·谢拉斯内(?)与少女玛丽安娜·赫特曼奇科夫娜(?)的合法婚姻祝福。证人：希蒙·卡列达和特奥多尔·哈尔巴奇。',
'ar':'أنا نفسه (إغناتسي دينيسيفيتش — أ. كلاتشكو)، بعد ثلاث مناداة ودون عائق كنسي، باركتُ الزواج الشرعي بين الشاب أنجي سيراسني (?) والفتاة ماريانا هيتمانتشيكوفنا (?). الشاهدان: شيمون كاليدا وتيودور هارباتش.'},
{ # 21.VII.1799
'be':'Я, той самы, пасьля трох абвяшчэньняў і калі не выяўлена кананічных перашкодаў, зацьвердзіў законны шлюб паміж Базылём Кіслачом (?), юнаком, і Крысьцінай Леановічовай, удавой. Сьведкі — Ігнат Урыпчык (?) і Бэнэдыкт Урыпчык (?).',
'ru':'Я, тот же, после трёх оглашений и при отсутствии канонических препятствий утвердил законный брак между Василием Кислачом (?), юношей, и Христиной Леонович, вдовой. Свидетели — Игнатий Урыпчик (?) и Бенедикт Урыпчик (?).',
'uk':'Я, той самий, після трьох оголошень і за відсутності канонічних перешкод затвердив законний шлюб між Василем Кіслачем (?), юнаком, і Христиною Леонович, вдовою. Свідки — Ігнатій Урипчик (?) і Бенедикт Урипчик (?).',
'pl':'Ja, tenże, po trzech zapowiedziach i niewykryciu przeszkód kanonicznych potwierdziłem prawnie zawarte małżeństwo między Bazylim Kiślaczem (?), młodzieńcem, a Krystyną Leonowiczową, wdową. Świadkowie: Ignacy Urypczyk (?) i Benedykt Urypczyk (?).',
'lt':'Aš, tas pats, po trijų skelbimų, neradęs kanoninių kliūčių, patvirtinau teisėtą santuoką tarp Bazilijaus Kislačiaus (?), jaunuolio, ir Kristinos Leonovičienės, našlės. Liudytojai — Ignotas Urypčykas (?) ir Benediktas Urypčykas (?).',
'en':'I, the same, after three banns and no canonical impediment being found, confirmed the lawful marriage between Bazyli Kiślacz (?), a young man, and Krystyna Leonowiczowa, a widow. Witnesses: Ignacy Urypczyk (?) and Benedykt Urypczyk (?).',
'es':'Yo, el mismo, tras tres amonestaciones y sin impedimento canónico, confirmé el matrimonio legítimo entre Bazyli Kiślacz (?), joven, y Krystyna Leonowiczowa, viuda. Testigos: Ignacy Urypczyk (?) y Benedykt Urypczyk (?).',
'de':'Ich, derselbe, habe nach dreimaligem Aufgebot und ohne kanonisches Hindernis die rechtmäßige Ehe zwischen Bazyli Kiślacz (?), Jüngling, und Krystyna Leonowiczowa, Witwe, bestätigt. Zeugen: Ignacy Urypczyk (?) und Benedykt Urypczyk (?).',
'fr':'Moi, le même, après trois bans et sans empêchement canonique, ai confirmé le mariage légitime entre Bazyli Kiślacz (?), jeune homme, et Krystyna Leonowiczowa, veuve. Témoins : Ignacy Urypczyk (?) et Benedykt Urypczyk (?).',
'ja':'私、同人は、3回の結婚予告ののち教会法上の障害がないことを確かめ、青年バジリ・キシラチ(?)と寡婦クリスティナ・レオノヴィチョヴァの正式な結婚を確認した。証人はイグナツィ・ウリプチク(?)とベネディクト・ウリプチク(?)。',
'zh':'我，即上述者，经三次公告、未发现教会法障碍，确认青年巴齐利·基希拉奇(?)与寡妇克里斯蒂娜·莱奥诺维乔娃的合法婚姻。证人：伊格纳齐·乌雷普奇克(?)和贝内迪克特·乌雷普奇克(?)。',
'ar':'أنا نفسه، بعد ثلاث مناداة ودون عائق كنسي، ثبّتُّ الزواج الشرعي بين الشاب بازيلي كيشلاتش (?) والأرملة كريستينا ليونوفيتشوفا. الشاهدان: إغناتسي أوريبتشيك (?) وبينيديكت أوريبتشيك (?).'},
{ # 8.IV.1801
'be':'1801 г., 8 красавіка. Я, той самы (Ігнацы Дзенісевіч, — А. Клачко), ахрысьціў дзіця на імя Кацярына, дачку законных сужэнцаў Базыля Кіслача (?) і Крысьціны. Хросныя — Юры Кірдзюк і Крысьціна Борава (?).',
'ru':'1801 г., 8 апреля. Я, тот же (Игнаций Денисевич, — А. Клочко), крестил младенца по имени Екатерина, дочь законных супругов Василия Кислача (?) и Христины. Крёстные — Юрий Кирдюк и Христина Борова (?).',
'uk':'1801 р., 8 квітня. Я, той самий (Ігнацій Денісевич, — А. Клачко), охрестив дитину на ім\'я Катерина, доньку законних подружжя Василя Кіслача (?) і Христини. Хрещені — Юрій Кірдзюк і Христина Борова (?).',
'pl':'Roku 1801, 8 kwietnia. Ja, tenże (ks. Ignacy Denisewicz — A. Kłaczko), ochrzciłem dziecię imieniem Katarzyna, córkę prawych małżonków Bazylego Kiślacza (?) i Krystyny. Chrzestni: Jerzy Kirdziuk i Krystyna Borowa (?).',
'lt':'1801 m. balandžio 8 d. Aš, tas pats (Ignotas Denisevičius, — A. Klačka), pakrikštijau kūdikį vardu Kotryna, teisėtų sutuoktinių Bazilijaus Kislačiaus (?) ir Kristinos dukterį. Krikštatėviai — Jurgis Kirdziukas ir Kristina Borova (?).',
'en':'1801, 8 April. I, the same (Ignacy Denisewicz — A. Klachko), baptised a child named Katarzyna, daughter of the lawful spouses Bazyli Kiślacz (?) and Krystyna. Godparents: Jerzy Kirdziuk and Krystyna Borowa (?).',
'es':'1801, 8 de abril. Yo, el mismo (Ignacy Denisewicz — A. Klachko), bauticé a una niña llamada Katarzyna, hija de los legítimos esposos Bazyli Kiślacz (?) y Krystyna. Padrinos: Jerzy Kirdziuk y Krystyna Borowa (?).',
'de':'1801, 8. April. Ich, derselbe (Ignacy Denisewicz — A. Klatschko), taufte ein Kind namens Katarzyna, Tochter der rechtmäßigen Eheleute Bazyli Kiślacz (?) und Krystyna. Paten: Jerzy Kirdziuk und Krystyna Borowa (?).',
'fr':'1801, 8 avril. Moi, le même (Ignacy Denisewicz — A. Klatchko), ai baptisé une enfant nommée Katarzyna, fille des époux légitimes Bazyli Kiślacz (?) et Krystyna. Parrain et marraine : Jerzy Kirdziuk et Krystyna Borowa (?).',
'ja':'1801年4月8日。私、同人（イグナツィ・デニセヴィチ — A・クラチコ注）は、正式な夫婦バジリ・キシラチ(?)とクリスティナの娘カタジナに洗礼を授けた。代父母はイェジ・キルジュクとクリスティナ・ボロヴァ(?)。',
'zh':'1801年4月8日。我，即上述者（伊格纳齐·杰尼塞维奇——A. 克拉奇科注），为合法夫妇巴齐利·基希拉奇(?)与克里斯蒂娜之女卡塔日娜施洗。教父母：耶日·基尔久克和克里斯蒂娜·博罗娃(?)。',
'ar':'سنة 1801، 8 أبريل. أنا نفسه (إغناتسي دينيسيفيتش — أ. كلاتشكو) عمّدتُ طفلة اسمها كاتاجينا، ابنة الزوجين الشرعيين بازيلي كيشلاتش (?) وكريستينا. العرّابان: يجي كيرجيوك وكريستينا بوروفا (?).'}]
DESC={'be':'1799–1801: метрыкі Новамышскага касьцёла','ru':'1799–1801: метрики Новомышского костёла','uk':'1799–1801: метрики Новомиського костелу','pl':'1799–1801: metryki kościoła w Nowej Myszy','lt':'1799–1801: Naujosios Myšės bažnyčios metrikos','en':'1799–1801: Novaya Mysh Catholic registers','es':'1799–1801: registros de la iglesia católica de Novaya Mysh','de':'1799–1801: Matrikeln der katholischen Kirche Nowaja Mysch','fr':'1799–1801 : registres de l’église catholique de Novaïa Mych','ja':'1799–1801年：ノヴァヤ・ムィシ・カトリック教会の記録','zh':'1799–1801年：新梅什天主教堂登记','ar':'1799–1801: سجلات كنيسة نوفايا ميش الكاثوليكية'}
def card(l):
    t,_,tag,intro,b,m,note,img,_=M.T[l]; kind={'b':b,'m':m}
    rows=[]
    for (dt,k,lat,ims),tr in zip(M.E,TR):
        links=' · '.join(f'[{img} {n}]({M.ARK}{a})' for n,f,a in ims)
        rows.append(f'- **{dt}** · {kind[k]} — **{VIL[l]}.** {tr[l]} · {links}<br><span class="orig">{ORIG[l]}: {lat}</span>')
    intro=intro.replace('Ніжэй — усе','Ніжэй — усе')
    body=f'<span class="tag">{tag}</span> {M.BIB}.\n\n{intro}\n\n'+'\n'.join(rows)+f'\n\n*{note}*\n'
    return t, body
for l in L:
    t,body=card(l)
    p=f'{ROOT}/content/dakumenty/myshch-kasciol-1799.{l}.md'
    open(p,'w').write(f'---\ntitle: {json.dumps(t,ensure_ascii=False)}\ndescription: {json.dumps(DESC[l],ensure_ascii=False)}\nweight: 6\n---\n\n'+re.sub(r'\]\(/(?!img/)', f'](/{l}/', body))
    # храналёгія
    h=f'{ROOT}/content/historyja.{l}.md'; s=open(h).read()
    if 'myshch-kasciol-1799' not in s:
        TT=M.titles()[1799.5][L.index(l)]
        item=f'{{{{< tl y="1799–1801" t={json.dumps(TT,ensure_ascii=False)} scope="v" src={json.dumps(f"[{t}](/{l}/dakumenty/myshch-kasciol-1799/)",ensure_ascii=False)} >}}}}{M.tl(l)}{{{{< /tl >}}}}'
        i=s.index('{{< tl y="1798–1801"'); j=s.index('{{< /tl >}}',i)+len('{{< /tl >}}')
        s=s[:j]+'\n'+item+s[j:]; open(h,'w').write(s)
print('ok')
