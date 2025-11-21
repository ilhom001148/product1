class product:
    def __init__(self,title,price,year):
        self.title=title
        self.price=price
        self.year=year

    def info(self):
        print(f" title:{self.title},price:{self.price},year:{self.year}")

class phone(product):
    def __init__(self,title,price,year,camera):
        super().__init__(title,price,year)
        self.camera=camera

s1=phone("iphone","1000","2024","50")
# s1.info()

class laptop(product):
    def __init__(self,title,price,year,ram):
        super().__init__(title,price,year)
        self.ram=ram
s2=laptop("asus","500",2025,16)
# s2.info()

class tv(product):
    def __init__(self,title,price,year,dyum):
        super().__init__(title,price,year)
        self.dyum=dyum
s3=tv("samsung",300,2023,42)
# s3.info()

mahsulotlar=[]
telefonlar=[]
noutbooklar=[]
televizorlar=[]

def view_product():
    if not mahsulotlar:
        print("mahsulot yoq")
        return
    for i in mahsulotlar:
        print(f'title:{i.title} price:{i.price} year:{i.year}')

def add_product():
    title=input("nomi:")
    price=int(input("narxi:"))
    year=int(input("mahsulot yili:"))
    mahsulotlar.append(product(title,price,year))
    print("mahsulot qo'shildi")

def update_product():
    title=input("tahrirlanadigan mahsulot:")

    for i in mahsulotlar:
        if i.title==title:
            print("1.nomini o'zgartirish")
            print("2.narxini o'zgartirish")
            print("3.yilini o'zgartirish")

            tanlang=input("tanlang")

            if tanlang=="1":
                i.title=input("yangi nomi")
            elif tanlang=="2":
                i.price=int(input("yangi narxi"))
            elif tanlang=="3":
                i.year=int(input("yangi yili"))
            else:
                print("noto'g'ri tanlov")
                return
            print("mahsulot yangilandi")
            return
    print("mahsulot topilmadi")

def delete_product():
    title=input("o'chiriladigan mahsulot nomi:")
    for i in mahsulotlar:
        if i.title==title:
            mahsulotlar.remove(i)
            print("kontakt o'chirildi")
            return
    print("mahsulot topilmadi")

def product_menu():
    while True:
        print("\n---mahsulot menyusi---")
        print("1.mahsulot ko'rish")
        print("2.mahsulot qo'shish")
        print("3.mahsulot tahrirlash")
        print("4.mahsulotni o'chirish")
        print("5.orqaga")

        tanlov=input("tanlang:")

        if tanlov=="1":
           view_product()
        elif tanlov=="2":
           add_product()
        elif tanlov=="3":
           update_product()
        elif tanlov=="4":
           delete_product()
        elif tanlov=="5":
            break
        else:
            print("noto'g'ri tanlov")

def view_phone():
    if not telefonlar:
        print("mahsulot yoq")
        return
    for i in telefonlar:
        print(f"title:{i.title} price:{i.price} yeaar:{i.year} camera:{i.camera}")

def add_phone():
    title=input("nomi:")
    price=int(input("narxi:"))
    year=int(input("yili"))
    camera=int(input("kamerasi (mp)"))

    telefonlar.append(phone(title,price,year,camera))
    print("mahsulot qo'shildi")

def update_phone():
    title=input("tahrirlanadigan telefon nomi")

    for i in telefonlar:
        if i.title==title:
            print("1.nomini o'zgartirish")
            print("2.narxini o'zgartirish")
            print("3.yilini o'zgartirish")
            print("4.kamerasini o'zgartirish")

            tanlang=input("tanlang:")

            if tanlang=="1":
                i.title=input("yangi telefon nomi:")
            elif tanlang=="2":
                i.price=int(input("yangi narxi:"))
            elif tanlang=="3":
                i.year=int(input("yangi yili:"))
            elif tanlang=="4":
                i.camera=int(input("kamera (mp):"))
            else:
                print("noto'g'ri tanlov")
                return
            print("mahsulot yangilandi")
            return
    print("mahsulot topilmadi")

def delete_phone():
    title=input("o'chiriladigan telefon nomi:")

    for i in telefonlar:
        if i.title==title:
            telefonlar.remove(i)
            print("telefon o'chirildi")
            return
    print("telefon topilmadi")

def phone_menu():
    while True:
        print("\n---telefon menyusi---")
        print("1.telefonlarni ko'rish")
        print("2.telefon qo'shish")
        print("3.telefon tahrirlash")
        print("4.telefon o'chirish")
        print("5.orqaga")

        tanlov=input("tanlang:")
        if tanlov=="1":
           view_phone()
        elif tanlov=="2":
           add_phone()
        elif tanlov=="3":
           update_phone()
        elif tanlov=="4":
           delete_phone()
        elif tanlov=="5":
           break
        else:
           print("noto'g'ri tanlov")


def view_laptop():
    if not noutbooklar:
        print("noutbook yoq")
        return
    for i in noutbooklar:
        print(f"title:{i.title} price:{i.price} year:{i.year} ram:{i.ram}")

def add_laptop():
    title=input("nomi:")
    price=int(input("narxi:"))
    year=int(input("yili:"))
    ram=int(input("ram:"))

    noutbooklar.append(laptop(title,price,year,ram))
    print("noutbook qo'shildi")

def update_laptop():
    title=input("tahrirlanadigan noutbook nomi:")

    for i in noutbooklar:
        if i.title==title:
            print("1.nomini o'zgartirish")
            print("2.narxini o'zgartirish")
            print("3.yilini o'zgartirish")
            print("4.ramini o'zgartish")

            tanlang=input("tanlang:")

            if tanlang=="1":
                i.title=input("yangi nomi")
            elif tanlang=="2":
                i.price=int(input("narxini kiriting"))
            elif tanlang=="3":
                i.year=int(input("yilini kiriting"))
            elif tanlang=="4":
                i.ram=int(input("ramini kiriting"))
            else:
                print("noto'g'ri tanlov")
                return
            print("noutbook yangilandi")
            return
    print("noutbook topilmadi")

def delete_laptop():
    title=input("o'chiriladigan noutbook nomi")

    for i in noutbooklar:
        if i.title==title:
            noutbooklar.remove(i)
            print("noutbook o'chirildi")
            return
    print("noutbook topilmadi")


def laptop_menu():
    while True:
        print("\n---noutbook menyusi---")
        print("1.noutbooklarni ko'rish")
        print("2.noutbook qo'shish")
        print("3.noutbook tahrirlash")
        print("4.noutbook o'chirish")
        print("5.orqaga")

        tanlov=input("tanlang:")

        if tanlov=="1":
            view_laptop()
        elif tanlov=="2":
            add_laptop()
        elif tanlov=="3":
            update_laptop()
        elif tanlov=="4":
            delete_laptop()
        elif tanlov=="5":
            break
        else:
            print("noto'g'ri tanlov")

def view_tv():
    if not televizorlar:
        print("televizor yoq")
        return
    for i in televizorlar:
        print(f"title:{i.title} price:{i.price} year:{i.year} dyum:{i.dyum}")

def add_tv():
    title=input("nomini kiriting:")
    price=int(input("narxini kiriting:"))
    year=int(input("yilini kiriting:"))
    dyum=int(input("dyum ni kiriting:"))

    televizorlar.append(tv(title,price,year,dyum))
    print("tv qo'shildi")

def update_tv():
    title=input("tahrirlanadigan tv nomi:")

    for i in televizorlar:
        if i.title==title:
            print("1.nomini o'zgartirish")
            print("2.narxini o'zgartirish")
            print("3.yilini o'zgartirish")
            print("4.dyumini o'zgartirish")

            tanlang=input("tanlang")

            if tanlang=="1":
                i.title=input("yangi tv nomi")
            elif tanlang=="2":
                i.price=int(input("yangi tv narxi"))
            elif tanlang=="3":
                i.year=int(input("yangi tv yili"))
            elif tanlang=="4":
                i.dyum=int(input("yangi tv dyumi"))
            else:
                print("noto'g'ri tanlov")
                return
    print("tv topilmadi")

def delete_tv():
    title=input("o'chiriladigan tv nomi:")

    for i in televizorlar:
        if i.title==title:
            televizorlar.remove(i)
            print("televizor o'chirildi")
            return
    print("televizor topilmadi")

def tv_menu():
    while True:
        print("\n---televizor menyusi---")
        print("1.televizorlarni ko'rish")
        print("2.televizor qo'shish")
        print("3.televizor tahrirlash")
        print("4.televizor o'chirish")
        print("5.orqaga")

        tanlov=input("tanlang:")
        if tanlov=="1":
            view_tv()
        elif tanlov=="2":
            add_tv()
        elif tanlov=="3":
            update_tv()
        elif tanlov=="4":
            delete_tv()
        elif tanlov=="5":
            break
        else:
            print("noto'g'ri tanlov")

def main_menu():
    while True:
        print("\n---asosiy menyu---")
        print("1.mahsulot bo'limi")
        print("2.telefon bo'limi")
        print("3.noutbook bo'limi")
        print("4.televizor bo'limi")
        print("5.chiqish")

        tanlov=input("tanlang:")

        if  tanlov=="1":
            product_menu()
        elif tanlov=="2":
            phone_menu()
        elif tanlov=="3":
            laptop_menu()
        elif tanlov=="4":
            tv_menu()
        elif tanlov=="5":
            break
        else:
            print("xato")
main_menu()
