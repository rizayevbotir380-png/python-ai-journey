def viza_tekshir(topik, kiip,yillik_maosh):
    if kiip == 5 and yillik_maosh >= 52416000:
        return "tabriklaymiz! siz f-5-10 ( doimiy yashash vizasi) talablariga tayyorsiz!" 
    elif topik >= 4 and yillik_maosh >= 35000000:
        return "ajoyib! siz e-7-1 ishchi vizasi bilan koreya kompaniyasiga kirishga tayyorsiz!"
    else:
        return "harakat davom eting! Topik 4+, Kiip 5 va It loyihalar ustida ishlang."
def oylik_dollor (oylik_von):
     return oylik_von / 1400
print("=== KOREYA VIZA VA MAOSH MASLAHATCHISI ===")
oylik = int(input("Oylik maoshingizni kiriting (von): "))
topik = int(input("Topik darajangiz (0-6): "))
kiip = int(input("Kiip bosqichingiz (0-5): "))
yillik = oylik * 12
dollor = oylik_dollor(oylik)
holat = viza_tekshir(topik, kiip, yillik)
print(f"\nOylik maoshingiz: {dollor:.1f} USD | Yillik daromadingiz: { yillik:,} von")
print(f"viza xulosasi: {holat}" )
