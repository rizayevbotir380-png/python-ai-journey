try:
    oylik = int(input("oylik maoshingizni kiriting (von):"))
    dollor = oylik / 1400
    print (f"siznning maoshingiz: {dollor:.1f} usd")
except ValueError:
    print ("xatolik! iltimos, harf emas faqat raqam kiriting( masalan: 3000000).")