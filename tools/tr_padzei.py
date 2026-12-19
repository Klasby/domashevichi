# Разьдзел «Падзеі»: падрабязныя артыкулы. Тэксты падзей бяруцца з храналёгіі (тыя ж ключы),
# у храналёгіі пры іх застаецца спасылка на артыкул; доўгія апісаньні 1655 і 1771 г. перанесеныя сюды цалкам.
import json
LANGS = ['be','ru','uk','pl','lt','en','es','de','fr','ja','zh','ar']

# slug, вага, ключы храналёгіі, дадатковыя блокі
ART = [
 ('1655-myshch-stvalavichy', 1, [1655.66], []),
 ('maltyjskaje-kamandorstva', 2, [1449, 1609, 1639, 1793, 1864.5], ['zy_stv']),
 ('1769-1771-barskaja-kanfederacyja', 3, [1769, 1771.7], ['zy_1771']),
 ('baranavichy-chyhunka', 4, [1706.2, 1871, 1912], ['zy_bar']),
 ('1915-1918-front', 5, [1915, 1916.5], ['vogel']),
 ('1941-1945-vajna', 6, [1940.99, 1941, 1943, 1943.5, 1943.7, 1944.5, 1945.3], []),
]
KEY2ART = {k: slug for slug, _, ks, _ in ART for k in ks}

# Агульныя словы: назва ў мэню, загаловак і ўводзіны разьдзела, «падрабязней», загаловак блока Зыскара, радок для карткі Фогеля
G = {
'be': ("Падзеі", "Падрабязныя апісаньні падзей у Дамашэвічах і ваколіцы. Кожная зь іх коратка ёсьць і ў [храналёгіі](/historyja/); тут — усё, што пра яе вядома, з крыніцамі.", "падрабязней", "Паводле «Nasze kościoły» (1913)", "Падрабязна пра бітву і мапа з кнігі — на старонцы"),
'ru': ("События", "Подробные описания событий в Домашевичах и округе. Каждое из них кратко есть и в [хронологии](/historyja/); здесь — всё, что о нём известно, с источниками.", "подробнее", "По книге «Nasze kościoły» (1913)", "Подробно о бое и карта из книги — на странице"),
'uk': ("Події", "Докладні описи подій у Дамашевичах та околицях. Кожна з них коротко є і в [хронології](/historyja/); тут — усе, що про неї відомо, із джерелами.", "докладніше", "За книжкою «Nasze kościoły» (1913)", "Докладно про бій і мапа з книжки — на сторінці"),
'pl': ("Wydarzenia", "Szczegółowe opisy wydarzeń w Domaszewiczach i okolicy. Każde z nich jest krótko w [chronologii](/historyja/); tu — wszystko, co o nim wiadomo, wraz ze źródłami.", "więcej", "Według „Naszych kościołów” (1913)", "Szczegółowo o bitwie i mapa z książki — na stronie"),
'lt': ("Įvykiai", "Išsamūs Damaševičių ir apylinkių įvykių aprašymai. Kiekvienas iš jų trumpai yra ir [chronologijoje](/historyja/); čia — viskas, kas apie jį žinoma, su šaltiniais.", "plačiau", "Pagal „Nasze kościoły“ (1913)", "Išsamiau apie mūšį ir knygos žemėlapis — puslapyje"),
'en': ("Events", "Detailed accounts of events in Damashevichy and the surrounding area. Each is also listed briefly in the [timeline](/historyja/); here you will find everything known about it, with sources.", "details", "According to “Nasze kościoły” (1913)", "The battle in detail, with the map from the book:"),
'es': ("Acontecimientos", "Relatos detallados de acontecimientos en Damashevichy y sus alrededores. Cada uno aparece también, en breve, en la [cronología](/historyja/); aquí está todo lo que se sabe de él, con sus fuentes.", "más", "Según «Nasze kościoły» (1913)", "La batalla en detalle, con el mapa del libro:"),
'de': ("Ereignisse", "Ausführliche Darstellungen von Ereignissen in Damaschewitschi und Umgebung. Jedes steht kurz auch in der [Chronik](/historyja/); hier steht alles, was darüber bekannt ist, mit Quellen.", "mehr", "Nach „Nasze kościoły“ (1913)", "Die Schlacht ausführlich, mit der Karte aus dem Buch:"),
'fr': ("Événements", "Récits détaillés d'événements à Damachevitchy et dans les environs. Chacun figure aussi, en bref, dans la [chronologie](/historyja/) ; ici se trouve tout ce que l'on en sait, avec les sources.", "détails", "D'après « Nasze kościoły » (1913)", "La bataille en détail, avec la carte du livre :"),
'ja': ("出来事", "ダマシェヴィチとその周辺で起きた出来事の詳しい記述。いずれも[年表](/historyja/)に短く載っており、ここではわかっていることをすべて出典とともにまとめる。", "詳しく", "『Nasze kościoły』（1913年）による", "戦闘の詳細と本書の地図は次のページ："),
'zh': ("事件", "达马舍维奇及周边地区事件的详细记述。每一事件在[大事年表](/historyja/)中都有简要条目；这里汇集已知的全部情况并注明出处。", "详情", "据《Nasze kościoły》（1913）", "战斗详情及书中地图见："),
'ar': ("الأحداث", "روايات مفصّلة لأحداث في داماشيفيتشي ومحيطها. يرد كل منها باختصار في [التسلسل الزمني](/historyja/)؛ وهنا كل ما هو معروف عنه مع المصادر.", "التفاصيل", "بحسب «Nasze kościoły» (1913)", "تفاصيل المعركة مع خريطة الكتاب في صفحة"),
}

# Артыкулы: slug -> {мова: (назва, апісаньне, уводзіны)}
A = {
'1655-myshch-stvalavichy': {
 'be': ("Паход Трубяцкога: спаленьне Мышы і Стволавіч (1655)", "Вайна Масквы з Рэччу Паспалітай: Мыш і Стволавічы спаленыя дашчэнту", "У жніўні 1655 г., у часе вайны Маскоўскай дзяржавы з Рэччу Паспалітай, атрады ваяводы Аляксея Трубяцкога зьнішчылі два бліжэйшыя да Дамашэвічаў мястэчкі. Ніжэй — апісаньне з кнігі «Памяць», у тым ліку данясеньне самога Трубяцкога цару."),
 'ru': ("Поход Трубецкого: сожжение Мыши и Стволовичей (1655)", "Война Москвы с Речью Посполитой: Мышь и Стволовичи сожжены дотла", "В августе 1655 г., во время войны Московского государства с Речью Посполитой, отряды воеводы Алексея Трубецкого уничтожили два ближайших к Домашевичам местечка. Ниже — описание из книги «Памяць», в том числе донесение самого Трубецкого царю."),
 'uk': ("Похід Трубецького: спалення Миші й Стволовичів (1655)", "Війна Москви з Річчю Посполитою: Миш і Стволовичі спалено дотла", "У серпні 1655 р., під час війни Московської держави з Річчю Посполитою, загони воєводи Олексія Трубецького знищили два найближчі до Дамашевичів містечка. Нижче — опис із книжки «Памяць», зокрема донесення самого Трубецького цареві."),
 'pl': ("Wyprawa Trubeckiego: spalenie Myszy i Stwołowicz (1655)", "Wojna Moskwy z Rzecząpospolitą: Mysz i Stwołowicze spalone doszczętnie", "W sierpniu 1655 r., w czasie wojny państwa moskiewskiego z Rzecząpospolitą, oddziały wojewody Aleksego Trubeckiego zniszczyły dwa najbliższe Domaszewiczom miasteczka. Poniżej opis z książki „Pamiać”, w tym raport samego Trubeckiego dla cara."),
 'lt': ("Trubeckojaus žygis: Myšės ir Stvalavičių sudeginimas (1655)", "Maskvos ir Respublikos karas: Myšė ir Stvalavičiai sudeginti iki pamatų", "1655 m. rugpjūtį, Maskvos valstybės ir Abiejų Tautų Respublikos karo metu, vaivados Aleksejaus Trubeckojaus būriai sunaikino du artimiausius Damaševičiams miestelius. Žemiau — aprašymas iš knygos „Pamiać“, įskaitant paties Trubeckojaus pranešimą carui."),
 'en': ("Trubetskoy's raid: the burning of Mysh and Stvolovichy (1655)", "The Muscovite–Polish-Lithuanian war: Mysh and Stvolovichy burned to the ground", "In August 1655, during the war between Muscovy and the Polish-Lithuanian Commonwealth, troops under Voivode Aleksey Trubetskoy destroyed the two small towns nearest to Damashevichy. Below is the account from the book “Pamiać”, including Trubetskoy's own report to the tsar."),
 'es': ("La incursión de Trubetskói: el incendio de Mysh y Stvolóvichi (1655)", "Guerra entre Moscovia y la Mancomunidad: Mysh y Stvolóvichi arrasadas", "En agosto de 1655, durante la guerra entre Moscovia y la Mancomunidad de Polonia-Lituania, las tropas del voivoda Alekséi Trubetskói destruyeron los dos pueblos más cercanos a Damashevichy. Abajo, el relato del libro «Pamiać», incluido el informe del propio Trubetskói al zar."),
 'de': ("Trubezkois Feldzug: Mysch und Stwolowitschi niedergebrannt (1655)", "Krieg Moskaus gegen Polen-Litauen: Mysch und Stwolowitschi bis auf den Grund zerstört", "Im August 1655, im Krieg des Moskauer Staates gegen Polen-Litauen, vernichteten Truppen des Wojewoden Alexei Trubezkoi die beiden Damaschewitschi am nächsten gelegenen Städtchen. Unten die Darstellung aus dem Buch „Pamiać“, einschließlich Trubezkois eigenem Bericht an den Zaren."),
 'fr': ("Le raid de Troubetskoï : Mych et Stvolovitchi incendiés (1655)", "Guerre de la Moscovie contre la République des Deux Nations : Mych et Stvolovitchi rasés", "En août 1655, pendant la guerre de la Moscovie contre la République des Deux Nations, les troupes du voïvode Alexeï Troubetskoï détruisirent les deux bourgs les plus proches de Damachevitchy. Ci-dessous, le récit du livre « Pamiać », y compris le rapport de Troubetskoï lui-même au tsar."),
 'ja': ("トルベツコイの遠征：ムィシとストヴォロヴィチの焼き討ち（1655年）", "モスクワ国家とポーランド・リトアニア共和国の戦争：ムィシとストヴォロヴィチが焼き尽くされる", "1655年8月、モスクワ国家とポーランド・リトアニア共和国の戦争のさなか、軍司令官アレクセイ・トルベツコイの部隊がダマシェヴィチに最も近い二つの町を壊滅させた。以下は『Pamiać』の記述で、トルベツコイ自身がツァーリに宛てた報告も含む。"),
 'zh': ("特鲁别茨科伊的进军：梅什与斯特沃洛维奇被焚（1655）", "莫斯科国与波兰—立陶宛联邦之战：梅什和斯特沃洛维奇被夷为平地", "1655年8月，在莫斯科国与波兰—立陶宛联邦的战争中，督军阿列克谢·特鲁别茨科伊的部队摧毁了离达马舍维奇最近的两座小镇。以下为《Pamiać》一书的记述，其中包括特鲁别茨科伊本人呈给沙皇的报告。"),
 'ar': ("حملة تروبيتسكوي: إحراق ميش وستفولوفيتشي (1655)", "حرب موسكو والكومنولث البولندي الليتواني: إحراق ميش وستفولوفيتشي حتى الأرض", "في أغسطس 1655، خلال الحرب بين دولة موسكو والكومنولث البولندي الليتواني، دمّرت قوات الحاكم العسكري أليكسي تروبيتسكوي أقرب بلدتين إلى داماشيفيتشي. وفيما يلي الرواية من كتاب «Pamiać»، ومنها تقرير تروبيتسكوي نفسه إلى القيصر."),
},
'maltyjskaje-kamandorstva': {
 'be': ("Мальтыйскае камандорства ў Стволавічах (1609–1795)", "Радзівілы, рыцары Мальтыйскага ордэна і касьцёл у Стволавічах", "Каля двух стагодзьдзяў суседнія Стволавічы былі цэнтрам камандорства Мальтыйскага ордэна, якім кіравалі Радзівілы. Год заснаваньня крыніцы падаюць па-рознаму: 1609 («Памяць») або 1616 («Nasze kościoły»)."),
 'ru': ("Мальтийское командорство в Стволовичах (1609–1795)", "Радзивиллы, рыцари Мальтийского ордена и костёл в Стволовичах", "Около двух столетий соседние Стволовичи были центром командорства Мальтийского ордена, которым руководили Радзивиллы. Год основания источники называют по-разному: 1609 («Памяць») или 1616 («Nasze kościoły»)."),
 'uk': ("Мальтійське командорство у Стволовичах (1609–1795)", "Радзивілли, лицарі Мальтійського ордену й костел у Стволовичах", "Близько двох століть сусідні Стволовичі були осередком командорства Мальтійського ордену, яким керували Радзивілли. Рік заснування джерела подають по-різному: 1609 («Памяць») або 1616 («Nasze kościoły»)."),
 'pl': ("Komandoria maltańska w Stwołowiczach (1609–1795)", "Radziwiłłowie, kawalerowie maltańscy i kościół w Stwołowiczach", "Przez blisko dwa stulecia sąsiednie Stwołowicze były siedzibą komandorii zakonu maltańskiego, którą kierowali Radziwiłłowie. Rok założenia źródła podają różnie: 1609 („Pamiać”) lub 1616 („Nasze kościoły”)."),
 'lt': ("Maltos ordino komandorija Stvalavičiuose (1609–1795)", "Radvilos, Maltos riteriai ir Stvalavičių bažnyčia", "Beveik du šimtmečius kaimyniniai Stvalavičiai buvo Maltos ordino komandorijos, kuriai vadovavo Radvilos, centras. Įkūrimo metus šaltiniai nurodo skirtingai: 1609 („Pamiać“) arba 1616 („Nasze kościoły“)."),
 'en': ("The Maltese commandery in Stvolovichy (1609–1795)", "The Radziwiłłs, the Knights of Malta and the church in Stvolovichy", "For almost two centuries neighbouring Stvolovichy was the seat of a commandery of the Order of Malta, headed by the Radziwiłłs. Sources differ on the founding year: 1609 (“Pamiać”) or 1616 (“Nasze kościoły”)."),
 'es': ("La encomienda de Malta en Stvolóvichi (1609–1795)", "Los Radziwiłł, los caballeros de Malta y la iglesia de Stvolóvichi", "Durante casi dos siglos, la vecina Stvolóvichi fue sede de una encomienda de la Orden de Malta dirigida por los Radziwiłł. Las fuentes discrepan sobre el año de fundación: 1609 («Pamiać») o 1616 («Nasze kościoły»)."),
 'de': ("Die Malteserkommende in Stwolowitschi (1609–1795)", "Die Radziwiłł, die Malteserritter und die Kirche in Stwolowitschi", "Fast zwei Jahrhunderte lang war das benachbarte Stwolowitschi Sitz einer Kommende des Malteserordens unter Führung der Radziwiłł. Das Gründungsjahr geben die Quellen unterschiedlich an: 1609 („Pamiać“) oder 1616 („Nasze kościoły“)."),
 'fr': ("La commanderie de Malte à Stvolovitchi (1609–1795)", "Les Radziwiłł, les chevaliers de Malte et l'église de Stvolovitchi", "Pendant près de deux siècles, le bourg voisin de Stvolovitchi fut le siège d'une commanderie de l'ordre de Malte dirigée par les Radziwiłł. Les sources divergent sur l'année de fondation : 1609 (« Pamiać ») ou 1616 (« Nasze kościoły »)."),
 'ja': ("ストヴォロヴィチのマルタ騎士団管区（1609–1795年）", "ラジヴィウ家、マルタ騎士団とストヴォロヴィチの教会", "隣町ストヴォロヴィチは約2世紀にわたり、ラジヴィウ家が率いるマルタ騎士団管区の所在地だった。創設年は資料により異なり、1609年（『Pamiać』）または1616年（『Nasze kościoły』）とされる。"),
 'zh': ("斯特沃洛维奇的马耳他骑士团分团（1609–1795）", "拉济维乌家族、马耳他骑士与斯特沃洛维奇的教堂", "近两个世纪里，邻近的斯特沃洛维奇是由拉济维乌家族主持的马耳他骑士团分团驻地。关于创立年份，各资料说法不一：1609年（《Pamiać》）或1616年（《Nasze kościoły》）。"),
 'ar': ("قيادة فرسان مالطا في ستفولوفيتشي (1609–1795)", "آل رادزيويل وفرسان مالطا وكنيسة ستفولوفيتشي", "طوال قرنين تقريبًا كانت ستفولوفيتشي المجاورة مقرّ قيادة لفرسان مالطا يرأسها آل رادزيويل. وتختلف المصادر في سنة التأسيس: 1609 («Pamiać») أو 1616 («Nasze kościoły»)."),
},
'1769-1771-barskaja-kanfederacyja': {
 'be': ("Барская канфедэрацыя: баі пад Мышшу і ў Стволавічах (1769–1771)", "Канфедэраты супраць каралеўскіх і царскіх войскаў; Сувораў разбівае гетмана Агінскага", "Барская канфедэрацыя — паўстаньне шляхты Рэчы Паспалітай супраць расейскага ўплыву — двойчы прайшла праз ваколіцы Дамашэвічаў: у 1769 г. пад Мышшу і ў 1771 г. у Стволавічах."),
 'ru': ("Барская конфедерация: бои под Мышью и в Стволовичах (1769–1771)", "Конфедераты против королевских и царских войск; Суворов разбивает гетмана Огинского", "Барская конфедерация — восстание шляхты Речи Посполитой против российского влияния — дважды прошла через окрестности Домашевичей: в 1769 г. под Мышью и в 1771 г. в Стволовичах."),
 'uk': ("Барська конфедерація: бої під Мишшю і у Стволовичах (1769–1771)", "Конфедерати проти королівських і царських військ; Суворов розбиває гетьмана Огінського", "Барська конфедерація — повстання шляхти Речі Посполитої проти російського впливу — двічі пройшла околицями Дамашевичів: 1769 р. під Мишшю і 1771 р. у Стволовичах."),
 'pl': ("Konfederacja barska: walki pod Myszą i w Stwołowiczach (1769–1771)", "Konfederaci przeciw wojskom królewskim i carskim; Suworow rozbija hetmana Ogińskiego", "Konfederacja barska — zryw szlachty Rzeczypospolitej przeciw wpływom rosyjskim — dwukrotnie przeszła przez okolice Domaszewicz: w 1769 r. pod Myszą i w 1771 r. w Stwołowiczach."),
 'lt': ("Baro konfederacija: kautynės prie Myšės ir Stvalavičiuose (1769–1771)", "Konfederatai prieš karaliaus ir caro kariuomenę; Suvorovas sumuša etmoną Oginskį", "Baro konfederacija — Respublikos bajorų sukilimas prieš Rusijos įtaką — du kartus palietė Damaševičių apylinkes: 1769 m. prie Myšės ir 1771 m. Stvalavičiuose."),
 'en': ("The Bar Confederation: fighting at Mysh and Stvolovichy (1769–1771)", "Confederates against royal and tsarist troops; Suvorov defeats Hetman Ogiński", "The Bar Confederation — a rising of the Commonwealth's nobility against Russian domination — twice reached the area around Damashevichy: at Mysh in 1769 and at Stvolovichy in 1771."),
 'es': ("La Confederación de Bar: combates en Mysh y Stvolóvichi (1769–1771)", "Confederados contra tropas reales y zaristas; Suvórov derrota al hetman Ogiński", "La Confederación de Bar, levantamiento de la nobleza de la Mancomunidad contra el dominio ruso, pasó dos veces por los alrededores de Damashevichy: en Mysh en 1769 y en Stvolóvichi en 1771."),
 'de': ("Die Konföderation von Bar: Kämpfe bei Mysch und Stwolowitschi (1769–1771)", "Konföderierte gegen königliche und zaristische Truppen; Suworow schlägt Hetman Ogiński", "Die Konföderation von Bar – ein Aufstand des Adels der Rzeczpospolita gegen die russische Vorherrschaft – erreichte zweimal die Gegend um Damaschewitschi: 1769 bei Mysch und 1771 bei Stwolowitschi."),
 'fr': ("La Confédération de Bar : combats à Mych et à Stvolovitchi (1769–1771)", "Confédérés contre troupes royales et tsaristes ; Souvorov bat l'hetman Ogiński", "La Confédération de Bar — soulèvement de la noblesse de la République contre la domination russe — atteignit deux fois les environs de Damachevitchy : à Mych en 1769 et à Stvolovitchi en 1771."),
 'ja': ("バール連盟：ムィシとストヴォロヴィチの戦い（1769–1771年）", "連盟派と国王軍・ロシア軍の戦い、スヴォーロフがオギンスキ大ヘトマンを破る", "ロシアの支配に対する共和国シュラフタの蜂起であるバール連盟は、ダマシェヴィチ周辺に二度及んだ。1769年のムィシ近郊と1771年のストヴォロヴィチである。"),
 'zh': ("巴尔联盟：梅什与斯特沃洛维奇之战（1769–1771）", "联盟军对抗国王与沙皇军队；苏沃洛夫击败奥金斯基统帅", "巴尔联盟是联邦贵族反抗俄国控制的起义，曾两度波及达马舍维奇周边：1769年在梅什附近，1771年在斯特沃洛维奇。"),
 'ar': ("كونفدرالية بار: معارك ميش وستفولوفيتشي (1769–1771)", "الكونفدراليون ضد القوات الملكية والقيصرية؛ سوفوروف يهزم الهتمان أوغينسكي", "مرّت كونفدرالية بار — انتفاضة نبلاء الكومنولث على الهيمنة الروسية — مرتين بمحيط داماشيفيتشي: قرب ميش عام 1769 وفي ستفولوفيتشي عام 1771."),
},
'baranavichy-chyhunka': {
 'be': ("Баранавічы: ад вёскі да чыгуначнага горада", "Ад шведаў 1706 г. да 25 000 жыхароў у 1912 г.", "Баранавічы, сёньня раённы цэнтар, доўга былі звычайнай вёскай. Горад вырас з чыгуначнай станцыі, адкрытай у 1871 г., — і ўжо праз 40 гадоў меў 25 000 жыхароў."),
 'ru': ("Барановичи: от деревни до железнодорожного города", "От шведов 1706 г. до 25 000 жителей в 1912 г.", "Барановичи, ныне районный центр, долго были обычной деревней. Город вырос из железнодорожной станции, открытой в 1871 г., — и уже через 40 лет имел 25 000 жителей."),
 'uk': ("Барановичі: від села до залізничного міста", "Від шведів 1706 р. до 25 000 мешканців 1912 р.", "Барановичі, нині районний центр, довго були звичайним селом. Місто виросло із залізничної станції, відкритої 1871 р., — і вже за 40 років мало 25 000 мешканців."),
 'pl': ("Baranowicze: od wsi do miasta kolejarzy", "Od Szwedów w 1706 r. do 25 000 mieszkańców w 1912 r.", "Baranowicze, dziś ośrodek rejonu, długo były zwykłą wsią. Miasto wyrosło ze stacji kolejowej otwartej w 1871 r. — i już po 40 latach liczyło 25 000 mieszkańców."),
 'lt': ("Baranovičiai: nuo kaimo iki geležinkeliečių miesto", "Nuo švedų 1706 m. iki 25 000 gyventojų 1912 m.", "Baranovičiai, dabar rajono centras, ilgai buvo paprastas kaimas. Miestas išaugo iš 1871 m. atidarytos geležinkelio stoties ir jau po 40 metų turėjo 25 000 gyventojų."),
 'en': ("Baranavichy: from a village to a railway town", "From the Swedes in 1706 to 25,000 inhabitants in 1912", "Baranavichy, now a district centre, was long an ordinary village. The town grew out of the railway station opened in 1871 — and within 40 years it had 25,000 inhabitants."),
 'es': ("Baránavichy: de aldea a ciudad ferroviaria", "De los suecos en 1706 a 25 000 habitantes en 1912", "Baránavichy, hoy capital de distrito, fue durante mucho tiempo una aldea corriente. La ciudad nació de la estación de ferrocarril abierta en 1871 y en solo 40 años alcanzó los 25 000 habitantes."),
 'de': ("Baranowitschi: vom Dorf zur Eisenbahnerstadt", "Von den Schweden 1706 bis zu 25 000 Einwohnern 1912", "Baranowitschi, heute Bezirkszentrum, war lange ein gewöhnliches Dorf. Die Stadt wuchs aus dem 1871 eröffneten Bahnhof – und hatte schon 40 Jahre später 25 000 Einwohner."),
 'fr': ("Baranavitchy : du village à la ville de cheminots", "Des Suédois en 1706 aux 25 000 habitants de 1912", "Baranavitchy, aujourd'hui chef-lieu de district, fut longtemps un simple village. La ville est née de la gare ouverte en 1871 — et comptait déjà 25 000 habitants 40 ans plus tard."),
 'ja': ("バラナヴィチ：村から鉄道の町へ", "1706年のスウェーデン軍から1912年の人口2万5千人まで", "現在は地区の中心であるバラナヴィチは、長いあいだ普通の村だった。町は1871年に開業した鉄道駅から発展し、40年後には人口2万5千人に達した。"),
 'zh': ("巴拉诺维奇：从村庄到铁路城镇", "从1706年的瑞典军队到1912年的两万五千居民", "巴拉诺维奇如今是区中心，但长期只是一个普通村庄。城镇由1871年开通的火车站发展而来，四十年后已有两万五千居民。"),
 'ar': ("بارانافيتشي: من قرية إلى مدينة سكك حديدية", "من السويديين عام 1706 إلى 25 ألف نسمة عام 1912", "ظلّت بارانافيتشي، وهي اليوم مركز ناحية، قرية عادية زمنًا طويلًا. ونشأت المدينة من محطة السكك الحديدية التي افتُتحت عام 1871، وبعد 40 عامًا فقط بلغ عدد سكانها 25 ألفًا."),
},
'1915-1918-front': {
 'be': ("Першая сусьветная вайна: фронт каля Дамашэвічаў (1915–1918)", "Штаб нямецкай дывізіі ў сядзібе і бітва каля Стволавіч 13 чэрвеня 1916 г.", "Восеньню 1915 г. фронт спыніўся каля Баранавіч, і Дамашэвічы на тры гады апынуліся за нямецкай лініяй фронту. Здымкі сядзібы і вёскі гэтага часу — на старонцы [Фота](/foto/) і ў картцы [Bundesarchiv, MSG 2/7780](/dakumenty/bundesarchiv/)."),
 'ru': ("Первая мировая война: фронт у Домашевичей (1915–1918)", "Штаб немецкой дивизии в усадьбе и бой у Стволовичей 13 июня 1916 г.", "Осенью 1915 г. фронт остановился у Барановичей, и Домашевичи на три года оказались за немецкой линией фронта. Снимки усадьбы и деревни этого времени — на странице [Фото](/foto/) и в карточке [Bundesarchiv, MSG 2/7780](/dakumenty/bundesarchiv/)."),
 'uk': ("Перша світова війна: фронт біля Дамашевичів (1915–1918)", "Штаб німецької дивізії в садибі й бій біля Стволовичів 13 червня 1916 р.", "Восени 1915 р. фронт зупинився біля Барановичів, і Дамашевичі на три роки опинилися за німецькою лінією фронту. Знімки садиби й села цього часу — на сторінці [Фото](/foto/) і в картці [Bundesarchiv, MSG 2/7780](/dakumenty/bundesarchiv/)."),
 'pl': ("I wojna światowa: front pod Domaszewiczami (1915–1918)", "Sztab dywizji niemieckiej we dworze i bitwa pod Stwołowiczami 13 czerwca 1916 r.", "Jesienią 1915 r. front zatrzymał się pod Baranowiczami i Domaszewicze na trzy lata znalazły się za niemiecką linią frontu. Zdjęcia dworu i wsi z tego czasu — na stronie [Zdjęcia](/foto/) i w karcie [Bundesarchiv, MSG 2/7780](/dakumenty/bundesarchiv/)."),
 'lt': ("Pirmasis pasaulinis karas: frontas prie Damaševičių (1915–1918)", "Vokiečių divizijos štabas dvare ir mūšis prie Stvalavičių 1916 m. birželio 13 d.", "1915 m. rudenį frontas sustojo prie Baranovičių, ir Damaševičiai trejus metus atsidūrė už vokiečių fronto linijos. To meto dvaro ir kaimo nuotraukos — puslapyje [Nuotraukos](/foto/) ir kortelėje [Bundesarchiv, MSG 2/7780](/dakumenty/bundesarchiv/)."),
 'en': ("The First World War: the front near Damashevichy (1915–1918)", "A German divisional staff in the manor and the battle near Stvolovichy on 13 June 1916", "In autumn 1915 the front came to a halt near Baranavichy, and for three years Damashevichy lay behind the German line. Photos of the manor and the village from this period are on the [Photos](/foto/) page and in the [Bundesarchiv, MSG 2/7780](/dakumenty/bundesarchiv/) entry."),
 'es': ("La Primera Guerra Mundial: el frente junto a Damashevichy (1915–1918)", "Un estado mayor de división alemán en la mansión y la batalla junto a Stvolóvichi del 13 de junio de 1916", "En otoño de 1915 el frente se detuvo cerca de Baránavichy, y durante tres años Damashevichy quedó tras la línea alemana. Las fotos de la finca y la aldea de esa época están en la página [Fotos](/foto/) y en la ficha [Bundesarchiv, MSG 2/7780](/dakumenty/bundesarchiv/)."),
 'de': ("Der Erste Weltkrieg: die Front bei Damaschewitschi (1915–1918)", "Ein deutscher Divisionsstab im Gutshaus und die Schlacht bei Stwolowitschi am 13. Juni 1916", "Im Herbst 1915 kam die Front bei Baranowitschi zum Stehen, und Damaschewitschi lag drei Jahre lang hinter der deutschen Linie. Fotos von Gutshof und Dorf aus dieser Zeit stehen auf der Seite [Fotos](/foto/) und im Eintrag [Bundesarchiv, MSG 2/7780](/dakumenty/bundesarchiv/)."),
 'fr': ("La Première Guerre mondiale : le front près de Damachevitchy (1915–1918)", "Un état-major de division allemand au manoir et la bataille près de Stvolovitchi le 13 juin 1916", "À l'automne 1915, le front s'arrêta près de Baranavitchy, et pendant trois ans Damachevitchy se trouva derrière la ligne allemande. Les photos du manoir et du village de cette période sont sur la page [Photos](/foto/) et dans la fiche [Bundesarchiv, MSG 2/7780](/dakumenty/bundesarchiv/)."),
 'ja': ("第一次世界大戦：ダマシェヴィチ付近の前線（1915–1918年）", "屋敷に置かれたドイツ師団司令部と1916年6月13日のストヴォロヴィチ付近の戦い", "1915年秋、前線はバラナヴィチ付近で止まり、ダマシェヴィチは3年間ドイツ軍戦線の後方となった。当時の屋敷と村の写真は[写真](/foto/)のページと[Bundesarchiv, MSG 2/7780](/dakumenty/bundesarchiv/)の項にある。"),
 'zh': ("第一次世界大战：达马舍维奇附近的前线（1915–1918）", "庄园里的德军师部与1916年6月13日斯特沃洛维奇附近的战斗", "1915年秋，前线在巴拉诺维奇附近停滞，达马舍维奇在三年间处于德军防线后方。这一时期庄园和村庄的照片见[照片](/foto/)页面及[Bundesarchiv, MSG 2/7780](/dakumenty/bundesarchiv/)条目。"),
 'ar': ("الحرب العالمية الأولى: الجبهة قرب داماشيفيتشي (1915–1918)", "قيادة فرقة ألمانية في القصر ومعركة ستفولوفيتشي في 13 يونيو 1916", "في خريف 1915 توقفت الجبهة قرب بارانافيتشي، فبقيت داماشيفيتشي ثلاث سنوات خلف الخط الألماني. وصور القصر والقرية من تلك الفترة في صفحة [الصور](/foto/) وفي بطاقة [Bundesarchiv, MSG 2/7780](/dakumenty/bundesarchiv/)."),
},
'1941-1945-vajna': {
 'be': ("Другая сусьветная вайна ў ваколіцах Дамашэвічаў (1941–1945)", "Нямецкі кантроль, партызаны і падпольшчыкі на чыгунцы, ахвяры вайны", "Ад канца чэрвеня 1941 да ліпеня 1944 г. край быў пад кантролем нямецкай улады. Чыгунка праз Дамашэвічы стала месцам дывэрсій, а вайна забрала жыцьці дзясяткаў вяскоўцаў і амаль усіх яўрэяў суседняй Новай Мышы."),
 'ru': ("Вторая мировая война в окрестностях Домашевичей (1941–1945)", "Немецкий контроль, партизаны и подпольщики на железной дороге, жертвы войны", "С конца июня 1941 до июля 1944 г. край был под контролем немецкой власти. Железная дорога через Домашевичи стала местом диверсий, а война унесла жизни десятков жителей деревни и почти всех евреев соседней Новой Мыши."),
 'uk': ("Друга світова війна в околицях Дамашевичів (1941–1945)", "Німецький контроль, партизани й підпільники на залізниці, жертви війни", "Від кінця червня 1941 до липня 1944 р. край був під контролем німецької влади. Залізниця через Дамашевичі стала місцем диверсій, а війна забрала життя десятків мешканців села й майже всіх євреїв сусідньої Нової Миші."),
 'pl': ("II wojna światowa w okolicy Domaszewicz (1941–1945)", "Kontrola niemiecka, partyzanci i konspiratorzy na kolei, ofiary wojny", "Od końca czerwca 1941 do lipca 1944 r. kraj był pod kontrolą władzy niemieckiej. Linia kolejowa przez Domaszewicze stała się miejscem dywersji, a wojna zabrała życie kilkudziesięciu mieszkańców wsi i niemal wszystkich Żydów z sąsiedniej Nowej Myszy."),
 'lt': ("Antrasis pasaulinis karas Damaševičių apylinkėse (1941–1945)", "Vokiečių kontrolė, partizanai ir pogrindininkai geležinkelyje, karo aukos", "Nuo 1941 m. birželio pabaigos iki 1944 m. liepos kraštas buvo vokiečių valdžios kontrolėje. Geležinkelis per Damaševičius tapo diversijų vieta, o karas nusinešė dešimčių kaimo gyventojų ir beveik visų kaimyninės Naujosios Myšės žydų gyvybes."),
 'en': ("The Second World War around Damashevichy (1941–1945)", "German control, partisans and underground fighters on the railway, the victims of the war", "From late June 1941 until July 1944 the region was under German control. The railway through Damashevichy became a target of sabotage, and the war took the lives of dozens of villagers and of almost all the Jews of neighbouring Novaya Mysh."),
 'es': ("La Segunda Guerra Mundial en los alrededores de Damashevichy (1941–1945)", "Control alemán, partisanos y clandestinos en el ferrocarril, víctimas de la guerra", "Desde finales de junio de 1941 hasta julio de 1944 la región estuvo bajo control alemán. El ferrocarril que pasa por Damashevichy fue blanco de sabotajes, y la guerra costó la vida a decenas de vecinos y a casi todos los judíos de la vecina Novaya Mysh."),
 'de': ("Der Zweite Weltkrieg in der Umgebung von Damaschewitschi (1941–1945)", "Deutsche Kontrolle, Partisanen und Untergrundkämpfer an der Bahn, Opfer des Krieges", "Von Ende Juni 1941 bis Juli 1944 stand die Gegend unter deutscher Kontrolle. Die Bahnlinie durch Damaschewitschi wurde Ziel von Sabotage, und der Krieg kostete Dutzende Dorfbewohner und fast alle Juden des benachbarten Nowaja Mysch das Leben."),
 'fr': ("La Seconde Guerre mondiale autour de Damachevitchy (1941–1945)", "Contrôle allemand, partisans et résistants sur la voie ferrée, victimes de la guerre", "De fin juin 1941 à juillet 1944, la région fut sous contrôle allemand. La voie ferrée traversant Damachevitchy devint une cible de sabotages, et la guerre coûta la vie à des dizaines de villageois et à presque tous les Juifs de Novaïa Mych, toute proche."),
 'ja': ("ダマシェヴィチ周辺の第二次世界大戦（1941–1945年）", "ドイツの支配、鉄道でのパルチザンと地下組織、戦争の犠牲者", "1941年6月末から1944年7月まで、この地方はドイツの支配下にあった。ダマシェヴィチを通る鉄道は破壊工作の標的となり、戦争は村人数十人と隣町ノヴァヤ・ムィシのほぼすべてのユダヤ人の命を奪った。"),
 'zh': ("达马舍维奇周边的第二次世界大战（1941–1945）", "德国控制、铁路上的游击队与地下工作者、战争的受难者", "从1941年6月底到1944年7月，该地区处于德国控制之下。穿过达马舍维奇的铁路成为破坏行动的目标，战争夺去了数十名村民以及邻近新梅什几乎所有犹太人的生命。"),
 'ar': ("الحرب العالمية الثانية في محيط داماشيفيتشي (1941–1945)", "السيطرة الألمانية، والأنصار والعاملون السريون على السكة الحديدية، وضحايا الحرب", "من أواخر يونيو 1941 حتى يوليو 1944 كانت المنطقة تحت السيطرة الألمانية. وصارت السكة الحديدية المارّة بداماشيفيتشي هدفًا لأعمال التخريب، وأودت الحرب بحياة عشرات من أهل القرية وبحياة جميع يهود نوفايا ميش المجاورة تقريبًا."),
},
}

# Кароткія тэксты для храналёгіі (доўгія апісаньні перанесеныя ў артыкулы)
SHORT = {
1655.66: {
 'be': "Ваяводы князя Трубяцкога забіваюць жыхароў, бяруць палонных і спальваюць дашчэнту Мыш, а потым Стволавічы.",
 'ru': "Воеводы князя Трубецкого убивают жителей, берут пленных и сжигают дотла Мышь, а затем Стволовичи.",
 'uk': "Воєводи князя Трубецького вбивають мешканців, беруть полонених і спалюють дотла Миш, а потім Стволовичі.",
 'pl': "Wojewodowie kniazia Trubeckiego zabijają mieszkańców, biorą jeńców i palą doszczętnie Mysz, a potem Stwołowicze.",
 'lt': "Kunigaikščio Trubeckojaus vaivados žudo gyventojus, ima belaisvius ir sudegina iki pamatų Myšę, o paskui Stvalavičius.",
 'en': "Prince Trubetskoy's commanders kill the inhabitants, take prisoners and burn Mysh, then Stvolovichy, to the ground.",
 'es': "Los voivodas del príncipe Trubetskói matan a los vecinos, toman prisioneros y arrasan Mysh y después Stvolóvichi.",
 'de': "Die Wojewoden des Fürsten Trubezkoi töten die Einwohner, nehmen Gefangene und brennen Mysch und danach Stwolowitschi nieder.",
 'fr': "Les voïvodes du prince Troubetskoï tuent les habitants, font des prisonniers et rasent Mych, puis Stvolovitchi.",
 'ja': "トルベツコイ公の部隊が住民を殺し、捕虜を取り、ムィシ、続いてストヴォロヴィチを焼き尽くす。",
 'zh': "特鲁别茨科伊公爵的督军杀戮居民、掳走俘虏，将梅什和随后的斯特沃洛维奇焚为平地。",
 'ar': "يقتل قادة الأمير تروبيتسكوي السكان ويأخذون الأسرى ويحرقون ميش ثم ستفولوفيتشي حتى الأرض."},
1771.7: {
 'be': "Барская канфедэрацыя: Сувораў начной атакай разбівае ў Стволавічах 4-тысячнае войска гетмана Міхала Казіміра Агінскага.",
 'ru': "Барская конфедерация: Суворов ночной атакой разбивает в Стволовичах 4-тысячное войско гетмана Михаила Казимира Огинского.",
 'uk': "Барська конфедерація: Суворов нічною атакою розбиває у Стволовичах 4-тисячне військо гетьмана Михайла Казимира Огінського.",
 'pl': "Konfederacja barska: Suworow nocnym atakiem rozbija w Stwołowiczach 4-tysięczne wojsko hetmana Michała Kazimierza Ogińskiego.",
 'lt': "Baro konfederacija: Suvorovas naktine ataka Stvalavičiuose sumuša 4 tūkstančių etmono Mykolo Kazimiero Oginskio kariuomenę.",
 'en': "Bar Confederation: in a night attack at Stvolovichy, Suvorov routs the 4,000-strong army of Hetman Michał Kazimierz Ogiński.",
 'es': "Confederación de Bar: con un ataque nocturno en Stvolóvichi, Suvórov derrota al ejército de 4000 hombres del hetman Michał Kazimierz Ogiński.",
 'de': "Konföderation von Bar: Mit einem Nachtangriff schlägt Suworow bei Stwolowitschi das 4000 Mann starke Heer des Hetmans Michał Kazimierz Ogiński.",
 'fr': "Confédération de Bar : par une attaque de nuit à Stvolovitchi, Souvorov écrase l'armée de 4 000 hommes de l'hetman Michał Kazimierz Ogiński.",
 'ja': "バール連盟：スヴォーロフが夜襲でストヴォロヴィチのミハウ・カジミェシュ・オギンスキ大ヘトマンの4千の軍を破る。",
 'zh': "巴尔联盟：苏沃洛夫在斯特沃洛维奇以夜袭击溃统帅米哈乌·卡齐米日·奥金斯基的四千人军队。",
 'ar': "كونفدرالية بار: يهزم سوفوروف في هجوم ليلي على ستفولوفيتشي جيش الهتمان ميخاو كازيمييج أوغينسكي البالغ 4000 رجل."},
}

def link(l, slug):
    t = A[slug][l][0]
    return f'[{G[l][2]}: {t}](/padzei/{slug}/)'

def index(l):
    return G[l][0], G[l][1]

def article(l, slug, items, extras):
    """items: {key: (y, title, text, src)} — поўныя тэксты з храналёгіі; extras: {імя: markdown}"""
    t, d, intro = A[slug][l]
    _, _, ks, ex = next(a for a in ART if a[0] == slug)
    body = intro + '\n'
    for k in ks:
        y, tt, txt, s = items[k]
        body += f'\n## {y} — {tt}\n\n{txt}\n\n{{{{< src >}}}}{s}{{{{< /src >}}}}\n'
    for e in ex:
        body += '\n' + extras[e] + '\n'
    return t, d, body
