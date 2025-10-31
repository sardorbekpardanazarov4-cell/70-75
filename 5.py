# ⚡ Bu dastur kommunal to‘lovlarni hisoblaydi
# Elektr, suv, gaz uchun miqdor kiritiladi va jami to‘lov hisoblanadi

class Payment:
    def __init__(self):
        # Xizmat turlari va ularning 1 birlik uchun narxlari
        self.rates = {"Elektr": 400, "Suv": 1000, "Gaz": 800}
        self.bills = {}  # Natijalar shu yerda saqlanadi

    # Har bir xizmat bo‘yicha hisoblash
    def hisobla(self, turi, miqdor):
        narx = self.rates[turi]
        jami = narx * miqdor
        self.bills[turi] = (miqdor, narx, jami)  # Ma’lumotni saqlaymiz

    # Jadval shaklida natijani chiqarish
    def jami_hisob(self):
        total = sum(v[2] for v in self.bills.values())
        print("Xizmat     | Miqdor | Narx (so‘m) | Jami (so‘m)")
        print("----------------------------------------------")
        for k, v in self.bills.items():
            print(f"{k:<10} | {v[0]:<6} | {v[1]:<10} | {v[2]}")
        print("----------------------------------------------")
        print(f"Umumiy to‘lov: {total} so‘m")


# Obyekt yaratamiz va foydalanuvchi kiritgan qiymatlar bilan hisoblaymiz
p = Payment()
p.hisobla("Elektr", int(input("Elektr (kVt): ")))
p.hisobla("Suv", int(input("Suv (m³): ")))
p.hisobla("Gaz", int(input("Gaz (m³): ")))
p.jami_hisob()
