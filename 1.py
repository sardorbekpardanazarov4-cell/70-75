#  Bu dastur "To‘ti" nomli klassni yaratadi
# U to‘tining ismi, yoshi va rangi haqida ma’lumot saqlaydi
# Gapirish va uchish funksiyalari orqali to‘ti xatti-harakatlarini modellashtiradi

class Toti:
    # __init__ metodi — obyekt yaratilganda avtomatik ishlaydi
    def __init__(self, ism, yosh, rang):
        self.ism = ism      # To‘tining ismi
        self.yosh = yosh    # To‘tining yoshi
        self.rang = rang    # To‘tining rangi

    # To‘ti gapiradigan funksiya
    def gapir(self, soz):
        # Foydalanuvchi kiritgan so‘zni to‘ti takrorlaydi
        print(f"{self.ism} dedi: {soz}")

    # To‘ti uchishini bildiruvchi funksiya
    def uch(self):
        print(f"{self.ism} osmonga uchib ketdi! 🕊️")


# Obyekt (to‘ti) yaratamiz
toti1 = Toti("Kesha", 2, "yashil")

# To‘tining gapirishi
toti1.gapir("Salom, dunyo!")

# To‘tining uchishi
toti1.uch()
