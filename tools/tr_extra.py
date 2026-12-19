# Дадатковыя пункты храналёгіі і картка кнігі «Памяць» (2000)
BOOK="«Памяць. Баранавічы. Баранавіцкі раён». Мінск: БелТА, 2000"
PG={'be':'с.','ru':'с.','uk':'с.','pl':'s.','lt':'p.','en':'p.','es':'p.','de':'S.','fr':'p.','ja':'p.','zh':'第','ar':'ص'}
import re as _re
SCAN="/img/pamiac-2000/s-{:03d}.jpg"
def _expand(n):
    out=[]
    for part in _re.split(r',\s*',str(n)):
        m=_re.match(r'(\d+)\s*[–-]\s*(\d+)',part)
        out+=list(range(int(m.group(1)),int(m.group(2))+1)) if m else [int(x) for x in _re.findall(r'\d+',part)]
    return out
def pglinks(n):
    """Нумары старонак як спасылкі на сканы: «45–47» → [45], [46], [47]"""
    return ', '.join(f"[{x}]({SCAN.format(x)})" for x in _expand(n))
def src(l,n):
    pg=f"{PG[l]} {pglinks(n)}" if l!='zh' else f"第{pglinks(n)}页"
    return f"[{BOOK}](/dakumenty/pamiac-2000/), {pg}"
def link_pages(l,text):
    """У тэксьце карткі: «с. 699» → «с. [699](скан)»"""
    if l=='zh': return _re.sub(r'第(\d+)页', lambda m: f"第{pglinks(m.group(1))}页", text)
    pre=_re.escape(PG[l])
    return _re.sub(pre+r' (\d+(?:\s*[–-]\s*\d+)?)', lambda m: f"{PG[l]} {pglinks(m.group(1))}", text)
SCANS_H={'be':'Сканы старонак','ru':'Сканы страниц','uk':'Скани сторінок','pl':'Skany stron','lt':'Puslapių skenai','en':'Page scans','es':'Escaneos de las páginas','de':'Scans der Seiten','fr':'Scans des pages','ja':'ページのスキャン','zh':'页面扫描','ar':'صور الصفحات الممسوحة'}
SCANS_NOTE={'be':'Старонкі кнігі, на якія спасылаецца сайт:','ru':'Страницы книги, на которые ссылается сайт:','uk':'Сторінки книжки, на які посилається сайт:','pl':'Strony książki, do których odwołuje się strona:','lt':'Knygos puslapiai, į kuriuos remiasi svetainė:','en':'Pages of the book cited on this site:','es':'Páginas del libro citadas en este sitio:','de':'Seiten des Buches, auf die sich die Website bezieht:','fr':'Pages du livre citées sur ce site :','ja':'このサイトが引用している本のページ：','zh':'本站引用的书页：','ar':'صفحات الكتاب التي يستشهد بها الموقع:'}
def scans_block(l,pages):
    return f"\n## {SCANS_H[l]}\n\n{SCANS_NOTE[l]} "+', '.join(f"[{x}]({SCAN.format(x)})" for x in sorted(pages))+"\n"
SOLDIERS=["Кіслач Мікалай Данілавіч (1922), прапаў без вестак у 1944","Кучынскі Аляксандр Кірылавіч (1916), загінуў у 1941","Лапата Андрэй Ерамеевіч (1922), загінуў у 1945 у Берліне","Лапата Іван Ягоравіч (1901), загінуў у 1945","Мазуркевіч Мікалай Іосіфавіч (1904), прапаў без вестак","Радзік Уладзімір Канстанцінавіч (1919), загінуў у 1943 пад Ленінградам","Санюк Мікалай Фаміч (1917), прапаў без вестак у 1945","Філіпчык Міхаіл Аляксеевіч (1905), прапаў без вестак у 1945","Шчарбацэвіч Міхаіл Пахомавіч (1916), загінуў у 1945","Ятчэня Васіль Якубавіч (1917), загінуў у 1942 пад Масквой"]
PARTISANS=["Бялькевіч Васіль Фёдаравіч (1905), загінуў у 1941","Ваўчэцкі Павел Пракопавіч (1918), загінуў у 1941","Гобрык Аляксандр Піліпавіч (1914), загінуў у 1941","Лукашэвіч Андрэй Давыдавіч (1908), загінуў у 1941","Лукашэвіч Ігнат Мікалаевіч (1900), загінуў у 1944","Мяжынскі Мікалай Антонавіч (1904), загінуў","Шчасны Антон Савельевіч (1898), загінуў у 1941"]
T={
'be':dict(e=[(1890,"1890","У Дамашэвічах адкрытая царкоўна-прыходская школа ці школа граматы.",133),
 (1905,"Пачатак XX ст.","Вёска Сталовіцкай воласьці Навагрудзкага павета: 49 двароў, 280 жыхароў. Побач маёнтак Дамашэвічы: 2 двары, 20 жыхароў.",699),
 (1921,"1921","Польскі перапіс: вёска Сталовіцкай гміны Баранавіцкага павета — 50 дамоў, 257 жыхароў; фальварак Дамашэвічы — 1 дом, 18 жыхароў.",699),
 (1939,"1939","Ад Баранавіцкага павета ў Народны сход Заходняй Беларусі абраны Ваўчэцкі (у кнізе — Валчэцкі), селянін з вёскі Дамашэвічы.",195),
 (1941,"1941–1945","Загінулі ці прапалі без вестак 10 воінаў і 7 партызанаў з Дамашэвічаў — гл. [сьпіс](/dakumenty/pamiac-2000/).",476),
 (1943,"1943","Партызаны падрываюць чыгунку на ўчастку Дамашэвічы — Нёман («рэйкавая вайна»).",331),
 (1967,"1967","У вёсцы пастаўлены абеліск на брацкай магіле 41 савецкага воіна.",699),
 (1998,"1998","Паводле стану на 1 студзеня: 99 двароў, 113 жыхароў. Чыгуначная станцыя Дамашэвічы на лініі Баранавічы — Ліда.",699)],
 card=("«Памяць. Баранавічы. Баранавіцкі раён» (2000)","Гісторыка-дакумэнтальная хроніка: артыкул пра вёску і сьпісы загінулых","Кніга","Гісторыка-дакумэнтальная хроніка «Памяць» пра Баранавічы і Баранавіцкі раён. Пра Дамашэвічы ў ёй ёсьць:","артыкул пра вёску (с. 699): колькасьць двароў і жыхароў у пачатку XX ст., у 1921 і 1998 гг., помнік на брацкай магіле;","школа 1890 г. (с. 133), дэпутат 1939 г. (с. 195), «рэйкавая вайна» 1943 г. (с. 331);","Воіны з Дамашэвічаў, якія загінулі ці прапалі без вестак (с. 476)","Партызаны з Дамашэвічаў, якія загінулі (с. 404)","Імёны пададзеныя так, як у кнізе.")),
'ru':dict(e=[(1890,"1890","В Домашевичах открыта церковно-приходская школа или школа грамоты.",133),
 (1905,"Начало XX в.","Деревня Столовичской волости Новогрудского уезда: 49 дворов, 280 жителей. Рядом имение Домашевичи: 2 двора, 20 жителей.",699),
 (1921,"1921","Польская перепись: деревня Столовичской гмины Барановичского повета — 50 домов, 257 жителей; фольварк Домашевичи — 1 дом, 18 жителей.",699),
 (1939,"1939","От Барановичского повета в Народное собрание Западной Белоруссии избран Волчецкий (в книге — Валчэцкі), крестьянин из деревни Домашевичи.",195),
 (1941,"1941–1945","Погибли или пропали без вести 10 воинов и 7 партизан из Домашевичей — см. [список](/dakumenty/pamiac-2000/).",476),
 (1943,"1943","Партизаны подрывают железную дорогу на участке Домашевичи — Неман («рельсовая война»).",331),
 (1967,"1967","В деревне установлен обелиск на братской могиле 41 советского воина.",699),
 (1998,"1998","На 1 января: 99 дворов, 113 жителей. Железнодорожная станция Домашевичи на линии Барановичи — Лида.",699)],
 card=("«Памяць. Баранавічы. Баранавіцкі раён» (2000)","Историко-документальная хроника: статья о деревне и списки погибших","Книга","Историко-документальная хроника «Памяць» о Барановичах и Барановичском районе (на белорусском языке). О Домашевичах в ней есть:","статья о деревне (с. 699): число дворов и жителей в начале XX в., в 1921 и 1998 гг., памятник на братской могиле;","школа 1890 г. (с. 133), депутат 1939 г. (с. 195), «рельсовая война» 1943 г. (с. 331);","Воины из Домашевичей, погибшие или пропавшие без вести (с. 476)","Партизаны из Домашевичей, погибшие (с. 404)","Имена приведены так, как в книге (по-белорусски).")),
'uk':dict(e=[(1890,"1890","У Дамашевичах відкрито церковно-парафіяльну школу або школу грамоти.",133),
 (1905,"Початок XX ст.","Село Столовицької волості Новогрудського повіту: 49 дворів, 280 мешканців. Поруч маєток Дамашевичі: 2 двори, 20 мешканців.",699),
 (1921,"1921","Польський перепис: село Столовицької ґміни Барановицького повіту — 50 будинків, 257 мешканців; фільварок Дамашевичі — 1 будинок, 18 мешканців.",699),
 (1939,"1939","Від Барановицького повіту до Народних зборів Західної Білорусі обрано Вовчецького (у книзі — Валчэцкі), селянина з Дамашевичів.",195),
 (1941,"1941–1945","Загинули або зникли безвісти 10 воїнів і 7 партизанів із Дамашевичів — див. [список](/dakumenty/pamiac-2000/).",476),
 (1943,"1943","Партизани підривають залізницю на ділянці Дамашевичі — Неман («рейкова війна»).",331),
 (1967,"1967","У селі встановлено обеліск на братській могилі 41 радянського воїна.",699),
 (1998,"1998","Станом на 1 січня: 99 дворів, 113 мешканців. Залізнична станція Дамашевичі на лінії Барановичі — Ліда.",699)],
 card=("«Памяць. Баранавічы. Баранавіцкі раён» (2000)","Історико-документальна хроніка: стаття про село і списки загиблих","Книга","Історико-документальна хроніка «Памяць» про Барановичі й Барановицький район (білоруською). Про Дамашевичі в ній є:","стаття про село (с. 699): кількість дворів і мешканців на початку XX ст., у 1921 і 1998 рр., пам'ятник на братській могилі;","школа 1890 р. (с. 133), депутат 1939 р. (с. 195), «рейкова війна» 1943 р. (с. 331);","Воїни з Дамашевичів, які загинули або зникли безвісти (с. 476)","Партизани з Дамашевичів, які загинули (с. 404)","Імена подано так, як у книзі (білоруською).")),
'pl':dict(e=[(1890,"1890","W Domaszewiczach otwarto szkołę cerkiewno-parafialną lub szkółkę piśmienności.",133),
 (1905,"Początek XX w.","Wieś w wołości stołowickiej powiatu nowogródzkiego: 49 dymów, 280 mieszkańców. Obok majątek Domaszewicze: 2 dymy, 20 mieszkańców.",699),
 (1921,"1921","Polski spis: wieś w gminie Stołowicze powiatu baranowickiego — 50 domów, 257 mieszkańców; folwark Domaszewicze — 1 dom, 18 mieszkańców.",699),
 (1939,"1939","Z powiatu baranowickiego do Zgromadzenia Ludowego Zachodniej Białorusi wybrano Wołczeckiego (w książce: Wałczecki), chłopa ze wsi Domaszewicze.",195),
 (1941,"1941–1945","Zginęło lub zaginęło 10 żołnierzy i 7 partyzantów z Domaszewicz — zob. [listę](/dakumenty/pamiac-2000/).",476),
 (1943,"1943","Partyzanci wysadzają tory na odcinku Domaszewicze — Niemen („wojna szynowa”).",331),
 (1967,"1967","We wsi postawiono obelisk na zbiorowej mogile 41 żołnierzy radzieckich.",699),
 (1998,"1998","Stan na 1 stycznia: 99 gospodarstw, 113 mieszkańców. Stacja kolejowa Domaszewicze na linii Baranowicze — Lida.",699)],
 card=("„Pamiać. Baranawiczy. Baranawicki rajon” (2000)","Kronika historyczno-dokumentalna: artykuł o wsi i listy poległych","Książka","Kronika historyczno-dokumentalna „Pamiać” o Baranowiczach i rejonie baranowickim (po białorusku). O Domaszewiczach są w niej:","artykuł o wsi (s. 699): liczba gospodarstw i mieszkańców na początku XX w., w 1921 i 1998 r., pomnik na mogile zbiorowej;","szkoła z 1890 r. (s. 133), deputowany z 1939 r. (s. 195), „wojna szynowa” 1943 r. (s. 331);","Żołnierze z Domaszewicz polegli lub zaginieni (s. 476)","Partyzanci z Domaszewicz, którzy zginęli (s. 404)","Nazwiska w transliteracji z książki.")),
'lt':dict(e=[(1890,"1890","Damaševičiuose atidaryta parapinė arba raštingumo mokykla.",133),
 (1905,"XX a. pradžia","Naugarduko apskrities Stalovičių valsčiaus kaimas: 49 kiemai, 280 gyventojų. Šalia Damaševičių dvaras: 2 kiemai, 20 gyventojų.",699),
 (1921,"1921","Lenkijos surašymas: Baranovičių apskrities Stalovičių valsčiaus kaimas — 50 namų, 257 gyventojai; Damaševičių palivarkas — 1 namas, 18 gyventojų.",699),
 (1939,"1939","Iš Baranovičių apskrities į Vakarų Baltarusijos liaudies susirinkimą išrinktas Vaučeckis (knygoje — Valčeckis), valstietis iš Damaševičių.",195),
 (1941,"1941–1945","Žuvo ar dingo be žinios 10 karių ir 7 partizanai iš Damaševičių — žr. [sąrašą](/dakumenty/pamiac-2000/).",476),
 (1943,"1943","Partizanai sprogdina geležinkelį ruože Damaševičiai — Nemunas („bėgių karas“).",331),
 (1967,"1967","Kaime pastatytas obeliskas ant 41 sovietų kario brolių kapo.",699),
 (1998,"1998","Sausio 1 d.: 99 kiemai, 113 gyventojų. Damaševičių geležinkelio stotis linijoje Baranovičiai — Lyda.",699)],
 card=("„Pamiać. Baranavičy. Baranavicki rajon“ (2000)","Istorinė dokumentinė kronika: straipsnis apie kaimą ir žuvusiųjų sąrašai","Knyga","Istorinė dokumentinė kronika „Pamiać“ apie Baranovičius ir Baranovičių rajoną (baltarusių kalba). Apie Damaševičius joje yra:","straipsnis apie kaimą (p. 699): kiemų ir gyventojų skaičius XX a. pradžioje, 1921 ir 1998 m., paminklas ant brolių kapo;","1890 m. mokykla (p. 133), 1939 m. deputatas (p. 195), 1943 m. „bėgių karas“ (p. 331);","Kariai iš Damaševičių, žuvę ar dingę be žinios (p. 476)","Žuvę partizanai iš Damaševičių (p. 404)","Vardai transliteruoti iš knygos.")),
'en':dict(e=[(1890,"1890","A parish school or literacy school opens in Damashevichy.",133),
 (1905,"Early 20th century","A village of Stalovichy volost, Navahrudak County: 49 households, 280 inhabitants. Next to it, the Damashevichy estate: 2 households, 20 inhabitants.",699),
 (1921,"1921","Polish census: a village of Stołowicze commune, Baranowicze County — 50 houses, 257 inhabitants; Damashevichy farmstead — 1 house, 18 inhabitants.",699),
 (1939,"1939","Vaŭčecki (spelled Valčecki in the book), a peasant from Damashevichy, is elected from Baranowicze County to the People's Assembly of Western Belarus.",195),
 (1941,"1941–1945","10 soldiers and 7 partisans from Damashevichy are killed or go missing — see the [list](/dakumenty/pamiac-2000/).",476),
 (1943,"1943","Partisans blow up the railway on the Damashevichy — Nioman section (the 'rail war').",331),
 (1967,"1967","An obelisk is erected in the village over the mass grave of 41 Soviet soldiers.",699),
 (1998,"1998","As of 1 January: 99 households, 113 inhabitants. Damashevichy railway station is on the Baranavichy — Lida line.",699)],
 card=("'Pamiać. Baranavičy. Baranavicki rajon' (2000)","Historical and documentary chronicle: an entry on the village and lists of the fallen","Book","The historical and documentary chronicle 'Pamiać' (Memory) on Baranavichy and Baranavichy District (in Belarusian). On Damashevichy it contains:","an entry on the village (p. 699): households and inhabitants in the early 20th century, in 1921 and 1998, and the mass-grave memorial;","the 1890 school (p. 133), a 1939 deputy (p. 195), the 1943 'rail war' (p. 331);","Soldiers from Damashevichy killed or missing (p. 476)","Partisans from Damashevichy who were killed (p. 404)","Names are transliterated from the book.")),
'es':dict(e=[(1890,"1890","Se abre en Damashevichy una escuela parroquial o de primeras letras.",133),
 (1905,"Principios del siglo XX","Aldea del vólost de Stalóvichy, distrito de Navahrudak: 49 hogares, 280 habitantes. Al lado, la finca de Damashevichy: 2 hogares, 20 habitantes.",699),
 (1921,"1921","Censo polaco: aldea del municipio de Stołowicze, distrito de Baranowicze — 50 casas, 257 habitantes; granja de Damashevichy — 1 casa, 18 habitantes.",699),
 (1939,"1939","Vaŭčecki (Valčecki en el libro), campesino de Damashevichy, es elegido por el distrito de Baranowicze a la Asamblea Popular de Bielorrusia Occidental.",195),
 (1941,"1941–1945","Mueren o desaparecen 10 soldados y 7 partisanos de Damashevichy — véase la [lista](/dakumenty/pamiac-2000/).",476),
 (1943,"1943","Los partisanos vuelan la vía en el tramo Damashevichy — Niemen (la «guerra de los raíles»).",331),
 (1967,"1967","Se erige en la aldea un obelisco sobre la fosa común de 41 soldados soviéticos.",699),
 (1998,"1998","A 1 de enero: 99 hogares, 113 habitantes. La estación de Damashevichy está en la línea Baránavichy — Lida.",699)],
 card=("«Pamiać. Baranavičy. Baranavicki rajon» (2000)","Crónica histórico-documental: artículo sobre la aldea y listas de caídos","Libro","La crónica histórico-documental «Pamiać» (Memoria) sobre Baránavichy y su distrito (en bielorruso). Sobre Damashevichy contiene:","un artículo sobre la aldea (p. 699): hogares y habitantes a principios del siglo XX, en 1921 y 1998, y el monumento de la fosa común;","la escuela de 1890 (p. 133), un diputado de 1939 (p. 195), la «guerra de los raíles» de 1943 (p. 331);","Soldados de Damashevichy muertos o desaparecidos (p. 476)","Partisanos de Damashevichy que murieron (p. 404)","Los nombres están transliterados del libro.")),
'de':dict(e=[(1890,"1890","In Damaschewitschi wird eine Pfarr- oder Elementarschule eröffnet.",133),
 (1905,"Anfang des 20. Jh.","Dorf der Wolost Stalowitschy, Kreis Nowogrudok: 49 Höfe, 280 Einwohner. Daneben das Gut Damaschewitschi: 2 Höfe, 20 Einwohner.",699),
 (1921,"1921","Polnische Volkszählung: Dorf der Gemeinde Stołowicze, Kreis Baranowicze — 50 Häuser, 257 Einwohner; Vorwerk Damaschewitschi — 1 Haus, 18 Einwohner.",699),
 (1939,"1939","Vaŭčecki (im Buch: Valčecki), ein Bauer aus Damaschewitschi, wird vom Kreis Baranowicze in die Volksversammlung Westweißrusslands gewählt.",195),
 (1941,"1941–1945","10 Soldaten und 7 Partisanen aus Damaschewitschi fallen oder bleiben vermisst — siehe [Liste](/dakumenty/pamiac-2000/).",476),
 (1943,"1943","Partisanen sprengen die Bahnstrecke Damaschewitschi — Memel („Schienenkrieg“).",331),
 (1967,"1967","Im Dorf wird ein Obelisk über dem Massengrab von 41 sowjetischen Soldaten errichtet.",699),
 (1998,"1998","Stand 1. Januar: 99 Höfe, 113 Einwohner. Bahnhof Damaschewitschi an der Strecke Baranawitschy — Lida.",699)],
 card=("„Pamiać. Baranavičy. Baranavicki rajon“ (2000)","Historisch-dokumentarische Chronik: Artikel über das Dorf und Listen der Gefallenen","Buch","Die historisch-dokumentarische Chronik „Pamiać“ (Gedächtnis) über Baranawitschy und den Rajon (auf Belarussisch). Über Damaschewitschi enthält sie:","einen Artikel über das Dorf (S. 699): Höfe und Einwohner Anfang des 20. Jh., 1921 und 1998, das Denkmal am Massengrab;","die Schule von 1890 (S. 133), einen Abgeordneten von 1939 (S. 195), den „Schienenkrieg“ 1943 (S. 331);","Soldaten aus Damaschewitschi, gefallen oder vermisst (S. 476)","Gefallene Partisanen aus Damaschewitschi (S. 404)","Die Namen sind aus dem Buch transliteriert.")),
'fr':dict(e=[(1890,"1890","Ouverture à Damachevitchy d'une école paroissiale ou d'alphabétisation.",133),
 (1905,"Début du XXe siècle","Village du volost de Stalovitchy, district de Navahroudak : 49 foyers, 280 habitants. À côté, le domaine de Damachevitchy : 2 foyers, 20 habitants.",699),
 (1921,"1921","Recensement polonais : village de la commune de Stołowicze, district de Baranowicze — 50 maisons, 257 habitants ; ferme de Damachevitchy — 1 maison, 18 habitants.",699),
 (1939,"1939","Vaŭčecki (Valčecki dans le livre), paysan de Damachevitchy, est élu par le district de Baranowicze à l'Assemblée populaire de Biélorussie occidentale.",195),
 (1941,"1941–1945","10 soldats et 7 partisans de Damachevitchy sont tués ou disparus — voir la [liste](/dakumenty/pamiac-2000/).",476),
 (1943,"1943","Les partisans font sauter la voie ferrée sur le tronçon Damachevitchy — Niémen (la « guerre des rails »).",331),
 (1967,"1967","Un obélisque est érigé dans le village sur la fosse commune de 41 soldats soviétiques.",699),
 (1998,"1998","Au 1er janvier : 99 foyers, 113 habitants. La gare de Damachevitchy est sur la ligne Baranavitchy — Lida.",699)],
 card=("« Pamiać. Baranavičy. Baranavicki rajon » (2000)","Chronique historique et documentaire : article sur le village et listes des morts","Livre","La chronique historique et documentaire « Pamiać » (Mémoire) sur Baranavitchy et son district (en biélorusse). Sur Damachevitchy, on y trouve :","un article sur le village (p. 699) : foyers et habitants au début du XXe siècle, en 1921 et en 1998, le monument de la fosse commune ;","l'école de 1890 (p. 133), un député de 1939 (p. 195), la « guerre des rails » de 1943 (p. 331) ;","Soldats de Damachevitchy tués ou disparus (p. 476)","Partisans de Damachevitchy tués (p. 404)","Les noms sont translittérés à partir du livre.")),
'ja':dict(e=[(1890,"1890年","ダマシェヴィチに教区学校（または読み書き学校）が開校。",133),
 (1905,"20世紀初頭","ノヴォグルドク郡ストロヴィチ郷の村：49戸、住民280人。隣のダマシェヴィチ領：2戸、20人。",699),
 (1921,"1921年","ポーランドの国勢調査：バラノヴィチェ郡ストウォヴィチェ村の村 — 50戸、住民257人。ダマシェヴィチ農場 — 1戸、18人。",699),
 (1939,"1939年","ダマシェヴィチの農民ヴァウチェツキ（書中ではヴァルチェツキ）が、バラノヴィチェ郡から西ベラルーシ人民議会の代議員に選ばれる。",195),
 (1941,"1941–1945年","ダマシェヴィチ出身の兵士10人とパルチザン7人が戦死または行方不明に — [名簿](/dakumenty/pamiac-2000/)参照。",476),
 (1943,"1943年","パルチザンがダマシェヴィチ—ネマン間の鉄道を爆破（「レール戦争」）。",331),
 (1967,"1967年","村のソ連兵41人の共同墓地にオベリスクが建てられる。",699),
 (1998,"1998年","1月1日現在：99戸、住民113人。ダマシェヴィチ駅はバラナヴィチ—リダ線にある。",699)],
 card=("『Pamiać. Baranavičy. Baranavicki rajon』（2000年）","歴史記録年代記：村の項目と戦没者名簿","書籍","バラナヴィチ市とバラナヴィチ地区の歴史記録年代記『パミャッチ（記憶）』（ベラルーシ語）。ダマシェヴィチについては次の記述がある：","村の項目（699頁）：20世紀初頭・1921年・1998年の戸数と人口、共同墓地の記念碑；","1890年の学校（133頁）、1939年の代議員（195頁）、1943年の「レール戦争」（331頁）；","戦死または行方不明となったダマシェヴィチ出身の兵士（476頁）","戦死したダマシェヴィチ出身のパルチザン（404頁）","名前は書籍からラテン文字に転写した。")),
'zh':dict(e=[(1890,"1890年","达马舍维奇开办教区学校（或识字学校）。",133),
 (1905,"20世纪初","诺沃格鲁多克县斯托洛维奇乡的村庄：49户，280人。旁边的达马舍维奇庄园：2户，20人。",699),
 (1921,"1921年","波兰人口普查：巴拉诺维奇县斯托沃维切乡的村庄——50栋房屋，257人；达马舍维奇农庄——1栋房屋，18人。",699),
 (1939,"1939年","达马舍维奇农民瓦乌切茨基（书中作瓦尔切茨基）由巴拉诺维奇县当选为西白俄罗斯人民议会代表。",195),
 (1941,"1941–1945年","达马舍维奇有10名军人和7名游击队员牺牲或失踪——见[名单](/dakumenty/pamiac-2000/)。",476),
 (1943,"1943年","游击队炸毁达马舍维奇—涅曼河段铁路（“铁轨战”）。",331),
 (1967,"1967年","村中为安葬41名苏军士兵的合葬墓竖立方尖碑。",699),
 (1998,"1998年","截至1月1日：99户，113人。达马舍维奇火车站位于巴拉诺维奇—利达线上。",699)],
 card=("《Pamiać. Baranavičy. Baranavicki rajon》（2000）","历史文献编年：村庄条目与牺牲者名单","书籍","关于巴拉诺维奇市和巴拉诺维奇区的历史文献编年《记忆》（白俄罗斯语）。其中关于达马舍维奇的内容有：","村庄条目（第699页）：20世纪初、1921年和1998年的户数与人口，合葬墓纪念碑；","1890年的学校（第133页）、1939年的代表（第195页）、1943年的“铁轨战”（第331页）；","牺牲或失踪的达马舍维奇籍军人（第476页）","牺牲的达马舍维奇籍游击队员（第404页）","人名按书中写法转写为拉丁字母。")),
'ar':dict(e=[(1890,"1890","افتتاح مدرسة كنسية أو مدرسة لمحو الأمية في داماشيفيتشي.",133),
 (1905,"مطلع القرن العشرين","قرية في ناحية ستالوفيتشي بقضاء نافاهرودك: 49 بيتًا و280 نسمة. وبجوارها ضيعة داماشيفيتشي: بيتان و20 نسمة.",699),
 (1921,"1921","التعداد البولندي: قرية في بلدية ستووفيتشه بقضاء بارانوفيتشه — 50 منزلًا و257 نسمة؛ مزرعة داماشيفيتشي — منزل واحد و18 نسمة.",699),
 (1939,"1939","انتُخب فاوتشيتسكي (فالتشيتسكي في الكتاب)، وهو فلاح من داماشيفيتشي، عن قضاء بارانوفيتشه في المجلس الشعبي لغرب بيلاروس.",195),
 (1941,"1941–1945","قُتل أو فُقد 10 جنود و7 أنصار من داماشيفيتشي — انظر [القائمة](/dakumenty/pamiac-2000/).",476),
 (1943,"1943","الأنصار يفجّرون السكة الحديد في مقطع داماشيفيتشي — نيمان («حرب القضبان»).",331),
 (1967,"1967","إقامة مسلة في القرية فوق المقبرة الجماعية لـ41 جنديًا سوفيتيًا.",699),
 (1998,"1998","في 1 يناير: 99 بيتًا و113 نسمة. محطة داماشيفيتشي على خط بارانافيتشي — ليدا.",699)],
 card=("«Pamiać. Baranavičy. Baranavicki rajon» (2000)","حولية تاريخية وثائقية: مادة عن القرية وقوائم الضحايا","كتاب","الحولية التاريخية الوثائقية «باميات» (الذاكرة) عن بارانافيتشي ومنطقتها (بالبيلاروسية). وفيها عن داماشيفيتشي:","مادة عن القرية (ص 699): عدد البيوت والسكان في مطلع القرن العشرين وفي 1921 و1998، ونصب المقبرة الجماعية؛","مدرسة 1890 (ص 133)، ونائب 1939 (ص 195)، و«حرب القضبان» 1943 (ص 331)؛","جنود من داماشيفيتشي قُتلوا أو فُقدوا (ص 476)","أنصار من داماشيفيتشي قُتلوا (ص 404)","الأسماء منقولة بالحروف اللاتينية عن الكتاب.")),
}
