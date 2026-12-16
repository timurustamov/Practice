for i in range(0, 6):
    print(i)

"""
OBJECTS
(1) What is object 
(2) Iterable objects and RANGE
(3) Error handling system 

"""
import array # package/module 
import math # package
from math import ceil
print("=======What is Object=======")
#An object has state and methid properties.
#Everything is object in Python!


print (type("Hello World"))
print(type(100))
print(type(True))
print(type(array))
print(type(math))

#Paradigm --> Functional Programming and OOP = famous ones
# OOP 4 concepts: Abstraction, Encapsulation, Inheritance, Polymorphism

result1 = math.ceil(107.1)
print("result:", result1)

result2 = ceil(98.1)      # Demak "Ceil" faqat butun sonlarni oluvchi Package ekan, Sonni faqatgina O'zi bo'lsa shunda o'zini chiqarar ekan lekin agar son o'nli kas bo'lsa Unda faqat shub sondan Bitta keyingi sondan chiqarar ekan xatto 1 butun bo'lsa ham, 98.1 misol uchun "99" bo'lib chiqdi
print("result2:", result2)













print("======= Error Handling System  =======")


car = dict( name = "Cadillac Escallade", year = 2026, gas = True )

print( car["gas"] )


try:
    print("Passed here")
    natija = car["Born_Country"]
    print(natija)
except KeyError as err:
    print("No Born_Country state found:", err)
else:
    print("Runned sucessfully without errors. Your entered state has been found.")
finally:
    print("Cadillac Escallade is Good Car. (The final sentence that runs always without looking if there is Error or Not.) ")



""" 
Demak Ko'rdik Error Handling Systemasi  bu shu aynan chiqadigan Errorni, ya'ni agar haqiqattan ham Yo'q 
Bo'lgan state kiritilganda shunda Chiqadigan Errorni Qay tarzda chiqishini Belgilab beruvchi, yoki agar Xato yo'q Bo'lsa 
Unda To'g'ri bo'lgan, mavjud bo'lgan state qanday chiqishini Belgilab beruvchi Bir System, Tizim desak bo'lar ekan, ya'ni 
aniqroq qisqaroq tushuntirilsa Xatolarni qay Ko'rinishda, Va aynan Xatoning turiga qarab (Misol uchun Tepada Ko'rdik
KeyError bo'ldi ya'ni Key bialn qilingan Xatolik, yana boshqa Turdagi xatoliklar Bor misol uchun Attribute 
bilan Bog'langan Xatoliklar, ya'ni Objectni 
o'zida Yo'q bo'lgan, ya'ni "Built-in" qilinmagan "Statelar" yozib qo'yish holati, va yana boshqa turdagi Xatolar )
aynan qaysi Gapni chiqarish kerakligini Belgilab Beruvchi System/Tizim ekan.



"AttributeError" holatini yangi Misolda ko'raylik :
"""


Laptop = dict(name="Loq", memory = "256gb", windows = True)

print( Laptop["name"] )


try:
    print("Passed here")
    feature = Laptop.gpu
    print(feature)
except AttributeError as err:
    print("No Gpu state found:", err)
else:
    print("Runned sucessfully. You entered built in state is in there in Laptop object")
finally:
    print("Laptop is good helper")



