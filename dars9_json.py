import json
profil = {
    "ism": "Botir",
    "kurs": 1,
    "yonalish": "Computer Engineering",
    "maqsad": "Full-Stack Ai engineer"
}
with open("profil.json", "w", encoding="utf-8") as fayl:
    json.dump(profil, fayl, ensure_ascii=False, indent=4)
with open("profil.json", "r", encoding="utf-8") as fayl:
    oqilgan_profil = json.load(fayl)
    print("saqlangan malumot:", oqilgan_profil)
    print("Maqsad:", oqilgan_profil["maqsad"])