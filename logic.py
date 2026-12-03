"""Hisob-kitoblar (frontend ham, backend ham shu yerdan foydalanadi)."""
from data import CROPS, DISEASES, MARKET


def irrigation(crop: str, area: float, soil: float, temp: float) -> dict:
    f = 1.25 if temp > 35 else 1.1 if temp > 28 else 0.8 if temp < 18 else 1.0
    m3 = CROPS[crop]["water"] * area * soil * f
    freq = "har 5–7 kunda" if soil > 1 else "har 10–14 kunda" if soil < 1 else "har 7–10 kunda"
    return {"m3": round(m3), "freq": freq, "drip": round(m3 * 0.6)}


def fertilizer(crop: str, area: float, yield_t: float) -> dict:
    k = yield_t / 5
    n, p, kk = (x * area * k for x in CROPS[crop]["npk"])
    return {"n": round(n), "p": round(p), "k": round(kk),
            "urea": round(n / 0.46), "superphosphate": round(p / 0.20), "potash": round(kk / 0.60)}


def diagnose(codes: list[str]) -> list[tuple[str, str]]:
    return [DISEASES[c] for c in codes if c in DISEASES]


def revenue(qty: float, price: float, cost: float) -> dict:
    total = qty * price
    profit = total - cost
    return {"total": round(total), "profit": round(profit), "roi": round(profit / cost * 100) if cost > 0 else 0}


def search_market(items, q="", cat="", region="", sort="p1"):
    q = q.lower().strip()
    out = [x for x in items if (not q or q in x[0].lower()) and (not cat or x[1] == cat) and (not region or x[3] == region)]
    key = {"p1": lambda x: x[2], "p2": lambda x: -x[2], "n": lambda x: x[0].lower()}.get(sort, lambda x: x[2])
    return sorted(out, key=key)
