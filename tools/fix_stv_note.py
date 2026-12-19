# Выпраўляе ў картцы Стволавіцкага касьцёла сказ пра Новую Мыш (непасрэдна ў content/).
import re, sys, os
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
END={'be':'старонак. ','ru':'страниц. ','uk':'сторінок. ','pl':'stron. ','lt':'tvarką. ','en':'page order. ','es':'páginas. ','de':'Seitenfolge. ','fr':'pages. ','ja':'による。','zh':'推定。','ar':'الصفحات. '}
STOP={'be':'яе няма.','ru':'её нет.','uk':'його немає.','pl':'jej nie ma.','lt':'jo nėra.','en':'DGS 007791028).','es':'DGS 007791028).','de':'dagegen nicht.','fr':'DGS 007791028).','ja':'には見えない。','zh':'中没有。','ar':'DGS 007791028).'}
NEW={'be':"Большасьць каталікоў Дамашэвічаў (Буйкі, Плаўскія, Галубіцкія, Русакоўскія) належала да Стволавіцкай парафіі; асобныя жыхары вянчаліся і хрысьціліся таксама ў Новамышскім касьцёле (гл. [Новамышскі касьцёл, 1799–1801](/be/dakumenty/myshch-kasciol-1799/)).",
'ru':"Большинство католиков Домашевичей (Буйко, Плавские, Голубицкие, Русаковские) принадлежало к Стволовичскому приходу; отдельные жители венчались и крестились также в Новомышском костёле (см. [Новомышский костёл, 1799–1801](/ru/dakumenty/myshch-kasciol-1799/)).",
'uk':"Більшість католиків Дамашевичів (Буйки, Плавські, Голубицькі, Русаковські) належала до Стволовицької парафії; окремі мешканці вінчалися й хрестилися також у Новомиському костелі (див. [Новомиський костел, 1799–1801](/uk/dakumenty/myshch-kasciol-1799/)).",
'pl':"Większość katolików z Domaszewicz (Bujkowie, Pławscy, Hołubiccy, Rusakowscy) należała do parafii stołowickiej; niektórzy mieszkańcy brali śluby i chrzcili dzieci także w kościele w Nowej Myszy (zob. [Kościół w Nowej Myszy, 1799–1801](/pl/dakumenty/myshch-kasciol-1799/)).",
'lt':"Dauguma Damaševičių katalikų (Buikos, Plavskiai, Holubickiai, Rusakovskiai) priklausė Stalovičių parapijai; kai kurie gyventojai tuokėsi ir krikštijo vaikus ir Naujosios Myšės bažnyčioje (žr. [Naujosios Myšės bažnyčia, 1799–1801](/lt/dakumenty/myshch-kasciol-1799/)).",
'en':"Most Catholics of Damashevichy (the Bujko, Pławski, Hołubicki and Rusakowski families) belonged to the Stvolovichy parish; some residents also married and baptised children at the Novaya Mysh Catholic church (see [Novaya Mysh Catholic church, 1799–1801](/en/dakumenty/myshch-kasciol-1799/)).",
'es':"La mayoría de los católicos de Damashevichy (Bujko, Pławski, Hołubicki, Rusakowski) pertenecía a la parroquia de Stvolovichy; algunos vecinos se casaron y bautizaron hijos también en la iglesia católica de Novaya Mysh (véase [Iglesia católica de Novaya Mysh, 1799–1801](/es/dakumenty/myshch-kasciol-1799/)).",
'de':"Die meisten Katholiken aus Damaschewitschi (Bujko, Pławski, Hołubicki, Rusakowski) gehörten zur Pfarrei Stwolowitschi; einzelne Einwohner heirateten und tauften auch in der katholischen Kirche Nowaja Mysch (siehe [Katholische Kirche Nowaja Mysch, 1799–1801](/de/dakumenty/myshch-kasciol-1799/)).",
'fr':"La plupart des catholiques de Damachevitchy (Bujko, Pławski, Hołubicki, Rusakowski) relevaient de la paroisse de Stvolovitchi ; certains habitants se marièrent et firent baptiser leurs enfants aussi à l'église catholique de Novaïa Mych (voir [Église catholique de Novaïa Mych, 1799–1801](/fr/dakumenty/myshch-kasciol-1799/)).",
'ja':"ダマシェヴィチのカトリック信徒の多く（ブイコ、プワフスキ、ホウビツキ、ルサコフスキ家）はストヴォロヴィチ教区に属したが、ノヴァヤ・ムィシのカトリック教会で結婚・洗礼を受けた住民もいる（[ノヴァヤ・ムィシ・カトリック教会（1799–1801年）](/ja/dakumenty/myshch-kasciol-1799/)参照）。",
'zh':"达马舍维奇的天主教徒大多（布伊科、普瓦夫斯基、霍乌比茨基、鲁萨科夫斯基等家）属于斯托沃洛维奇堂区；也有村民在新梅什天主教堂结婚和为子女施洗（见[新梅什天主教堂（1799–1801年）](/zh/dakumenty/myshch-kasciol-1799/)）。",
'ar':"كان معظم كاثوليك داماشيفيتشي (عائلات بويكو وبواڤسكي وهوبيتسكي وروساكوفسكي) تابعين لأبرشية ستفولوفيتشي؛ وتزوج بعض السكان وعمّدوا أبناءهم أيضاً في كنيسة نوفايا ميش الكاثوليكية (انظر [كنيسة نوفايا ميش الكاثوليكية، 1799–1801](/ar/dakumenty/myshch-kasciol-1799/))."}
for l in NEW:
    p=f'{ROOT}/content/dakumenty/stvalovichy-1798.{l}.md'; s=open(p).read()
    i=s.find('DGS 007791028')
    if i<0: print('no',l); continue
    a=s.rfind(END[l],0,i)+len(END[l]); b=s.find(STOP[l],i)+len(STOP[l])
    print(l, repr(s[a:a+25]), repr(s[b-15:b]))
    s=s[:a]+NEW[l]+s[b:]; open(p,'w').write(s)
