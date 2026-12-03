"""Ma'lumotlar: ekinlar, kasallik belgilari, bozor."""

CROPS = {
    "Paxta": {"plant": "4-aprel", "harvest": "Sentyabr–oktyabr", "water": 6500, "npk": (150, 100, 60), "tip": "Chigit sepishdan oldin tuproq harorati 12°C dan yuqori bo'lsin."},
    "Bug'doy": {"plant": "Oktyabr (kuzgi)", "harvest": "Iyun–iyul", "water": 4500, "npk": (180, 90, 60), "tip": "Kuzda ekilgan bug'doy qishdan oldin 3–4 barg chiqarsin."},
    "Pomidor": {"plant": "Mart (ko'chat), may (dalaga)", "harvest": "Iyul–sentyabr", "water": 7000, "npk": (200, 120, 250), "tip": "Tomchilatib sug'orish kasallikni kamaytiradi."},
    "Kartoshka": {"plant": "Mart–aprel", "harvest": "Iyun–iyul", "water": 5500, "npk": (150, 100, 200), "tip": "Urug'lik tuganakni oldindan o'stirib oling."},
    "Sabzi": {"plant": "Mart yoki iyul", "harvest": "Iyun yoki oktyabr", "water": 4000, "npk": (90, 80, 120), "tip": "Urug'ni sayoz ekib, nam saqlang."},
    "Piyoz": {"plant": "Mart", "harvest": "Iyul–avgust", "water": 4000, "npk": (120, 80, 100), "tip": "Barglari yotganda sug'orishni to'xtating."},
    "Makkajo'xori": {"plant": "Aprel–may", "harvest": "Avgust–sentyabr", "water": 5500, "npk": (180, 80, 60), "tip": "Gullash davrida suv tanqisligi bo'lmasin."},
    "Uzum": {"plant": "Mart (ko'chat)", "harvest": "Avgust–sentyabr", "water": 5000, "npk": (90, 60, 120), "tip": "Bahorda butash va kuzda ko'mishni unutmang."},
}

REGIONS = {"Janub (Surxondaryo, Qashqadaryo)": 0, "O'rta (Toshkent, Samarqand)": 7, "Shimol (Xorazm, Qoraqalpog'iston)": 14}

SYMPTOMS = {
    "y": "Barg sarg'ayishi", "d": "Barglarda qora dog'lar", "k": "Oq kukun qoplami", "b": "Barg buralishi",
    "s": "Poya so'lishi", "c": "Mevada chirish", "h": "Mayda hasharotlar", "o": "O'sishdan qolish",
}
DISEASES = {
    "y": ("Azot yetishmovchiligi yoki ortiqcha suv", "Azotli o'g'it bering, drenajni tekshiring."),
    "d": ("Zamburug'li dog'lanish (alternarioz)", "Zararlangan barglarni olib tashlang, mis asosidagi fungitsid qo'llang."),
    "k": ("Un shudring", "Ventilyatsiyani yaxshilang, oltingugurtli preparat sepish mumkin."),
    "b": ("Shira yoki virus", "Shirani tekshiring, hasharotga qarshi vosita qo'llang."),
    "s": ("Ildiz chirishi yoki fuzarioz", "Sug'orishni kamaytiring, kasal o'simlikni olib tashlang."),
    "c": ("Fitoftoroz / kul chirik", "Namlikni kamaytiring, kasal mevalarni yo'q qiling."),
    "h": ("Shira, o'rgimchakkana yoki oqqanot", "Biologik yoki tegishli insektitsid qo'llang."),
    "o": ("Oziq moddalar yetishmasligi, tuproq muammosi", "Tuproq tahlili qiling, fosfor-kaliy o'g'iti bering."),
}

CATEGORIES = ["Sabzavot", "Meva", "Don", "Texnika", "Urug'", "O'g'it"]

# (nomi, toifa, narx, hudud, sotuvchi, telefon)
MARKET = [
    ["Pomidor", "Sabzavot", 6500, "Toshkent", "Aziz", ""],
    ["Pomidor", "Sabzavot", 5800, "Farg'ona", "Dilnoza", ""],
    ["Kartoshka", "Sabzavot", 4200, "Samarqand", "Bobur", ""],
    ["Sabzi", "Sabzavot", 3000, "Jizzax", "Nodir", ""],
    ["Piyoz", "Sabzavot", 3500, "Andijon", "Sardor", ""],
    ["Olma", "Meva", 9000, "Toshkent", "Malika", ""],
    ["Uzum", "Meva", 12000, "Samarqand", "Rustam", ""],
    ["Anor", "Meva", 14000, "Surxondaryo", "Gulnora", ""],
    ["Bug'doy", "Don", 4300, "Qashqadaryo", "Qahramon", ""],
    ["Makkajo'xori", "Don", 3800, "Sirdaryo", "Jasur", ""],
    ["Mini traktor", "Texnika", 85_000_000, "Toshkent", "Agro-Servis", ""],
    ["Tomchi sug'orish to'plami", "Texnika", 3_200_000, "Namangan", "AquaUz", ""],
    ["Pomidor urug'i (1 kg)", "Urug'", 1_800_000, "Toshkent", "SeedUz", ""],
    ["Mochevina (50 kg)", "O'g'it", 260_000, "Navoiy", "AgroKimyo", ""],
    ["Superfosfat (50 kg)", "O'g'it", 210_000, "Qo'qon", "SuperFos", ""],
]
TREND = {
    "Pomidor": [5200, 5600, 6100, 6500, 6300, 6800], "Kartoshka": [3800, 3900, 4100, 4200, 4400, 4200],
    "Sabzi": [2600, 2700, 2900, 3000, 3100, 3000], "Olma": [8200, 8500, 8800, 9000, 9400, 9000],
    "Uzum": [10500, 11000, 11800, 12000, 12500, 12000],
}
