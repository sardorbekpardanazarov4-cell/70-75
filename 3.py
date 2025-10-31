#  Bu dastur valyuta konvertori bo‘lib,
# foydalanuvchidan valyuta turi va miqdorini olib,
# uni so‘mga aylantiradi

# Har bir valyuta uchun so‘mda kurs qiymati
rates = {
    "USD": 12800,   # 1 dollar = 12800 so‘m
    "EUR": 13600,   # 1 yevro = 13600 so‘m
    "RUB": 140      # 1 rubl = 140 so‘m
}

# Valyutani so‘mga aylantiruvchi funksiya
def convert(amount, from_currency):
    if from_currency in rates:             # Agar valyuta mavjud bo‘lsa
        return amount * rates[from_currency]  # Hisoblash
    else:
        return None  # Bunday valyuta yo‘q


# Foydalanuvchidan ma’lumot olish
valyuta = input("Valyuta turi (USD/EUR/RUB): ").upper()
miqdor = float(input("Miqdor: "))

# Natijani hisoblash
natija = convert(miqdor, valyuta)

# Ekranga chiqarish
if natija:
    print(f"{miqdor} {valyuta} = {natija:.2f} so‘m")
else:
    print("Noto‘g‘ri valyuta turi kiritildi!")
