def von_to_dollor(von):
    dollor = von / 1400
    return dollor
oylik_von = int(input("koreyadagi oylik maoshingizni kiriting (von):"))
natija = von_to_dollor(oylik_von)
print (f"sizning maoshingiz taxminan { natija:.1f} dollor boladi")
