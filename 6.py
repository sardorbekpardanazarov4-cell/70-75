# ☎️ Bu dastur telefon kontaktlarini boshqaradi
# Kontakt qo‘shish, qidirish, o‘chirish imkoniyatlari mavjud

class Contacts:
    def __init__(self):
        self.contacts = []  # Barcha kontaktlar ro‘yxat ko‘rinishida saqlanadi

    def qoshish(self, ism, raqam):
        # Kontaktni ro‘yxatga qo‘shadi
        self.contacts.append({"ism": ism, "raqam": raqam})
        print("Kontakt qo‘shildi.")

    def qidirish(self, ism):
        # Ism orqali qidiradi
        for c in self.contacts:
            if c["ism"] == ism:
                print(f"{c['ism']}: {c['raqam']}")
                return
        print("Kontakt topilmadi.")

    def ochirish(self, ism):
        # Ism bo‘yicha kontaktni o‘chiradi
        for c in self.contacts:
            if c["ism"] == ism:
                self.contacts.remove(c)
                print("Kontakt o‘chirildi.")
                return
        print("Bunday kontakt yo‘q.")


# Asosiy menyu
tel = Contacts()

while True:
    print("\n1 - qo‘shish\n2 - qidirish\n3 - o‘chirish\n4 - chiqish")
    tanlov = input("Tanlang: ")

    try:
        if tanlov == "1":
            tel.qoshish(input("Ism: "), input("Raqam: "))
        elif tanlov == "2":
            tel.qidirish(input("Ism: "))
        elif tanlov == "3":
            tel.ochirish(input("Ism: "))
        elif tanlov == "4":
            break
        else:
            print("Noto‘g‘ri tanlov!")
    except Exception as e:
        print("Xatolik:", e)
