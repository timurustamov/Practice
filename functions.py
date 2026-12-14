

def greeting(a):
    return a


natija = greeting("Fuzayl")
print(natija)

# Demak Tepada ko'rdik Return faqatgina o'zi bo'lsa ham Funksiyani ichida (hech qanday printlarsiz) Unga yozilgan qiymat natija bo'lib chiqadi qachonki  Funksiya boshqa Objectga tenglanganda, agar U tenglanmasa va return faqat o'zi bo'lsa Funksiyani ichida unda U chiqmaydi, ya'ni qachonki Funksiya chaqirilganda
# Biz bilamiz faqatgina Print chiqa oladi xolos Natija sifatida, ya'ni Funksiyani ichida Printni o'zi bo'lsa ham va keyin funksiya chaqirilib ishga tushsa U chiqadi.


# 2-holat

def salomlashish():
    print("hello man")
    # return "hello bro"


word = salomlashish()
print("word:", word)

""" Demak bir narsa aniq bo'ldi: Oddiy qilib tushunishga Harakat Qilamiz "Return"- bu Tenglanyatgan 
Objectning "Printi" desak bo'lar ekan, O'zimizning "print" esa bu o'sha oldingi asosiy Funksiyani "printi" desak bo'lar ekan.
Nimaga Bunday Deyapmiz chunki Natijalarda Ko'rgan Bo'lsak, Funksiyani ichida "print" bor bo'lsa va Ushbu Funksiya Boshqa 
Objectga Tenglansa "print" natija bo'lib chiqyapti ammo Pasdan "None" ham chiqyapti "Return" yo'qligi uchun, Bu yerda
Katta ehtimol bilan Python engine Ko'dlarni Har bir Liniyasini Run qilib ketyatganida Bu yerda "salomlashish()" nomli Funksiyani o'qib va 
Uni Chaqirilyapti deb O'ylaydi va shu sabab Uni chiqarib yubora veradi Garchi U boshqa Objectga Tenglanyatgan bo'lsa ham.

Endi Returnga qaytadigan bo'lsak - Funksiya boshqa Objectga tenglansa Keyin shu Boshqa Object chaqirilganda keyin shu Returnga Yozilgan qiymat chiqmoqda, bo'lmasam Chiqmayapti, ya'ni Bundan 
Kelib chiqyaptiki "Return" bu xuddi o'sha Tenglanyatgan Objectning "Printi" bo'lmoqda
  """


def say():
    print("great man")


say()


def salomAytish(Ism, Yosh):
    if (Ism == "Timur" and Yosh == 20):
        print(f"He is {Ism} and he is {Yosh} years old")
    elif (Ism == "Fuzayl" and Yosh == 21):
        print(f"He is {Ism} and he is {Yosh} years old")
    else:
        print(f"He is {Ism} and he is {Yosh} years old")


salomAytish("Ali", 25)


print("="*30)


for i in range(0, 5):
    print(i)


nom = "Constantinople"
for i in range(0, 5):
    print(f" {nom} was greatest city in the world. ")


for out in range(1, 6):
    for ins in range(1, 11):
        print(f"{out} X {ins} = {out * ins}")


""" FUNCTIONS
(1) DEFINE vs CALL
(2) Parameter vs Argument
(3) Keyword and Default Arguments
(4) Scope 
"""


print("=========== DEFINE (Parameter) vs CALL (argument) =============   ")
# build in function > print(), type()
# Function - reusable block of code - Funksiya bu ma'lum bir Mantiqni ishga tushirib beruvchi Kod blok xisoblanadi
# Instead of Block {} in Java, Python uses indentation!


# DEFINE - Parameter

def askHealth(a):
    print(f"How do you do {a} today")


def askingHealth(b):
    print("Asking Health is executed")
    return f"Hello {b}"


# CALL - Argument
askHealth("Timur")


natija = askingHealth("Fuzayl")
print("natija:", natija)


print("============= Keyword and Default Arguments ==============   ")


def give_greet(name, age = 20): # Bu narsa shu "Default Argument" xisoblanar ekan ya'ni, argumentni Funksiyani o'zidayoq Qavs ichiga yozib ketish, Lekin shunisi ma'lum bo'ldiki agar CALL qilinyatganda Bu Parametrga Argument berilgan bo'lsa Unda bu default Value ga qaralmas ekan O'sha Argumentdagi so'z olinar ekan
    print("give_greet is executed")
    return f"Hi {name}, you are {age} years old"



#CALL 
result3 = give_greet(name="Justin", age = 28)  # Demak Keyword Argumentlar shular ekan ya'ni Funksiyani CALL qismida Argumentlarni Aniq aniq qilib yozib olishni anglatar ekan ya'ni name = "Justin" qilib, bundan asosiy sabab nima edi? Asosiy sabab shuki bunday qilish ko'dimizg Aniqlik beradi, Tasavvur qilaylik shuday Argumentni o;zini yozib ketyapmiz, Keyin bir kun adashib Almashtirib yozib yubordik shunda endi mana shu holatda Xatolik bo'ladi, Funksiya boshqa Argumentni olib qo'yadi, Agar biz Har bir Argumentga O'z Parametrini tenglab Yozsak shunda Umuman adashish bo'lmaydi, Xatto almshtirib qo'yilsa ham Funksiya Ularda Aniq Nomlanishni ko'rib ularni To'g'ri chiqaraveradi
print("result3:", result3)



""" result4 = give_greet("John") 
print("result4:",result4) """





print("================  Scope  ================   ")

# Scope - tushunchasi bilamiz Avval qiymatni Funksiyani o'zidan qidiradi, keyin Uni parametridan qidiradi, va unda ham Topa olmasa ana keyin Tashqardan qidiradi.

b = 100   #3

#DEFINE
def calculate(a):  #2
    c = a * b  #1
    print(f"the value c: {c}")


#CALL
calculate(5)





person = {
    "name": "Timur",
    "age": 20,
    "hobby": "Football",
}

print(person["name"])


person["hobby"] = "Basketball"
print(person["hobby"])

print(person)
