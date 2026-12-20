class talaba:
    def __init__(self, ism, kurs, yonalish):
        self.ism = ism
        self.kurs =kurs
        self.yonalish = yonalish
    def tanishtir(self):
        return f"Salom, mening ismim {self.ism}. Men {self.kurs}-kurs {self.yonalish} talabasiman."
    def kursni_oshir(self):
        self.kurs += 1
talaba1 = talaba("Botir", 1, "Computer Engineering")
print(talaba1.tanishtir())
talaba1.kursni_oshir()
print(talaba1.tanishtir())