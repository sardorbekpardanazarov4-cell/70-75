# Bu dastur do‘kon savatchasini boshqaradi
# Mahsulot qo‘shish, o‘chirish va jami narxni ko‘rsatadi

# Savatchaga mahsulot qo‘shuvchi funksiya
def add_item(cart, nom, narx):
    cart.append({"nomi": nom, "narx": narx})  # Lug‘at shaklida saqlanadi

# Mahsulotni o‘chiruvchi funksiya
def remove_item(cart, nom):
    for i in cart:
        if i["nomi"] == nom:
            cart.remove(i)
            print("Mahsulot o‘chirildi.")
            return
    print("Bunday mahsulot topilmadi.")

# Savatchadagi jami narxni hisoblovchi funksiya
def total_price(cart):
    return sum(i["narx"] for i in cart)


# Bo‘sh savatcha
cart = []

# Asosiy menyu
while True:
    print("\n1 - mahsulot qo‘shish\n2 - mahsulotni o‘chirish\n3 - umumiy narx\n4 - chiqish")
    tanlov = input("Tanlang: ")

    if tanlov == "1":
        nom = input("Mahsulot nomi: ")
        narx = int(input("Narxi: "))
        add_item(cart, nom, narx)
    elif tanlov == "2":
        nom = input("O‘chiriladigan mahsulot nomi: ")
        remove_item(cart, nom)
    elif tanlov == "3":
        print(f"Savatchadagi jami narx: {total_price(cart)} so‘m")
    elif tanlov == "4":
        break
    else:
        print("Noto‘g‘ri tanlov!")
