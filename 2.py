#  Bu dastur mashina ijarasi tizimini modellashtiradi
# Mashina, mijoz va ijarani hisoblovchi klasslar orqali ishlaydi

class Car:
    # Mashina ma’lumotlarini saqlovchi klass
    def __init__(self, model, yil, narx):
        self.model = model  # Mashina modeli
        self.yil = yil      # Ishlab chiqarilgan yil
        self.narx = narx    # Ijaraning 1 soatlik narxi


class Customer:
    # Mijoz ma’lumotlarini saqlaydi
    def __init__(self, ism, id):
        self.ism = ism  # Mijoz ismi
        self.id = id    # Mijozning ID raqami


class RentalService:
    # Ijara jarayonini boshqaruvchi klass
    def rent_car(self, mijoz, mashina, soat):
        # Umumiy summani hisoblash
        summa = mashina.narx * soat
        print(f"\nMijoz: {mijoz.ism} (ID: {mijoz.id})")
        print(f"Ijaraga olingan mashina: {mashina.model} ({mashina.yil})")
        print(f"Ijaraning umumiy summasi: {summa} so‘m")


# Ma’lumotlarni foydalanuvchidan olish
ism = input("Mijoz ismi: ")
id = input("Mijoz ID: ")
model = input("Mashina modeli: ")
yil = int(input("Mashina yili: "))
narx = int(input("Narx (soatiga): "))
soat = int(input("Ijaraga olingan vaqt (soat): "))

# Obyektlar yaratish
mijoz = Customer(ism, id)
mashina = Car(model, yil, narx)
servis = RentalService()

# Ijarani bajarish
servis.rent_car(mijoz, mashina, soat)
