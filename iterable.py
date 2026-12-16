print("======= Iterable Objects and RANGE =======")
# Iterable Objects --> string, dict, tuple, list, range, map, filter


range_obj = range(3)
print(range_obj)

for letter in "MIT":
    print(f"the letter: {letter}")
for ele in range_obj:
    print(f"the element: {ele}")


print("======= DICTIONARY =======")

# Dictionary is JSON  object
person = {"name": "Timur", "age": 20, "single": True}
person_obj = dict(name="Fuzayl", age=21, single=True)

print(person)
print(person_obj)


print(person["name"]  )
print(person_obj["name"] )

name = person["name"]
print(name)

""" 
hobby = person_obj["hobby"]
print(hobby)  """



# Demak bu tepadegi Aynan Dictionary (Objectdagi) dagi Key lar orqali "Value" ni olvolish Uslubi ekan, Va yana Agar biz bu uslubda Biror bir qo'shilmagan Keyni ko'rmoqchi bo'lsak Unda Terminal Bizga xatolik chiqarmoqda, Lekin boshqa Bir "Get" degan Method bor Unda Bunday Holat bo'lmaydi, Unda "none" chiqaradi  

# Bundan Tashqari Aynan shu Dictionaryni o'zini "Get" nomli Methodi  bor shu Method orqali ham Keyni ni ushlab Valueni olish mumkin, faqat Unda Qavsni o'zi bo'ladi va bu Method qo'shilmagan Key va Valuelarni Error qilib emas balki "None" qilib chiqaradi

ism = person_obj.get("name")
print(ism)

balance = person_obj.get("balance")
print(balance)  

hoxish = person_obj.get("hoxish", "bor yoq emas")
print(hoxish)

# Get ni yana zor tomoni Biz mashu qatnashmagan Key va Valuelarni ham bohshqa yo'l orqali chiqarishga yordam beradi, ya'ni Deafult Value berish orqali, Misol uchun tepada "Hoxish" so'raldi lekin U Dictionary da Yo'q edi, shu sabab uni o'rniga doim chiqadigan "Default" xisobalangan value qo'yib qo'yildi, ya'ni shuni "bor yo'q emas", bu endi qaysi odamni qilsak ham va Xohish so'ralganda shu Default value chiqadi, agar Dictionaryda "hobby" degan Key bo'lmasa






del person_obj["single"]
print(person_obj)

# Demak Bu "del" ko'di Objectdagi Keylarni o'chirib tashlash Ko'di ekan, del = delete



for key in person_obj:
    print(key)

# Bu "for key in person_obj" bu ko'd Objectdagi (Dictionarydagi) Keylarni chiqarib beradi o'zini


for key in person_obj:
    print( f" key --> {key} and value --> {person_obj.get(key) } " )








