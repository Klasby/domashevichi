# Падзеі ў акрузе (scope="a") паводле кнігі «Памяць» (2000): татары 1506, паход Трубяцкога 1655, шведы 1706, бітва каля Стволавіч 1771
from tr_extra import src as _src
IMG = '/img/stvalavichy-1771-mahila-khata.jpg'
PAGES = {1506.6: "41–42", 1655.66: "45–46", 1706.2: "43", 1771.7: "43–44"}
Q1655 = "«...и пришли к городку Мыше августа 31 день и ... литовских людей, которых застали, побили и языков взяли многих людей и городок Мыш выжгли и совсем разорили без остатку. Да товарищи ж, государь, мои... заходили к городку Столовичам и литовских людей, которых в Столовичах застали, побили и поимали и городок Столовичи высекли и выжгли и совсем разорили без остатку...»"

T = {
'be': [
 (1506.6, "Жнівень 1506", "Падчас набегу крымскіх татар атрад паноў Юрыя і Андрэя Неміровічаў з войска Вялікага Княства Літоўскага разбівае пад Гарадзішчам адзін з татарскіх атрадаў і бярэ ў палон 6 татар. Неўзабаве войска праходзіць праз Пікалдзь і каля Палонкі (цяпер Паланэчка) разбівае каля 500 татар; рашаючая бітва адбываецца пад Клецкам."),
 (1655.66, "30–31 жніўня 1655", "Вайна Масквы з Рэччу Паспалітай. Паводле загаду цара «людей побивать и в полон имать и со всем без остатку разорять» ваяводы князя Аляксея Трубяцкога — князь Юрый Даўгарукаў і Сямён Ізмайлаў — 31 жніўня прыходзяць у мястэчка Мыш, забіваюць жыхароў, бяруць палонных і спальваюць Мыш, а потым тое ж робяць са Стволавічамі. З данясеньня Трубяцкога цару: "+Q1655+" З палонных пакінулі 32 «лепшых», астатніх загадалі пасекчы."),
 (1706.2, "Сакавік 1706", "Паўночная вайна. Шведскія палкі барона Крэйца, узяўшы Слонім, ідуць на Ляхавічы і Нясвіж і спыняюцца каля вёскі Баранавічы. Паводле кнігі, сам Крэйц пазней пісаў, што «мясцовае насельніцтва аказала моцнае супраціўленне і вымусіла яго адступіць»."),
 (1771.7, "1771", "Барская канфедэрацыя. 30 жніўня харугвы вялікага гетмана літоўскага Міхала Казіміра Агінскага атакуюць царскі полк каля Стволавіч: камандзір Албычаў забіты, каля 500 чалавек трапляюць у палон. Неўзабаве Аляксандр Сувораў з атрадам каля 800 чалавек начной атакай разбівае ў Стволавічах 4-тысячнае войска Агінскага: той губляе ўсю артылерыю (12 гармат), абоз, 300 палоннымі і 511 забітымі; страты Суворава — 8 забітых і 80 параненых. Хата ў Стволавічах стаіць на месцы пахаваньня воінаў, загінулых у 1771 г."),
],
'ru': [
 (1506.6, "Август 1506", "Во время набега крымских татар отряд панов Юрия и Андрея Немировичей из войска Великого княжества Литовского разбивает под Городищем один из татарских отрядов и берёт в плен 6 татар. Вскоре войско проходит через Пикалдь и у Полонки (ныне Полонечка) разбивает около 500 татар; решающая битва происходит под Клецком."),
 (1655.66, "30–31 августа 1655", "Война Москвы с Речью Посполитой. По приказу царя «людей побивать и в полон имать и со всем без остатку разорять» воеводы князя Алексея Трубецкого — князь Юрий Долгоруков и Семён Измайлов — 31 августа приходят в местечко Мышь, убивают жителей, берут пленных и сжигают Мышь, а затем то же делают со Стволовичами. Из донесения Трубецкого царю: "+Q1655+" Из пленных оставили 32 «лучших», остальных велели посечь."),
 (1706.2, "Март 1706", "Северная война. Шведские полки барона Крейца, взяв Слоним, идут на Ляховичи и Несвиж и останавливаются у деревни Барановичи. По книге, сам Крейц позже писал, что местное население оказало сильное сопротивление и вынудило его отступить."),
 (1771.7, "1771", "Барская конфедерация. 30 августа хоругви великого гетмана литовского Михаила Казимира Огинского атакуют царский полк у Стволовичей: командир Албычев убит, около 500 человек попадают в плен. Вскоре Александр Суворов с отрядом около 800 человек ночной атакой разбивает в Стволовичах 4-тысячное войско Огинского: тот теряет всю артиллерию (12 орудий), обоз, 300 человек пленными и 511 убитыми; потери Суворова — 8 убитых и 80 раненых. Хата в Стволовичах стоит на месте захоронения воинов, погибших в 1771 г."),
],
'uk': [
 (1506.6, "Серпень 1506", "Під час набігу кримських татар загін панів Юрія та Андрія Немировичів з війська Великого князівства Литовського розбиває під Городищем один із татарських загонів і бере в полон 6 татар. Незабаром військо проходить через Пікалдь і біля Полонки (тепер Полонечка) розбиває близько 500 татар; вирішальна битва відбувається під Клецьком."),
 (1655.66, "30–31 серпня 1655", "Війна Москви з Річчю Посполитою. За наказом царя «людей побивать и в полон имать и со всем без остатку разорять» воєводи князя Олексія Трубецького — князь Юрій Долгоруков і Семен Ізмайлов — 31 серпня приходять до містечка Миш, убивають мешканців, беруть полонених і спалюють Миш, а потім те саме роблять зі Стволовичами. З донесення Трубецького цареві: "+Q1655+" З полонених залишили 32 «кращих», решту наказали посікти."),
 (1706.2, "Березень 1706", "Північна війна. Шведські полки барона Крейца, взявши Слонім, ідуть на Ляховичі й Несвіж і зупиняються біля села Барановичі. За книжкою, сам Крейц пізніше писав, що місцеве населення чинило сильний опір і змусило його відступити."),
 (1771.7, "1771", "Барська конфедерація. 30 серпня хоругви великого гетьмана литовського Михайла Казимира Огінського атакують царський полк біля Стволовичів: командира Албичева вбито, близько 500 осіб потрапляють у полон. Незабаром Олександр Суворов із загоном близько 800 осіб нічною атакою розбиває в Стволовичах 4-тисячне військо Огінського: той втрачає всю артилерію (12 гармат), обоз, 300 полоненими і 511 убитими; втрати Суворова — 8 убитих і 80 поранених. Хата в Стволовичах стоїть на місці поховання воїнів, загиблих у 1771 р."),
],
'pl': [
 (1506.6, "Sierpień 1506", "Podczas najazdu Tatarów krymskich oddział panów Jerzego i Andrzeja Niemirowiczów z wojska Wielkiego Księstwa Litewskiego rozbija pod Horodyszczem jeden z oddziałów tatarskich i bierze do niewoli 6 Tatarów. Wkrótce wojsko przechodzi przez Iszkołdź i pod Połonką (dziś Połoneczka) rozbija około 500 Tatarów; decydująca bitwa rozgrywa się pod Kleckiem."),
 (1655.66, "30–31 sierpnia 1655", "Wojna Moskwy z Rzecząpospolitą. Na rozkaz cara, by „ludzi bić, brać w niewolę i wszystko bez reszty pustoszyć”, wojewodowie kniazia Aleksego Trubeckiego — kniaź Jurij Dołgorukow i Siemion Izmaiłow — 31 sierpnia przychodzą do miasteczka Mysz, zabijają mieszkańców, biorą jeńców i palą Mysz, a potem to samo robią ze Stołowiczami. Z raportu Trubeckiego do cara: "+Q1655+" Z jeńców zostawiono 32 „najlepszych”, resztę kazano wysiec."),
 (1706.2, "Marzec 1706", "Wojna północna. Szwedzkie pułki barona Kreutza po zdobyciu Słonimia idą na Lachowicze i Nieśwież i zatrzymują się koło wsi Baranowicze. Według książki sam Kreutz pisał później, że miejscowa ludność stawiła silny opór i zmusiła go do odwrotu."),
 (1771.7, "1771", "Konfederacja barska. 30 sierpnia chorągwie hetmana wielkiego litewskiego Michała Kazimierza Ogińskiego atakują pułk carski koło Stołowicz: dowódca Ałbyczew ginie, około 500 ludzi trafia do niewoli. Wkrótce Aleksander Suworow z oddziałem około 800 ludzi nocnym atakiem rozbija w Stołowiczach 4-tysięczne wojsko Ogińskiego: ten traci całą artylerię (12 dział), tabory, 300 jeńców i 511 zabitych; straty Suworowa — 8 zabitych i 80 rannych. Chata w Stołowiczach stoi na miejscu pochówku żołnierzy poległych w 1771 r."),
],
'lt': [
 (1506.6, "1506 m. rugpjūtis", "Krymo totorių antpuolio metu Lietuvos Didžiosios Kunigaikštystės kariuomenės ponų Jurgio ir Andriaus Nemirovičių būrys prie Haradzišcos sumuša vieną totorių būrį ir paima į nelaisvę 6 totorius. Netrukus kariuomenė pereina per Iškoldį ir prie Palonkos (dabar Palonečka) sumuša apie 500 totorių; lemiamas mūšis vyksta prie Klecko."),
 (1655.66, "1655 m. rugpjūčio 30–31 d.", "Maskvos karas su Abiejų Tautų Respublika. Caro įsakymu „žmones mušti, imti į nelaisvę ir viską be likučio niokoti“ kunigaikščio Aleksejaus Trubeckojaus vaivados — kunigaikštis Jurijus Dolgorukovas ir Semionas Izmailovas — rugpjūčio 31 d. ateina į Myšo miestelį, žudo gyventojus, ima belaisvius ir sudegina Myšą, o paskui tą patį padaro su Stalovičiais. Iš Trubeckojaus pranešimo carui: "+Q1655+" Iš belaisvių paliko 32 „geriausius“, kitus įsakė iškapoti."),
 (1706.2, "1706 m. kovas", "Šiaurės karas. Barono Kreutzo švedų pulkai, užėmę Slonimą, žygiuoja į Liachovičius ir Nesvyžių ir sustoja prie Baranovičių kaimo. Pasak knygos, pats Kreutzas vėliau rašė, kad vietos gyventojai stipriai priešinosi ir privertė jį atsitraukti."),
 (1771.7, "1771", "Baro konfederacija. Rugpjūčio 30 d. LDK didžiojo etmono Mykolo Kazimiero Oginskio vėliavos puola caro pulką prie Stalovičių: vadas Albyčevas žūva, apie 500 žmonių patenka į nelaisvę. Netrukus Aleksandras Suvorovas su maždaug 800 vyrų būriu naktine ataka Stalovičiuose sumuša 4 tūkstančių Oginskio kariuomenę: šis praranda visą artileriją (12 pabūklų), vilkstinę, 300 belaisvių ir 511 žuvusių; Suvorovo nuostoliai — 8 žuvę ir 80 sužeistų. Troba Stalovičiuose stovi 1771 m. žuvusių karių kapavietėje."),
],
'en': [
 (1506.6, "August 1506", "During a Crimean Tatar raid, a detachment of the army of the Grand Duchy of Lithuania under Jurij and Andrej Niamirovič defeats one of the Tatar units near Haradzišča and takes 6 Tatars prisoner. Soon the army passes through Iškaldź and near Palonka (today Palanečka) defeats about 500 Tatars; the decisive battle is fought near Kleck."),
 (1655.66, "30–31 August 1655", "Muscovy's war against the Commonwealth. On the tsar's order to \"kill people, take them captive and lay everything waste without remainder\", the voivodes of Prince Aleksey Trubetskoy — Prince Yury Dolgorukov and Semyon Izmaylov — reach the town of Mysh on 31 August, kill the inhabitants, take prisoners and burn Mysh, then do the same to Stvolovichy. From Trubetskoy's report to the tsar: "+Q1655+" Of the prisoners, 32 of \"the best\" were kept; the rest were ordered to be cut down."),
 (1706.2, "March 1706", "Great Northern War. Swedish regiments under Baron Kreutz, having taken Slonim, march on Liachavičy and Niasviž and halt near the village of Baranavichy. According to the book, Kreutz himself later wrote that the local population put up strong resistance and forced him to withdraw."),
 (1771.7, "1771", "Bar Confederation. On 30 August the banners of Grand Hetman of Lithuania Michał Kazimierz Ogiński attack a tsarist regiment near Stvolovichy: its commander Albychev is killed and about 500 men are captured. Soon afterwards Alexander Suvorov, with a detachment of about 800 men, routs Ogiński's 4,000-strong army in Stvolovichy in a night attack: Ogiński loses all his artillery (12 guns), his baggage train, 300 men captured and 511 killed; Suvorov loses 8 killed and 80 wounded. A house in Stvolovichy stands on the burial site of soldiers killed in 1771."),
],
'es': [
 (1506.6, "Agosto de 1506", "Durante una incursión de los tártaros de Crimea, un destacamento del ejército del Gran Ducado de Lituania mandado por Jurij y Andrej Niamirovič derrota cerca de Haradzišča a una de las unidades tártaras y captura a 6 tártaros. Poco después el ejército pasa por Iškaldź y cerca de Palonka (hoy Palanečka) derrota a unos 500 tártaros; la batalla decisiva se libra cerca de Kleck."),
 (1655.66, "30–31 de agosto de 1655", "Guerra de Moscovia contra la República de las Dos Naciones. Por orden del zar de «matar a la gente, tomarla cautiva y arrasarlo todo sin dejar nada», los voivodas del príncipe Alekséi Trubetskói —el príncipe Yuri Dolgorúkov y Semión Izmáilov— llegan el 31 de agosto al pueblo de Mysh, matan a sus habitantes, toman prisioneros e incendian Mysh, y después hacen lo mismo con Stvolovichy. Del informe de Trubetskói al zar: "+Q1655+" De los prisioneros se quedaron con 32 «de los mejores»; al resto ordenaron pasarlo a cuchillo."),
 (1706.2, "Marzo de 1706", "Gran Guerra del Norte. Los regimientos suecos del barón Kreutz, tras tomar Slonim, marchan sobre Liachavichy y Niasvizh y se detienen cerca de la aldea de Baranavichy. Según el libro, el propio Kreutz escribió más tarde que la población local opuso una fuerte resistencia y le obligó a retirarse."),
 (1771.7, "1771", "Confederación de Bar. El 30 de agosto las banderas del gran hetman de Lituania Michał Kazimierz Ogiński atacan un regimiento zarista cerca de Stvolovichy: su comandante Albýchev muere y unos 500 hombres caen prisioneros. Poco después Aleksandr Suvórov, con unos 800 hombres, derrota en un ataque nocturno en Stvolovichy al ejército de 4.000 hombres de Ogiński: este pierde toda su artillería (12 cañones), el convoy, 300 prisioneros y 511 muertos; Suvórov pierde 8 muertos y 80 heridos. Una casa de Stvolovichy se levanta sobre el lugar de enterramiento de los soldados caídos en 1771."),
],
'de': [
 (1506.6, "August 1506", "Während eines Einfalls der Krimtataren schlägt eine Abteilung des Heeres des Großfürstentums Litauen unter Jurij und Andrej Niamirovič bei Haradzišča eine der tatarischen Einheiten und nimmt 6 Tataren gefangen. Bald darauf zieht das Heer durch Iškaldź und schlägt bei Palonka (heute Palanečka) etwa 500 Tataren; die Entscheidungsschlacht findet bei Kleck statt."),
 (1655.66, "30.–31. August 1655", "Krieg Moskaus gegen Polen-Litauen. Auf Befehl des Zaren, „die Leute zu erschlagen, gefangen zu nehmen und alles restlos zu verwüsten“, ziehen die Wojewoden des Fürsten Alexei Trubezkoi – Fürst Juri Dolgorukow und Semjon Ismailow – am 31. August in das Städtchen Mysch, töten die Einwohner, nehmen Gefangene und brennen Mysch nieder; danach tun sie dasselbe mit Stwolowitschi. Aus Trubezkois Bericht an den Zaren: "+Q1655+" Von den Gefangenen behielt man 32 „der Besten“, die übrigen ließ man niedermachen."),
 (1706.2, "März 1706", "Großer Nordischer Krieg. Die schwedischen Regimenter des Barons Kreutz ziehen nach der Einnahme von Slonim gegen Ljachawitschy und Njaswisch und halten beim Dorf Baranawitschy. Laut dem Buch schrieb Kreutz später selbst, die Einheimischen hätten starken Widerstand geleistet und ihn zum Rückzug gezwungen."),
 (1771.7, "1771", "Konföderation von Bar. Am 30. August greifen die Fahnen des litauischen Großhetmans Michał Kazimierz Ogiński ein zaristisches Regiment bei Stwolowitschi an: Kommandeur Albytschew fällt, etwa 500 Mann geraten in Gefangenschaft. Bald darauf schlägt Alexander Suworow mit rund 800 Mann in einem Nachtangriff in Stwolowitschi Ogińskis 4000 Mann starkes Heer: Ogiński verliert seine gesamte Artillerie (12 Geschütze), den Tross, 300 Gefangene und 511 Tote; Suworows Verluste: 8 Tote und 80 Verwundete. Ein Haus in Stwolowitschi steht auf der Grabstätte der 1771 gefallenen Soldaten."),
],
'fr': [
 (1506.6, "Août 1506", "Lors d'un raid des Tatars de Crimée, un détachement de l'armée du Grand-duché de Lituanie commandé par Jurij et Andrej Niamirovič bat près de Haradzišča l'une des unités tatares et fait 6 prisonniers. Peu après, l'armée traverse Iškaldź et, près de Palonka (aujourd'hui Palanečka), bat quelque 500 Tatars ; la bataille décisive a lieu près de Kleck."),
 (1655.66, "30–31 août 1655", "Guerre de la Moscovie contre la République des Deux Nations. Sur l'ordre du tsar de « tuer les gens, les emmener captifs et tout ravager sans reste », les voïvodes du prince Alexis Troubetskoï — le prince Iouri Dolgoroukov et Semion Izmaïlov — arrivent le 31 août au bourg de Mych, tuent les habitants, font des prisonniers et brûlent Mych, puis font de même à Stvolovitchi. Extrait du rapport de Troubetskoï au tsar : "+Q1655+" Parmi les prisonniers, on garda 32 « des meilleurs » ; on ordonna de massacrer les autres."),
 (1706.2, "Mars 1706", "Grande guerre du Nord. Les régiments suédois du baron Kreutz, après la prise de Slonim, marchent sur Liakhavitchy et Niasvij et s'arrêtent près du village de Baranavitchy. Selon le livre, Kreutz lui-même écrivit plus tard que la population locale opposa une forte résistance et l'obligea à se retirer."),
 (1771.7, "1771", "Confédération de Bar. Le 30 août, les bannières du grand hetman de Lituanie Michał Kazimierz Ogiński attaquent un régiment tsariste près de Stvolovitchi : son commandant Albytchev est tué, environ 500 hommes sont faits prisonniers. Peu après, Alexandre Souvorov, avec quelque 800 hommes, défait lors d'une attaque nocturne à Stvolovitchi l'armée de 4 000 hommes d'Ogiński : celui-ci perd toute son artillerie (12 canons), ses bagages, 300 prisonniers et 511 tués ; Souvorov perd 8 tués et 80 blessés. Une maison de Stvolovitchi se dresse sur le lieu d'inhumation des soldats tombés en 1771."),
],
'ja': [
 (1506.6, "1506年8月", "クリミア・タタールの襲撃の際、リトアニア大公国軍のユーリーとアンドレイ・ニャミロヴィチ率いる部隊がハラジシュチャ近くでタタールの一部隊を破り、6人を捕虜にした。まもなく軍はイシュカルジを経てパロンカ（現パラネチカ）付近で約500人のタタールを破り、決戦はクレツク近郊で行われた。"),
 (1655.66, "1655年8月30〜31日", "モスクワ国とポーランド・リトアニア共和国の戦争。「人々を殺し、捕虜にし、残らず荒廃させよ」という皇帝の命令により、アレクセイ・トルベツコイ公の軍司令官ユーリー・ドルゴルーコフ公とセミョーン・イズマイロフが8月31日にムィシュの町に至り、住民を殺し、捕虜を取り、ムィシュを焼き払い、続いてストヴォロヴィチも同様にした。トルベツコイの皇帝への報告より："+Q1655+" 捕虜のうち「最良の」32人を残し、残りは斬殺するよう命じた。"),
 (1706.2, "1706年3月", "大北方戦争。クロイツ男爵のスウェーデン連隊はスロニムを奪取した後、リャハヴィチとニャスヴィジへ進み、バラナヴィチ村の近くで停止した。本によれば、クロイツ自身が後に、地元住民が激しく抵抗し撤退を余儀なくされたと書いている。"),
 (1771.7, "1771", "バール連盟。8月30日、リトアニア大ヘトマンのミハウ・カジミェシュ・オギンスキの軍旗隊がストヴォロヴィチ近くでロシア皇帝軍の連隊を攻撃し、指揮官アルビチェフは戦死、約500人が捕虜となった。まもなくアレクサンドル・スヴォーロフは約800人の部隊による夜襲でストヴォロヴィチのオギンスキ軍4000人を撃破した。オギンスキは全砲兵（大砲12門）、輜重、捕虜300人、戦死511人を失い、スヴォーロフ側の損失は戦死8人、負傷80人だった。ストヴォロヴィチの一軒の家は、1771年の戦死者の埋葬地の上に建っている。"),
],
'zh': [
 (1506.6, "1506年8月", "克里米亚鞑靼人袭击期间，立陶宛大公国军队中由尤里和安德烈·尼亚米罗维奇率领的一支部队在哈拉济什恰附近击溃一支鞑靼部队，俘虏6人。不久大军经过伊什卡尔季，在帕隆卡（今帕拉涅奇卡）附近击败约500名鞑靼人；决战发生在克列茨克附近。"),
 (1655.66, "1655年8月30—31日", "莫斯科国与波兰-立陶宛联邦的战争。按照沙皇“杀人、掳掠、彻底毁灭一切”的命令，阿列克谢·特鲁别茨科伊公爵手下的督军尤里·多尔戈鲁科夫公爵和谢苗·伊兹梅洛夫于8月31日来到梅什镇，杀害居民、掳走俘虏并焚毁梅什，随后又对斯托沃洛维奇做了同样的事。特鲁别茨科伊致沙皇的报告摘录："+Q1655+" 俘虏中只留下32名“最好的”，其余下令砍杀。"),
 (1706.2, "1706年3月", "大北方战争。克罗伊茨男爵的瑞典团攻占斯洛尼姆后向利亚霍维奇和涅斯维日进军，在巴拉诺维奇村附近停下。据该书记载，克罗伊茨本人后来写道，当地居民进行了顽强抵抗，迫使他撤退。"),
 (1771.7, "1771", "巴尔联盟。8月30日，立陶宛大盖特曼米哈乌·卡齐米日·奥金斯基的旗队在斯托沃洛维奇附近攻击一个沙皇团：团长阿尔贝切夫阵亡，约500人被俘。不久，亚历山大·苏沃洛夫率约800人夜袭斯托沃洛维奇，击溃奥金斯基的4000人军队：奥金斯基损失全部火炮（12门）、辎重，300人被俘，511人阵亡；苏沃洛夫方面阵亡8人，负伤80人。斯托沃洛维奇的一座农舍建在1771年阵亡士兵的墓地上。"),
],
'ar': [
 (1506.6, "أغسطس 1506", "أثناء غارة لتتار القرم، هزمت مفرزة من جيش دوقية ليتوانيا الكبرى بقيادة يوري وأندريه نياميروفيتش إحدى الوحدات التتارية قرب هارادزيشتشا وأسرت 6 من التتار. وبعد قليل عبر الجيش إيشكالدز وهزم قرب بالونكا (بالانيتشكا اليوم) نحو 500 من التتار، ودارت المعركة الحاسمة قرب كليتسك."),
 (1655.66, "30–31 أغسطس 1655", "حرب موسكو ضد الكومنولث البولندي الليتواني. بأمر القيصر «بقتل الناس وأسرهم وتخريب كل شيء دون أن يبقى شيء»، وصل قائدا الأمير ألكسي تروبيتسكوي — الأمير يوري دولغوروكوف وسيميون إسماعيلوف — في 31 أغسطس إلى بلدة ميش، فقتلا السكان وأخذا الأسرى وأحرقا ميش، ثم فعلا الشيء نفسه في ستفولوفيتشي. من تقرير تروبيتسكوي إلى القيصر: "+Q1655+" أُبقي من الأسرى 32 من «أفضلهم» وأُمر بقتل الباقين."),
 (1706.2, "مارس 1706", "حرب الشمال الكبرى. بعد أن استولت الأفواج السويدية بقيادة البارون كرويتس على سلونيم، زحفت نحو لياخافيتشي ونياسفيج وتوقفت قرب قرية بارانافيتشي. ووفقاً للكتاب، كتب كرويتس نفسه لاحقاً أن السكان المحليين قاوموا بشدة وأجبروه على الانسحاب."),
 (1771.7, "1771", "اتحاد بار. في 30 أغسطس هاجمت رايات هيتمان ليتوانيا الأكبر ميخاو كازيميرش أوغينسكي فوجاً قيصرياً قرب ستفولوفيتشي: قُتل قائده ألبيتشيف ووقع نحو 500 رجل في الأسر. وبعد ذلك بقليل هزم ألكسندر سوفوروف بمفرزة من نحو 800 رجل، في هجوم ليلي على ستفولوفيتشي، جيشَ أوغينسكي البالغ 4000 رجل: فقد أوغينسكي كل مدفعيته (12 مدفعاً) وقافلة التموين و300 أسير و511 قتيلاً، بينما خسر سوفوروف 8 قتلى و80 جريحاً. ويقوم بيت في ستفولوفيتشي على موضع دفن الجنود الذين سقطوا عام 1771."),
],
}

CAP = {
 'be': "Хата (справа) у Стволавічах, пабудаваная на месцы пахаваньня воінаў, загінулых у 1771 г. Фота з кнігі «Памяць» (2000), с. 44.",
 'ru': "Хата (справа) в Стволовичах, построенная на месте захоронения воинов, погибших в 1771 г. Фото из книги «Памяць» (2000), с. 44.",
 'uk': "Хата (праворуч) у Стволовичах, збудована на місці поховання воїнів, загиблих у 1771 р. Фото з книжки «Памяць» (2000), с. 44.",
 'pl': "Chata (po prawej) w Stołowiczach, zbudowana na miejscu pochówku żołnierzy poległych w 1771 r. Fot. z książki „Памяць” (2000), s. 44.",
 'lt': "Troba (dešinėje) Stalovičiuose, pastatyta 1771 m. žuvusių karių kapavietėje. Nuotrauka iš knygos «Памяць» (2000), p. 44.",
 'en': "A house (right) in Stvolovichy, built on the burial site of soldiers killed in 1771. Photo from the book «Памяць» (2000), p. 44.",
 'es': "Casa (a la derecha) en Stvolovichy, construida sobre el lugar de enterramiento de los soldados caídos en 1771. Foto del libro «Памяць» (2000), p. 44.",
 'de': "Haus (rechts) in Stwolowitschi, errichtet auf der Grabstätte der 1771 gefallenen Soldaten. Foto aus dem Buch «Памяць» (2000), S. 44.",
 'fr': "Maison (à droite) à Stvolovitchi, bâtie sur le lieu d'inhumation des soldats tombés en 1771. Photo tirée du livre « Памяць » (2000), p. 44.",
 'ja': "ストヴォロヴィチの家（右）。1771年の戦死者の埋葬地の上に建てられた。写真：『Памяць』（2000）44ページ。",
 'zh': "斯托沃洛维奇的农舍（右），建在1771年阵亡士兵的墓地上。照片出自《Памяць》（2000），第44页。",
 'ar': "بيت (على اليمين) في ستفولوفيتشي، شُيّد على موضع دفن الجنود الذين سقطوا عام 1771. الصورة من كتاب «Памяць» (2000)، ص 44.",
}

def items(l):
    out = []
    for k, y, t in T[l]:
        if k == 1771.7:
            cap = CAP[l].replace('"', '&quot;')
            t = t + f'\n\n<figure><a href="{IMG}"><img src="{IMG}" alt="{cap}" loading="lazy"></a><figcaption>{CAP[l]}</figcaption></figure>'
        out.append((k, y, t, _src(l, PAGES[k])))
    return out

KEYS = set(PAGES)
