"""Dehqon Yordamchisi v2 — "Dala" dizayni. Faqat Python 3.9+, hech narsa o'rnatish shart emas.
Ishga tushirish:  python app.py  ->  http://localhost:8000
AI (ixtiyoriy): ANTHROPIC_API_KEY.  Ma'lumotlar: dehqon_db.json (e'lonlar va daftar saqlanadi)."""
import datetime, json, os, sys, threading, urllib.request, webbrowser
from html import escape as E
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlparse

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
import logic
from data import CATEGORIES, CROPS, MARKET, REGIONS, SYMPTOMS, TREND

CSS = (HERE / "design.css").read_text(encoding="utf-8")
DB_FILE = Path(os.getenv("DB_PATH", HERE / "dehqon_db.json"))
LOCK = threading.Lock()
EMOJI = {"Sabzavot": "🥕", "Meva": "🍎", "Don": "🌾", "Texnika": "🚜", "Urug'": "🌱", "O'g'it": "🧪"}
PAGES = [("/", "🏡", "Bosh", "#2f7a43"), ("/calendar", "📅", "Kalendar", "#2f7a43"), ("/disease", "🩺", "Kasallik", "#c2410c"),
         ("/irrigation", "💧", "Suv", "#0e7fa6"), ("/fertilizer", "🧪", "O'g'it", "#7a4fb5"), ("/market", "🛒", "Bozor", "#d8572a"),
         ("/ai", "🤖", "AI", "#1e4d2b"), ("/notes", "📓", "Daftar", "#a1761a")]
SEASON = {1: ("❄️", "Qish", "Tuproqni dam oldiring, texnikani ta'mirlang, urug'larni tayyorlang."), 2: ("🌨️", "Qish oxiri", "Ko'chat uchun issiqxonani tayyorlang, o'g'it rejasini tuzing."),
          3: ("🌱", "Bahor boshi", "Pomidor ko'chati, sabzi, piyoz va kartoshka ekish vaqti."), 4: ("🌸", "Bahor", "Paxta va makkajo'xori ekish, birinchi sug'orish."),
          5: ("☀️", "Bahor oxiri", "Ko'chatlarni dalaga o'tqazing, begona o'tlarga qarshi kurashing."), 6: ("🌞", "Yoz boshi", "Bug'doy o'rimi, sug'orishni nazorat qiling."),
          7: ("🔥", "Jazirama", "Ertalab va kechqurun sug'oring, kasallik belgilarini kuzating."), 8: ("🍇", "Yoz oxiri", "Uzum va sabzavot yig'imi, kuzgi ekinga yer tayyorlang."),
          9: ("🍂", "Kuz boshi", "Paxta terimi, kuzgi bug'doy uchun yer haydang."), 10: ("🍁", "Kuz", "Kuzgi bug'doy ekish, hosilni saqlashga tayyorlang."),
          11: ("🌧️", "Kuz oxiri", "Uzumni ko'ming, shudgor qiling, suv zaxirasini tekshiring."), 12: ("⛄", "Qish", "Hisob-kitob qiling, kelgusi mavsum rejasini yozing.")}
SYSTEM = ("Sen O'zbekiston dehqonlari uchun qishloq xo'jaligi bo'yicha AI maslahatchisan. Faqat o'zbek tilida, qisqa va amaliy "
          "javob ber. Dori dozasini aytsang, etiketkani tekshirishni eslat. Kerak bo'lsa agronom bilan maslahatlashishni tavsiya qil.")


# ---------- saqlash ----------
def load():
    try: return json.loads(DB_FILE.read_text(encoding="utf-8"))
    except Exception: return {"market": [], "notes": []}

def save(db):
    tmp = DB_FILE.with_suffix(".tmp")
    tmp.write_text(json.dumps(db, ensure_ascii=False), encoding="utf-8"); tmp.replace(DB_FILE)


# ---------- yordamchilar ----------
def money(n): return f"{int(n):,}".replace(",", " ")
def num(v, d):
    try: return float(v)
    except (TypeError, ValueError): return d
def opts(items, sel, pairs=False):
    it = items if pairs else [(i, i) for i in items]
    return "".join(f'<option value="{E(str(v))}"{" selected" if str(v) == str(sel) else ""}>{E(str(t))}</option>' for v, t in it)

def layout(path, title, sub, body):
    acc = next((p[3] for p in PAGES if p[0] == path), "#2f7a43")
    nav = "".join(f'<a href="{h}" class="{"on" if h == path else ""}"><i>{ic}</i>{t}</a>' for h, ic, t, _ in PAGES)
    head = f'<div class="hd"><h1>{title}</h1><p>{sub}</p></div>' if title else ""
    return (f'<!DOCTYPE html><html lang="uz"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
            f'<title>Dehqon Yordamchisi</title><style>{CSS}</style></head><body><div class="app"><aside class="side"><div class="brand"><span>🌾</span><div><b>Dehqon</b><small>Yordamchisi</small></div></div>'
            f'<nav>{nav}</nav><div class="foot">olim.com</div></aside><main style="--a:{acc}">{head}{body}</main></div></body></html>')

def ask_ai(q):
    key = os.getenv("ANTHROPIC_API_KEY")
    if not key: return "AI ulanmagan: ANTHROPIC_API_KEY muhit o'zgaruvchisini o'rnating."
    body = json.dumps({"model": os.getenv("ANTHROPIC_MODEL", "claude-sonnet-5-5"), "max_tokens": 800, "system": SYSTEM,
                       "messages": [{"role": "user", "content": q[:2000]}]}).encode()
    req = urllib.request.Request("https://api.anthropic.com/v1/messages", body, {"x-api-key": key, "anthropic-version": "2023-06-01", "content-type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return "".join(b.get("text", "") for b in json.load(r)["content"])
    except Exception as e:
        return f"AI hozir javob bera olmadi ({type(e).__name__})."


# ---------- sahifalar ----------
HILLS = ('<svg viewBox="0 0 800 130" preserveAspectRatio="none"><path d="M0 70 Q200 10 400 60 T800 40 V130 H0Z" fill="#8fc46a"/>'
         '<path d="M0 100 Q220 50 430 95 T800 80 V130 H0Z" fill="#4f9a45"/><path d="M0 125 Q250 90 500 120 T800 112 V130 H0Z" fill="#1e4d2b"/></svg>')

def page_home(q, f=None):
    m = datetime.date.today().month; em, name, tip = SEASON[m]
    tiles = "".join(f'<a class="tile" href="{h}" style="--a:{c}"><i>{ic}</i><b>{t}</b></a>' for h, ic, t, c in PAGES[1:])
    body = (f'<div class="hero"><div class="sun"></div><h1>Dala sizniki. Aql biz tomondan.</h1><p>Ekin, kasallik, suv, o\'g\'it va bozor — bir joyda. AI esa savollaringizga javob beradi.</p>{HILLS}</div>'
            f'<div class="card season"><div class="em">{em}</div><div><h3>Hozir: {name}</h3><div>{E(tip)}</div></div></div><div class="tiles">{tiles}</div>')
    return "", "", body

def page_calendar(q, f=None):
    crop, region = q.get("crop", [""])[0], q.get("region", ["0"])[0]; out = ""
    if crop in CROPS:
        c = CROPS[crop]
        out = f'<div class="out">🌱 Ekish: {E(c["plant"])}\n🧺 Yig\'im: {E(c["harvest"])}\n📍 Hududga qarab ~{E(region)} kun farq qilishi mumkin.\n💡 {E(c["tip"])}</div>'
    return ("📅 Ekin kalendari", "Qachon ekish, qachon yig'ish — hududingizga qarab.",
            f'<div class="card"><form><div class="grid"><div><label>Ekin</label><select name="crop">{opts(CROPS, crop)}</select></div>'
            f'<div><label>Hudud</label><select name="region">{opts([(d, n) for n, d in REGIONS.items()], region, True)}</select></div></div><button class="btn">Ko\'rsatish</button></form>{out}</div>')

def page_disease(q, form=None):
    out = ""
    if form is not None:
        r = logic.diagnose(form.get("s", []))
        out = '<div class="out">' + ("".join(f"🔎 {E(n)}\n   → {E(a)}\n\n" for n, a in r) + "Aniq tashxis uchun agronomga ko'rsating." if r else "Kamida bitta belgini tanlang.") + "</div>"
    chips = "".join(f'<label class="chip"><input type="checkbox" name="s" value="{k}"><span>{E(t)}</span></label>' for k, t in SYMPTOMS.items())
    return ("🩺 Kasallik tashxisi", "O'simlikda nimani ko'ryapsiz? Belgilarni tanlang.",
            f'<div class="card"><form method="post"><div class="chips">{chips}</div><button class="btn">Tashxis qo\'yish</button></form>{out}</div>')

def page_irrigation(q, f=None):
    g = lambda k, d: q.get(k, [d])[0]
    crop = g("crop", ""); area, soil, temp = num(g("area", 1), 1), num(g("soil", 1), 1), num(g("temp", 30), 30); out = ""
    if crop in CROPS:
        r = logic.irrigation(crop, area, soil, temp)
        out = f'<div class="out">💧 Mavsumiy suv: ~{money(r["m3"])} m³\n🗓️ Sug\'orish: {r["freq"]}\n✨ Tomchilatib sug\'orsangiz ~{money(r["drip"])} m³ yetadi (taxminiy).</div>'
    sl = opts([(1.2, "Qumloq"), (1.0, "O'rta"), (0.8, "Soz (gil)")], soil, True)
    return ("💧 Sug'orish hisoblagichi", "Ekiningizga qancha suv kerakligini bilib oling.",
            f'<div class="card"><form><div class="grid"><div><label>Ekin</label><select name="crop">{opts(CROPS, crop)}</select></div>'
            f'<div><label>Maydon (ga)</label><input name="area" type="number" step="0.1" min="0.1" value="{area:g}"></div><div><label>Tuproq</label><select name="soil">{sl}</select></div>'
            f'<div><label>Harorat °C</label><input name="temp" type="number" value="{temp:g}"></div></div><button class="btn">Hisoblash</button></form>{out}</div>')

def page_fertilizer(q, f=None):
    g = lambda k, d: q.get(k, [d])[0]
    crop = g("crop", ""); area, y = num(g("area", 1), 1), num(g("yield_t", 5), 5); out = ""
    if crop in CROPS:
        r = logic.fertilizer(crop, area, y)
        out = (f'<div class="out">🧬 Sof modda (kg): N {r["n"]} · P₂O₅ {r["p"]} · K₂O {r["k"]}\n🟢 Mochevina: ~{r["urea"]} kg\n🟠 Superfosfat: ~{r["superphosphate"]} kg\n'
               f'🟣 Kaliy xlorid: ~{r["potash"]} kg\nTuproq tahlili asosida aniqlashtiring.</div>')
    return ("🧪 O'g'it hisoblagichi", "Qancha azot, fosfor va kaliy kerak?",
            f'<div class="card"><form><div class="grid"><div><label>Ekin</label><select name="crop">{opts(CROPS, crop)}</select></div>'
            f'<div><label>Maydon (ga)</label><input name="area" type="number" step="0.1" min="0.1" value="{area:g}"></div>'
            f'<div><label>Hosil (t/ga)</label><input name="yield_t" type="number" step="0.1" value="{y:g}"></div></div><button class="btn">Hisoblash</button></form>{out}</div>')

def page_market(q, f=None):
    g = lambda k, d="": q.get(k, [d])[0]
    flt = dict(q=g("q"), cat=g("cat"), region=g("region"), sort=g("sort", "p1"))
    all_items = [list(x) for x in MARKET] + load()["market"]
    items = logic.search_market(all_items, **flt)
    regions = sorted({x[3] for x in all_items})
    cards = "".join(f'<div class="p"><div class="e">{EMOJI.get(x[1], "🛍️")}</div><h4>{E(x[0])}</h4><div class="pr">{money(x[2])} <small>so\'m</small></div>'
                    f'<div><span class="tag">{E(x[1])}</span> <small>📍 {E(x[3])}</small></div><small>👤 {E(x[4])}{" · 📞 "+E(x[5]) if x[5] else ""}</small></div>' for x in items) \
            or '<div class="empty">Hech narsa topilmadi 🌾</div>'
    tr = g("trend", "Pomidor"); ser = TREND.get(tr, []); mx = max(ser) if ser else 1
    cols = "".join(f'<div><b style="height:{v/mx*130:.0f}px"></b>{v//100/10:g}k<br>{i+1}-h</div>' for i, v in enumerate(ser))
    qty, price, cost = num(g("qty", 1000), 1000), num(g("price", 5000), 5000), num(g("cost", 2000000), 2000000)
    rv = logic.revenue(qty, price, cost); srt = opts([("p1", "Arzon → qimmat"), ("p2", "Qimmat → arzon"), ("n", "Nomi")], flt["sort"], True)
    body = (f'<div class="card"><form><div class="grid"><div><label>Qidiruv</label><input name="q" value="{E(flt["q"])}" placeholder="pomidor, uzum..."></div>'
            f'<div><label>Toifa</label><select name="cat"><option value="">Hammasi</option>{opts(CATEGORIES, flt["cat"])}</select></div>'
            f'<div><label>Hudud</label><select name="region"><option value="">Hammasi</option>{opts(regions, flt["region"])}</select></div>'
            f'<div><label>Saralash</label><select name="sort">{srt}</select></div></div><button class="btn">Qidirish</button></form></div><div class="prod">{cards}</div>'
            f'<div class="card"><h3>📈 Narx dinamikasi (so\'m/kg)</h3><form><select name="trend" onchange="this.form.submit()">{opts(TREND, tr)}</select></form><div class="cols">{cols}</div><small>Namunaviy ma\'lumot.</small></div>'
            f'<div class="card"><h3>🧮 Daromad hisoblagichi</h3><form><div class="grid"><div><label>Hosil (kg)</label><input name="qty" type="number" value="{qty:g}"></div>'
            f'<div><label>Narx (so\'m/kg)</label><input name="price" type="number" value="{price:g}"></div><div><label>Xarajat (so\'m)</label><input name="cost" type="number" value="{cost:g}"></div></div>'
            f'<button class="btn">Hisoblash</button></form><div class="out">💰 Tushum: {money(rv["total"])} so\'m\n📊 Sof foyda: {money(rv["profit"])} so\'m\n🚀 Rentabellik: {rv["roi"]}%</div></div>'
            f'<div class="card"><h3>➕ E\'lon qo\'shish</h3><form method="post" action="/market/add"><div class="grid"><div><label>Nomi</label><input name="name" required></div>'
            f'<div><label>Toifa</label><select name="cat">{opts(CATEGORIES, "")}</select></div><div><label>Narx (so\'m)</label><input name="price" type="number" min="1" required></div>'
            f'<div><label>Hudud</label><input name="region"></div><div><label>Telefon</label><input name="phone"></div></div><button class="btn">E\'lon berish</button></form></div>')
    return "🛒 Bozor", "Narxlarni solishtiring, mahsulotingizni vositachisiz soting.", body

def page_ai(q, form=None):
    question = (form or {}).get("question", [""])[0].strip(); ans = f'<div class="out">🤖 {E(ask_ai(question))}</div>' if question else ""
    return ("🤖 AI maslahatchi", "Ekin, kasallik, suv va bozor haqida so'rang.",
            f'<div class="card"><form method="post"><label>Savolingiz</label><textarea name="question" rows="4" required placeholder="Masalan: pomidor barglari sarg\'ayib ketyapti...">{E(question)}</textarea>'
            f'<button class="btn">Yuborish</button></form>{ans}</div>')

def page_notes(q, f=None):
    notes = load()["notes"]
    lst = "".join(f'<div class="note"><div><small>{E(n["d"])}</small><br>{E(n["t"])}</div><form method="post" action="/notes/del"><input type="hidden" name="i" value="{i}"><button class="btn ghost">✕</button></form></div>'
                  for i, n in enumerate(notes)) or '<div class="empty">Hali yozuv yo\'q. Bugungi ishni yozib qo\'ying ✍️</div>'
    return ("📓 Dala daftari", "Nima qildingiz? Yozib boring — hammasi saqlanadi.",
            f'<div class="card"><form method="post" action="/notes/add"><label>Yozuv</label><textarea name="t" rows="3" required></textarea><button class="btn">Saqlash</button></form></div>'
            f'<div class="card">{lst}</div>')

ROUTES = {"/": page_home, "/calendar": page_calendar, "/disease": page_disease, "/irrigation": page_irrigation,
          "/fertilizer": page_fertilizer, "/market": page_market, "/ai": page_ai, "/notes": page_notes}


class H(BaseHTTPRequestHandler):
    def send(self, code, body="", extra=None):
        b = body.encode("utf-8"); self.send_response(code); self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(b)))
        for k, v in (extra or {}).items(): self.send_header(k, v)
        self.end_headers(); self.wfile.write(b)

    def render(self, path, form=None, query=None):
        t, s, b = ROUTES[path](query or {}, form) if form is not None else ROUTES[path](query or {})
        return layout(path, t, s, b)

    def do_GET(self):
        u = urlparse(self.path)
        if u.path not in ROUTES: return self.send(404, layout("", "Topilmadi", "Bunday sahifa yo'q.", '<a class="btn" href="/">Bosh sahifa</a>'))
        self.send(200, self.render(u.path, query=parse_qs(u.query)))

    def do_POST(self):
        u = urlparse(self.path); n = min(int(self.headers.get("Content-Length", 0)), 20000)
        form = parse_qs(self.rfile.read(n).decode("utf-8", "replace")); g = lambda k: form.get(k, [""])[0].strip()
        back = lambda p: self.send(303, extra={"Location": p})
        if u.path == "/market/add":
            try: price = int(g("price"))
            except ValueError: price = 0
            if g("name") and price > 0 and g("cat") in CATEGORIES:
                with LOCK:
                    db = load(); db["market"].append([g("name")[:80], g("cat"), price, g("region")[:40] or "—", "Men", g("phone")[:30]]); save(db)
            return back("/market")
        if u.path == "/notes/add":
            if g("t"):
                with LOCK:
                    db = load(); db["notes"].insert(0, {"t": g("t")[:1000], "d": datetime.date.today().strftime("%d.%m.%Y")}); save(db)
            return back("/notes")
        if u.path == "/notes/del":
            with LOCK:
                db = load()
                if g("i").isdigit() and int(g("i")) < len(db["notes"]): db["notes"].pop(int(g("i"))); save(db)
            return back("/notes")
        if u.path in ("/disease", "/ai"): return self.send(200, self.render(u.path, form=form))
        self.send(404)

    def log_message(self, *a): pass


if __name__ == "__main__":
    port = int(os.getenv("PORT", "8000"))
    srv = ThreadingHTTPServer(("0.0.0.0", port), H)
    print(f"Dehqon Yordamchisi ishga tushdi: http://localhost:{port}  (to'xtatish: Ctrl+C)")
    if os.getenv("NO_BROWSER") != "1" and "PORT" not in os.environ and "RENDER" not in os.environ:
        threading.Timer(1, lambda: webbrowser.open(f"http://localhost:{port}")).start()
    srv.serve_forever()
