eslatma = input("Bugungi asosiy vazifangizni yozing:")
with open("eslatma.txt", "a", encoding="utf-8") as fayl:
    fayl.write(eslatma + "\n")
with open("eslatma.txt", "r", encoding="utf-8") as fayl:
    matn = fayl.read()
    print("\nSaqlangan eslatmalar:")
    print(matn)