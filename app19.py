# Bank karta tizimi

class BankKarta:
    def __init__(self, egasi, karta_raqami, balans):
        self.egasi = egasi
        self.karta_raqami = karta_raqami
        self.balans = balans

    def info(self):
        print("\n--- Karta Ma'lumotlari ---")
        print(f"Egası: {self.egasi}")
        print(f"Karta raqami: {self.karta_raqami}")
        print(f"Balans: {self.balans}$")

    def pul_qoshish(self, summa):
        self.balans += summa
        print(f"{summa}$ hisobga qo'shildi.")

    def pul_yechish(self, summa):
        if summa <= self.balans:
            self.balans -= summa
            print(f"{summa}$ yechildi.")
        else:
            print("Hisobda mablag' yetarli emas!")

    def otkazma(self, boshqa_karta, summa):
        if summa <= self.balans:
            self.balans -= summa
            boshqa_karta.balans += summa

            print(f"\n{summa}$ muvaffaqiyatli o'tkazildi.")
            print(f"Kimga: {boshqa_karta.egasi}")
        else:
            print("O'tkazma uchun mablag' yetarli emas.")


# Kartalar yaratish
karta1 = BankKarta("Shoxrux", "9860 1234 5678 0001", 1500)
karta2 = BankKarta("Ali", "9860 9999 8888 7777", 700)

# Ma'lumotlar
karta1.info()
karta2.info()

# Pul qo‘shish
karta1.pul_qoshish(500)

# Pul yechish
karta1.pul_yechish(300)

# O‘tkazma
karta1.otkazma(karta2, 400)

# Yakuniy holat
karta1.info()
karta2.info()# Bank karta tizimi

class BankKarta:
    def __init__(self, egasi, karta_raqami, balans):
        self.egasi = egasi
        self.karta_raqami = karta_raqami
        self.balans = balans

    def info(self):
        print("\n--- Karta Ma'lumotlari ---")
        print(f"Egası: {self.egasi}")
        print(f"Karta raqami: {self.karta_raqami}")
        print(f"Balans: {self.balans}$")

    def pul_qoshish(self, summa):
        self.balans += summa
        print(f"{summa}$ hisobga qo'shildi.")

    def pul_yechish(self, summa):
        if summa <= self.balans:
            self.balans -= summa
            print(f"{summa}$ yechildi.")
        else:
            print("Hisobda mablag' yetarli emas!")

    def otkazma(self, boshqa_karta, summa):
        if summa <= self.balans:
            self.balans -= summa
            boshqa_karta.balans += summa

            print(f"\n{summa}$ muvaffaqiyatli o'tkazildi.")
            print(f"Kimga: {boshqa_karta.egasi}")
        else:
            print("O'tkazma uchun mablag' yetarli emas.")


# Kartalar yaratish
karta1 = BankKarta("Shoxrux", "9860 1234 5678 0001", 1500)
karta2 = BankKarta("Ali", "9860 9999 8888 7777", 700)

# Ma'lumotlar
karta1.info()
karta2.info()

# Pul qo‘shish
karta1.pul_qoshish(500)

# Pul yechish
karta1.pul_yechish(300)

# O‘tkazma
karta1.otkazma(karta2, 400)

# Yakuniy holat
karta1.info()
karta2.info()