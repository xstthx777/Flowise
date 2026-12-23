#!/usr/bin/env python3
"""Demo v2: 'сайт отвечает, пока вы под машиной'. Только публичные данные.
Запуск: python3 gen_v2.py  -> demos/v2/<slug>.html"""
import html, json, os, urllib.parse

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "demos", "v2")

LEADS = [
    dict(slug="auto-meka", name='Auto Meka', lang="lv", rating=4.8, reviews=128,
         address="Vienības gat. 20b, Rīga, LV-1004", phone="+37122424863",
         brand_focus=None,
         services=[("Auto pārbaude pirms pirkšanas", "Проверка авто перед покупкой"),
                   ("Datordiagnostika", "Компьютерная диагностика"),
                   ("Dzinēja remonts", "Ремонт двигателя"),
                   ("Palīdzība bez pieraksta", "Помощь без записи")],
         quotes=[("Braucot cauri, man radās problēma ar automašīnu. Ierados bez pieraksta un tik un tā saņēmu tūlītēju palīdzību. Paldies Ričardam!", "Moritz")],
         social=[("Facebook", "https://facebook.com/automekaautoserviss"), ("Instagram", "https://instagram.com/mekaauto")]),
    dict(slug="denals", name='Denals, Autocentrs', lang="lv", rating=4.5, reviews=143,
         address="Lubānas iela 99A, Rīga, LV-1073", phone="+37129666640",
         brand_focus=None,
         services=[("Pēcgarantijas apkope", "Послегарантийное обслуживание"),
                   ("Pārbaude pirms iegādes", "Проверка перед покупкой"),
                   ("Sagatavošana tehniskajai apskatei", "Подготовка к техосмотру"),
                   ("Krāsošanas darbi", "Покрасочные работы")],
         quotes=[("Lielisks serviss. Aizvedu auto šeit pēc iegādes, nelieliem remontiem un pirms apkopes. Esmu ļoti apmierināts.", "Vlad-i-mir")],
         social=[("Facebook", "https://facebook.com/denalsautocentrs")]),
    dict(slug="bimmer", name='Bimmer Workshop', lang="ru", rating=4.8, reviews=85,
         address="Vestienas iela 2e, Rīga, LV-1035", phone="+37129998236",
         brand_focus="BMW",
         services=[("BMW remonts", "Ремонт BMW"), ("BMW apkope", "Обслуживание BMW"),
                   ("Diagnostika", "Диагностика")],
         quotes=[("Ātri un efektīvi paveica darbu ar BMW F11 un regulāri mani informēja.", "Google lietotājs"),
                 ("Igors visu paveica ļoti labi. Iesaku ikvienam, kam patīk savs BMW.", "Anza"),
                 ("Ļoti apzinīgs un prasmīgs mehāniķis. Pateicos Igoram un Vladimiram.", "Mihails")],
         social=[]),
    dict(slug="eskada", name='Eskada-Serviss', lang="lv", rating=4.6, reviews=253,
         address="Jūrmalas gatve 33, Rīga, LV-1067", phone="+37129485328",
         brand_focus=None,
         services=[("Auto remonts", "Ремонт авто"), ("Eļļas maiņa", "Замена масла"),
                   ("Riepas un riepu maiņa", "Шины и шиномонтаж"), ("Auto tūnings", "Тюнинг авто")],
         quotes=[],
         social=[]),
]

PROBLEMS = [("Klaudz / troksnis", "Стучит / шумит"), ("Deg lampiņa (check engine)", "Горит лампочка (check engine)"),
            ("Eļļas maiņa / apkope", "Замена масла / ТО"), ("Bremzes", "Тормоза"),
            ("Tehniskā apskate (CSDD)", "Техосмотр (CSDD)"), ("Pārbaude pirms pirkšanas", "Проверка перед покупкой"),
            ("Cits", "Другое")]
PRICE_ROWS = [("Datordiagnostika", "Компьютерная диагностика"), ("Eļļas maiņa", "Замена масла"),
              ("Bremžu kluču maiņa", "Замена колодок"), ("Sagatavošana tehniskajai apskatei", "Подготовка к техосмотру")]

def e(s): return html.escape(str(s), quote=True)
def t(lv, ru): return f'<span data-lv>{e(lv)}</span><span data-ru>{e(ru)}</span>'

def page(L):
    bf = L["brand_focus"]
    title = f'{L["name"]} — {bf + " serviss" if bf else "autoserviss"} Rīgā'
    chips = "".join(f'<button type="button" class="chip" data-v-lv="{e(a)}" data-v-ru="{e(b)}">{t(a,b)}</button>' for a, b in PROBLEMS)
    services = "".join(f"<li>{t(a,b)}</li>" for a, b in L["services"])
    prices = "".join(f'<tr><td>{t(a,b)}</td><td class="p">{t("no ___ €","от ___ €")}</td></tr>' for a, b in PRICE_ROWS)
    quotes = "".join(f'<blockquote>“{e(q)}”<cite>— {e(n)}, Google</cite></blockquote>' for q, n in L["quotes"]) or f'<p class="muted">{t("Šeit būs jūsu Google atsauksmes (ar klientu atļauju).","Здесь будут ваши отзывы из Google (с разрешения клиентов).")}</p>'
    social = " · ".join(f'<a href="{e(u)}">{e(n)}</a>' for n, u in L["social"])
    mapq = urllib.parse.quote(f'{L["name"]}, {L["address"]}')
    pp = L["phone"][4:]
    brand_ph = ("BMW 3 F30, 2015" if bf else "Audi A4, 2012")
    hero_sub_lv = (f"{bf} remonts un apkope · {L['address']}" if bf else f"Auto remonts un apkope · {L['address']}")
    hero_sub_ru = (f"Ремонт и обслуживание {bf} · {L['address']}" if bf else f"Ремонт и обслуживание авто · {L['address']}")
    return f"""<!DOCTYPE html>
<html lang="{L['lang']}" data-lang="{L['lang']}"><head><meta charset="utf-8">
<meta name="robots" content="noindex,nofollow"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)} — demo</title>
<style>
:root{{--a:#14324f;--acc:#ff7a00;--b:#f3f5f8;--t:#1b1d21}}
*{{box-sizing:border-box}}body{{margin:0;font:16px/1.5 system-ui,-apple-system,Segoe UI,Roboto,sans-serif;color:var(--t)}}
html[data-lang=lv] [data-ru],html[data-lang=ru] [data-lv]{{display:none}}
.demo{{background:#ffe08a;text-align:center;font-size:13px;padding:6px 10px}}
.top{{display:flex;justify-content:space-between;align-items:center;padding:10px 18px;background:var(--a);color:#fff}}
.top b{{font-size:18px}}.lang button{{background:none;border:1px solid #fff6;color:#fff;border-radius:6px;padding:4px 9px;cursor:pointer}}
.lang button.on{{background:#fff;color:var(--a)}}
header{{background:linear-gradient(160deg,var(--a),#0b1d30);color:#fff;padding:34px 20px 40px;text-align:center}}
header h1{{margin:0 0 6px;font-size:clamp(26px,6vw,42px)}}header p{{margin:0;opacity:.8;font-size:15px}}
.stars{{margin:14px auto 0;display:inline-block;background:#ffffff1a;padding:6px 14px;border-radius:20px;font-weight:600}}
.cta{{display:grid;gap:10px;max-width:420px;margin:22px auto 0}}
.btn{{display:block;padding:15px;border-radius:10px;text-decoration:none;font-weight:700;font-size:17px;border:0;cursor:pointer}}
.call{{background:#fff;color:var(--a)}}.wa{{background:#25d366;color:#fff}}.fix{{background:var(--acc);color:#fff}}
.busy{{margin:16px auto 0;max-width:420px;font-size:14px;background:#ffffff14;border-radius:8px;padding:10px}}
section{{padding:34px 20px}}section.alt{{background:var(--b)}}.w{{max-width:760px;margin:auto}}
h2{{color:var(--a);margin:0 0 14px}}
.chips{{display:flex;flex-wrap:wrap;gap:8px}}
.chip{{border:2px solid #cfd8e3;background:#fff;border-radius:22px;padding:9px 14px;font-size:15px;cursor:pointer}}
.chip.on{{border-color:var(--acc);background:#fff3e8}}
label{{display:block;margin:14px 0 4px;font-weight:600;font-size:14px}}
input,textarea{{width:100%;padding:12px;border:1px solid #cfd8e3;border-radius:8px;font:inherit}}
.preview{{display:none;margin-top:16px;background:#e7f8ee;border-left:4px solid #25d366;padding:14px;border-radius:6px;white-space:pre-wrap}}
.note{{font-size:13px;color:#777;margin-top:8px}}
table{{width:100%;border-collapse:collapse;background:#fff;border-radius:8px;overflow:hidden}}
td{{padding:12px;border-bottom:1px solid #e6ebf1}}td.p{{text-align:right;font-weight:700;white-space:nowrap}}
ul.s{{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:10px;padding:0;list-style:none;margin:0}}
ul.s li{{background:#fff;border:1px solid #dde3ea;border-radius:8px;padding:13px}}
blockquote{{background:#fff;border-left:4px solid var(--a);margin:0 0 12px;padding:12px 16px;border-radius:4px}}
cite{{display:block;font-size:13px;color:#666;margin-top:6px;font-style:normal}}
iframe{{width:100%;height:300px;border:0;border-radius:8px}}
.sticky{{position:fixed;left:0;right:0;bottom:0;display:flex;gap:8px;padding:8px;background:#fff;box-shadow:0 -2px 10px #0002}}
.sticky a{{flex:1;text-align:center;padding:12px;font-size:15px}}
@media(min-width:800px){{.sticky{{display:none}}}}
footer{{text-align:center;font-size:13px;color:#777;padding:20px 20px 90px}}
</style></head><body>
<div class="demo">{t("DEMO — melnraksts no publiskiem datiem, nav uzņēmuma oficiālā lapa. Ziņas netiek sūtītas servisam.","ДЕМО — черновик из публичных данных, не официальный сайт компании. Сообщения сервису не отправляются.")}</div>
<div class="top"><b>{e(L['name'])}</b><div class="lang"><button data-set="lv">LV</button> <button data-set="ru">RU</button></div></div>
<header>
<h1>{t(f"{bf} serviss Rīgā" if bf else "Autoserviss Rīgā", f"Сервис {bf} в Риге" if bf else "Автосервис в Риге")}</h1>
<p>{t(hero_sub_lv, hero_sub_ru)}</p>
<div class="stars">★ {L['rating']} · {t(f"{L['reviews']} atsauksmes Google", f"{L['reviews']} отзывов в Google")}</div>
<div class="cta">
<a class="btn fix" href="#fix">{t("🔧 Aprakstīt problēmu — 30 sekundes","🔧 Описать проблему — 30 секунд")}</a>
<a class="btn call" href="tel:{L['phone']}">{t("📞 Zvanīt","📞 Позвонить")} +371 {pp}</a>
<a class="btn wa" href="#fix">{t("💬 Rakstīt WhatsApp","💬 Написать в WhatsApp")}</a>
</div>
<div class="busy">{t("Neatbildam? Visticamāk esam zem mašīnas. Uzrakstiet — atbildēsim, tiklīdz atbrīvosimies.","Не берём трубку? Скорее всего, мы под машиной. Напишите — ответим, как освободимся.")}</div>
</header>

<section id="fix"><div class="w">
<h2>{t("Kas notiek ar auto?","Что случилось с машиной?")}</h2>
<div class="chips">{chips}</div>
<label>{t("Marka, modelis, gads","Марка, модель, год")}</label>
<input id="car" placeholder="{e(brand_ph)}">
<label>{t("Īsi par problēmu (nav obligāti)","Коротко о проблеме (необязательно)")}</label>
<textarea id="desc" rows="2"></textarea>
<button class="btn wa" style="width:100%;margin-top:14px" id="go">{t("Sagatavot ziņu WhatsApp","Подготовить сообщение в WhatsApp")}</button>
<div class="preview" id="pv"></div>
<p class="note">{t("Demo versijā ziņa tiek tikai parādīta, nevis nosūtīta. Īstajā lapā tā atvērsies servisa WhatsApp ar gatavu tekstu.","В демо сообщение только показывается, а не отправляется. На настоящем сайте оно откроется в WhatsApp сервиса с готовым текстом.")}</p>
</div></section>

<section class="alt"><div class="w">
<h2>{t("Cenas","Цены")}</h2>
<table>{prices}</table>
<p class="note">{t("Cenas šeit ieliks serviss — tas samazina liekos zvanus.","Цены сюда впишет сервис — это сокращает лишние звонки.")}</p>
</div></section>

<section><div class="w">
<h2>{t("Pakalpojumi","Услуги")}</h2><ul class="s">{services}</ul>
</div></section>

<section class="alt"><div class="w">
<h2>{t("Ko saka klienti","Что говорят клиенты")}</h2>{quotes}
<p class="note">{t("Atsauksmes no Google (daļa tulkota).","Отзывы из Google (часть переведена).")}</p>
</div></section>

<section><div class="w">
<h2>{t("Kā atrast","Как найти")}</h2>
<p><b>{e(L['address'])}</b><br>{t("Darba laiks: precizējiet pa tālruni","Часы работы: уточняйте по телефону")}{"<br>"+social if social else ""}</p>
<iframe loading="lazy" src="https://maps.google.com/maps?q={mapq}&output=embed"></iframe>
<p class="note">{t("Vieta foto: iebrauktuve, darbnīca, darbi pirms/pēc.","Место для фото: въезд, мастерская, работы до/после.")}</p>
</div></section>

<footer>{e(L['name'])} · demo</footer>
<div class="sticky"><a class="btn call" style="border:1px solid #cfd8e3" href="tel:{L['phone']}">{t("📞 Zvanīt","📞 Звонить")}</a><a class="btn fix" href="#fix">{t("🔧 Problēma","🔧 Проблема")}</a></div>
<script>
const H=document.documentElement;
function setL(l){{H.dataset.lang=l;H.lang=l;document.querySelectorAll('.lang button').forEach(b=>b.classList.toggle('on',b.dataset.set==l))}}
document.querySelectorAll('.lang button').forEach(b=>b.onclick=()=>setL(b.dataset.set));setL(H.dataset.lang);
const chips=[...document.querySelectorAll('.chip')];chips.forEach(c=>c.onclick=()=>c.classList.toggle('on'));
document.getElementById('go').onclick=()=>{{
 const l=H.dataset.lang,ru=l=='ru';
 const p=chips.filter(c=>c.classList.contains('on')).map(c=>c.dataset['v'+(ru?'Ru':'Lv')]).join(', ');
 const car=document.getElementById('car').value.trim(),d=document.getElementById('desc').value.trim();
 let m=(ru?'Здравствуйте! ':'Labdien! ')+(car?car+'. ':'')+(p?p+'. ':'')+(d?d+'. ':'')+(ru?'Когда можно приехать?':'Kad varu atbraukt?')+(ru?' (с сайта)':' (no mājaslapas)');
 const pv=document.getElementById('pv');pv.style.display='block';
 pv.textContent=(ru?'Сервис получит в WhatsApp:\\n\\n':'Serviss saņems WhatsApp:\\n\\n')+m;
}};
</script>
</body></html>"""

os.makedirs(OUT, exist_ok=True)
for L in LEADS:
    with open(os.path.join(OUT, L["slug"] + ".html"), "w", encoding="utf-8") as f:
        f.write(page(L))
    print("ok", L["slug"])
