# Старонка «Крыніцы»: зьбіраецца аўтаматычна з першага радка кожнай старонкі ў content/dakumenty
import os, re, json
GROUP = {  # slug -> група
 'niab-147-3-18473':'arch','myshch-1841':'arch','snm-1859':'arch','notaryus-1914':'arch','bundesarchiv':'arch',
 'sgkp-1881':'ref','apisanne-1879':'ref','spis-szlachty-1992':'ref',
 'aftanazy':'books','zyskar-1913':'books','zalinauskaite-2019':'books','wiki-novaja-mysh':'ref','baranowitschi-1925':'books','pamiac-2000':'books','parki-2008':'books',
 'dziennik-1938':'press','karta-1913':'maps'}
ORDER = ['arch','ref','books','press','maps','other','family']
H = {
'be':dict(title="Крыніцы",desc="Усе крыніцы інфармацыі, выкарыстаныя на сайце",intro="Тут сабраныя ўсе крыніцы, на якіх грунтуецца сайт. Кожная падзея, імя ці лічба на сайце мае спасылку на адну з іх; падрабязнасьці — на старонцы крыніцы ў разьдзеле [Дакумэнты](/dakumenty/).",arch="Архіўныя дакумэнты",ref="Даведнікі і сьпісы",books="Кнігі",press="Перыёдыка",maps="Карты",other="Іншае",family="Сямейныя крыніцы",more="падрабязней",tree="Генэалягічнае дрэва роду Аляксандра Клачко — крыніца для сьпісу [жыхароў](/zhychary/)."),
'ru':dict(title="Источники",desc="Все источники информации, использованные на сайте",intro="Здесь собраны все источники, на которых основан сайт. Каждое событие, имя или число на сайте ссылается на один из них; подробности — на странице источника в разделе [Документы](/dakumenty/).",arch="Архивные документы",ref="Справочники и списки",books="Книги",press="Периодика",maps="Карты",other="Другое",family="Семейные источники",more="подробнее",tree="Генеалогическое древо рода Александра Клочко — источник для списка [жителей](/zhychary/)."),
'uk':dict(title="Джерела",desc="Усі джерела інформації, використані на сайті",intro="Тут зібрано всі джерела, на яких ґрунтується сайт. Кожна подія, ім'я чи число на сайті посилається на одне з них; подробиці — на сторінці джерела в розділі [Документи](/dakumenty/).",arch="Архівні документи",ref="Довідники та списки",books="Книжки",press="Періодика",maps="Мапи",other="Інше",family="Родинні джерела",more="докладніше",tree="Генеалогічне дерево роду Аляксандра Клачка — джерело для списку [мешканців](/zhychary/)."),
'pl':dict(title="Źródła",desc="Wszystkie źródła informacji wykorzystane na stronie",intro="Tu zebrano wszystkie źródła, na których opiera się strona. Każde wydarzenie, nazwisko czy liczba na stronie odsyła do jednego z nich; szczegóły — na stronie źródła w dziale [Dokumenty](/dakumenty/).",arch="Dokumenty archiwalne",ref="Słowniki i spisy",books="Książki",press="Prasa",maps="Mapy",other="Inne",family="Źródła rodzinne",more="więcej",tree="Drzewo genealogiczne rodu Aleksandra Kłaczki — źródło dla listy [mieszkańców](/zhychary/)."),
'lt':dict(title="Šaltiniai",desc="Visi svetainėje panaudoti informacijos šaltiniai",intro="Čia surinkti visi šaltiniai, kuriais remiasi svetainė. Kiekvienas įvykis, vardas ar skaičius svetainėje nurodo vieną iš jų; išsamiau — šaltinio puslapyje skyriuje [Dokumentai](/dakumenty/).",arch="Archyviniai dokumentai",ref="Žinynai ir sąrašai",books="Knygos",press="Periodika",maps="Žemėlapiai",other="Kita",family="Šeimos šaltiniai",more="plačiau",tree="Aliaksandro Klačkos giminės genealoginis medis — [gyventojų](/zhychary/) sąrašo šaltinis."),
'en':dict(title="Sources",desc="All sources of information used on the site",intro="All the sources the site is based on are collected here. Every event, name or number on the site refers to one of them; details are on each source's page in the [Documents](/dakumenty/) section.",arch="Archival documents",ref="Reference works and lists",books="Books",press="Periodicals",maps="Maps",other="Other",family="Family sources",more="details",tree="The family tree of Aliaksandr Klachko's family — the source for the list of [residents](/zhychary/)."),
'es':dict(title="Fuentes",desc="Todas las fuentes de información utilizadas en el sitio",intro="Aquí se reúnen todas las fuentes en las que se basa el sitio. Cada hecho, nombre o cifra del sitio remite a una de ellas; los detalles están en la página de cada fuente, en la sección [Documentos](/dakumenty/).",arch="Documentos de archivo",ref="Obras de referencia y listas",books="Libros",press="Prensa",maps="Mapas",other="Otros",family="Fuentes familiares",more="detalles",tree="El árbol genealógico de la familia de Aliaksandr Klachko: fuente de la lista de [habitantes](/zhychary/)."),
'de':dict(title="Quellen",desc="Alle auf der Website verwendeten Informationsquellen",intro="Hier sind alle Quellen gesammelt, auf denen die Website beruht. Jedes Ereignis, jeder Name und jede Zahl verweist auf eine von ihnen; Einzelheiten auf der Seite der jeweiligen Quelle im Bereich [Dokumente](/dakumenty/).",arch="Archivdokumente",ref="Nachschlagewerke und Verzeichnisse",books="Bücher",press="Periodika",maps="Karten",other="Sonstiges",family="Familienquellen",more="mehr",tree="Der Stammbaum der Familie von Aliaksandr Klachko — Quelle für die Liste der [Einwohner](/zhychary/)."),
'fr':dict(title="Sources",desc="Toutes les sources d'information utilisées sur le site",intro="Voici toutes les sources sur lesquelles repose le site. Chaque événement, nom ou chiffre du site renvoie à l'une d'elles ; les détails figurent sur la page de chaque source, dans la rubrique [Documents](/dakumenty/).",arch="Documents d'archives",ref="Ouvrages de référence et listes",books="Livres",press="Périodiques",maps="Cartes",other="Autres",family="Sources familiales",more="détails",tree="L'arbre généalogique de la famille d'Aliaksandr Klachko — source de la liste des [habitants](/zhychary/)."),
'ja':dict(title="出典",desc="サイトで使用したすべての情報源",intro="このサイトの基になっているすべての出典をここにまとめた。サイト上の出来事・人名・数字はいずれもこれらのいずれかを参照している。詳細は[資料](/dakumenty/)の各ページにある。",arch="公文書館資料",ref="事典・名簿",books="書籍",press="定期刊行物",maps="地図",other="その他",family="家族の資料",more="詳細",tree="アリャクサンドル・クラチコ家の家系図 — [住民](/zhychary/)一覧の出典。"),
'zh':dict(title="资料来源",desc="本站使用的全部信息来源",intro="这里汇集了本站所依据的全部资料。站内每个事件、人名或数字都引自其中之一；详情见[文献](/dakumenty/)栏目中各资料的页面。",arch="档案文献",ref="辞书与名录",books="书籍",press="报刊",maps="地图",other="其他",family="家族资料",more="详情",tree="阿利亚克桑德尔·克拉奇科家族的家谱——[居民](/zhychary/)名单的来源。"),
'ar':dict(title="المصادر",desc="جميع مصادر المعلومات المستخدمة في الموقع",intro="هنا جُمعت كل المصادر التي يستند إليها الموقع. كل حدث أو اسم أو رقم في الموقع يحيل إلى أحدها؛ والتفاصيل في صفحة كل مصدر ضمن قسم [الوثائق](/dakumenty/).",arch="وثائق أرشيفية",ref="مراجع وقوائم",books="كتب",press="دوريات",maps="خرائط",other="أخرى",family="مصادر عائلية",more="التفاصيل",tree="شجرة عائلة أليكساندر كلاتشكو — مصدر قائمة [السكان](/zhychary/)."),
}
def page(l, C):
    d = os.path.join(C, 'dakumenty'); groups = {}
    for f in sorted(os.listdir(d)):
        m = re.match(r'(.+)\.' + l + r'\.md$', f)
        if not m or m.group(1) == '_index': continue
        slug = m.group(1); txt = open(os.path.join(d, f)).read()
        body = txt.split('---', 2)[2].strip()
        first = body.split('\n', 1)[0]
        cit = re.sub(r'<span class="tag">[^<]*</span>\s*', '', first).strip().rstrip('.')
        g = GROUP.get(slug, 'other')
        if g in ('arch', 'maps', 'press'):
            tt = json.loads(re.search(r'^title: (.*)$', txt, re.M).group(1))
            if tt.split(' ')[0].strip(',.') not in cit: cit = f"**{tt}**: {cit}"
        groups.setdefault(g, []).append(f"- {cit}. — [{H[l]['more']}](/dakumenty/{slug}/)")
    out = H[l]['intro'] + '\n'
    for g in ORDER:
        if g == 'family':
            out += f"\n## {H[l]['family']}\n\n- {H[l]['tree']}\n"
        elif groups.get(g):
            out += f"\n## {H[l][g]}\n\n" + '\n'.join(groups[g]) + '\n'
    return H[l]['title'], H[l]['desc'], out
