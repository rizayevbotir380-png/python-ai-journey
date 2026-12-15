import requests
def jonli_kurs_ol():
    try:
        url = "https://open.er-api." + "com" + "/v6/latest/USD"
        javob = requests.get(url).json()
        return javob ["rates"]["KRW"], javob["rates"] ["UZS"]
    except Exception:
        return 1320, 12800
def viza_tekshir(topik,kiip, yillik_von):
    if kiip == 5 and yillik_von>= 52416000:
        return "f-5-10(Doimiy yasash vizasi) talablariga tayyorsiz!"
    elif topik >= 4 and yillik_von >= 3500000:
        return "E-7-1(ishchi vizasi) bilan kompaniyaga kirishga tayyorsiz!"
    else:
        return "topik 4+, kiip 5 va AI loyhalar ustida ishlashni davom eting."
print("=== JONLI KURS VA KOREYA VIZ KALKULYATORI ===")
krw_kurs, uzs_kurs =jonli_kurs_ol()
print(f"Bugungi jonli kurs: 1usd = {krw_kurs:.1f} KRW | {uzs_kurs:,.0f}UZS\n")
try:
    oylik = int(input("oylik maoshingizni kiriting (von):"))
    topik = int(input("topik darajangiz (0-6):"))
    kiip = int(input("Kiip bosqichingiz (0-5):"))
    dollor = oylik/ krw_kurs
    som = dollor * uzs_kurs
    yillik = oylik *12
    print (f"\n0oylik maosh: {dollor:.1f} USD ({som:,.0f})")
    print (f"Yillik daromad: {yillik:,} von")
    print(f"Viza xulosasi: {viza_tekshir(topik, kiip, yillik)}")
except ValueError:
    print("Xatolik! Iltimos, faqat raqam kiriting.")