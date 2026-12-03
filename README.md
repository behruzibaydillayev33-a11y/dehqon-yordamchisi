# 🌾 Dehqon Yordamchisi

O'zbek dehqonlari uchun veb-ilova: ekin kalendari, kasallik tashxisi, sug'orish va o'g'it hisoblagichlari,
bozor (narxlar va e'lonlar), AI maslahatchi va dala daftari.

**Faqat Python standart kutubxonasi** — hech qanday paket o'rnatish shart emas.

## Imkoniyatlar
- 📅 Ekin kalendari (hududga qarab)
- 🩺 Belgilar bo'yicha kasallik tashxisi
- 💧 Sug'orish va 🧪 o'g'it hisoblagichlari
- 🛒 Bozor: qidiruv, filtr, saralash, narx grafigi, daromad hisoblagichi, e'lon qo'shish
- 🤖 AI maslahatchi (Anthropic Claude API)
- 📓 Dala daftari (fayl orqali saqlanadi)
- 🌤️ Fasl bo'yicha maslahat, telefon uchun moslashuv, qorong'i rejim

## Ishga tushirish
```bash
git clone https://github.com/<foydalanuvchi>/<repo>.git
cd <repo>
python app.py          # Windows'da ba'zan: py app.py
```
Brauzerda: http://localhost:8000

### AI ni yoqish (ixtiyoriy)
```bash
export ANTHROPIC_API_KEY=sk-ant-...     # Windows: set ANTHROPIC_API_KEY=...
python app.py
```
Kalitni hech qachon kodga yoki GitHub'ga yozmang. Kalitsiz ham qolgan hamma bo'limlar ishlaydi.

### Sozlamalar
| O'zgaruvchi | Ma'nosi | Standart |
|---|---|---|
| `PORT` | Server porti | `8000` |
| `DB_PATH` | Ma'lumotlar fayli | `dehqon_db.json` |
| `ANTHROPIC_API_KEY` | AI uchun kalit | — |
| `ANTHROPIC_MODEL` | AI modeli | `claude-sonnet-5-5` |

## Tuzilma
```
app.py          # server va sahifalar
logic.py        # hisob-kitoblar
data.py         # ekinlar, kasalliklar, bozor ma'lumotlari
design.css      # dizayn
tests/          # testlar
```

## Testlar
```bash
python -m unittest discover -s tests -v
```

## Internetga chiqarish
`render.yaml` tayyor: [Render](https://render.com) → New → Web Service → shu repo.
Start command: `python app.py`, `ANTHROPIC_API_KEY` ni Environment bo'limiga kiriting.
Bepul bulut tarifida fayl tizimi vaqtincha bo'ladi, shuning uchun e'lonlar va daftar qayta ishga tushganda yo'qolishi mumkin.

## Eslatma
Bozor narxlari va narx grafigi — namunaviy ma'lumot. Sug'orish va o'g'it hisoblari taxminiy;
aniq qaror uchun agronom va tuproq tahlili bilan maslahatlashing.

## Litsenziya
MIT — [LICENSE](LICENSE) faylini ko'ring.
