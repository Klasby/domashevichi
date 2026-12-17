L={'be':("Паказаць","У Дамашэвічах","У Дамашэвічах і акрузе","Толькі ў акрузе","Падзея ў ваколіцах"),
'ru':("Показать","В Домашевичах","В Домашевичах и округе","Только в округе","Событие в окрестностях"),
'uk':("Показати","У Дамашевичах","У Дамашевичах і окрузі","Лише в окрузі","Подія в околицях"),
'pl':("Pokaż","W Domaszewiczach","W Domaszewiczach i okolicy","Tylko w okolicy","Wydarzenie w okolicy"),
'lt':("Rodyti","Damaševičiuose","Damaševičiuose ir apylinkėse","Tik apylinkėse","Įvykis apylinkėse"),
'en':("Show","In Damashevichy","In Damashevichy and the area","Only in the area","Event in the surrounding area"),
'es':("Mostrar","En Damashevichy","En Damashevichy y alrededores","Solo en los alrededores","Hecho en los alrededores"),
'de':("Anzeigen","In Damaschewitschi","In Damaschewitschi und Umgebung","Nur in der Umgebung","Ereignis in der Umgebung"),
'fr':("Afficher","À Damachevitchy","À Damachevitchy et alentours","Seulement aux alentours","Événement aux alentours"),
'ja':("表示","ダマシェヴィチ","ダマシェヴィチと周辺","周辺のみ","周辺の出来事"),
'zh':("显示","达马舍维奇","达马舍维奇及周边","仅周边","周边事件"),
'ar':("عرض","في داماشيفيتشي","في داماشيفيتشي ومحيطها","في المحيط فقط","حدث في المحيط")}
def keys(l):
    a,b,c,d,e=L[l]; return {'tl_show':a,'tl_village':b,'tl_both':c,'tl_area':d,'tl_area_mark':e}
