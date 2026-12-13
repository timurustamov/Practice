print("=====Numbers=====")

# in JAVA, variable is a name of storage location
# in Python, variable is named reference!

count = 100 
count_type = type(count)
print(f"the count:{count} and type: {count_type} ")   #   f"" -  super string xisoblanadi Pythonda ya'ni U bilan biz valueni Bir string qatorga Joylashtirsak bo'ladi

result1 = count.bit_count() # Method Xisoblanadi - Bu Method Bizga shu Kiritilgan Sonda uni Binary Systemga(Ikkili Sanoq systemasiga) O'tkazganda, Unda Nechta "1" borligini tekshirib beruvchi Method Xisoblanar ekan, Adashmaylik, Biz uni nechta raqam qatnashgan Bo'lsa sonda O'shani Qaytaradi deb O'ylagan edik, Unday emas ekan, Misol uchun son 50 ga teng bo'la va Uni "bit_count" qilinsa shunda natija "3" chiqadi, chunki bu 50 ni Binary o'tkizsa Unda 3 ta Bir qatnashgan Ma'lummbir son paydo Bo'ladi, Bit count aynan shu "1" larni olib xisoblaydi.  
result2 = count.numerator   # State Xisoblanadi - Bu "numerator" state xisoblanadi, o'zi bu so'zning ma'nosi nima Uning Ma'nosi "surat" degani Bizda Matematikada "surat" va "maxraj" degan narsalar bor edi, Endi Bu yerda 100 ning Surati nima deyilyapti, Demak shunda 100 ning surati bu 100 ning o'zi xisoblanadi chunki qoidaga ko'ra o'zi aslida 100/1 yoziladi, demak shu holatda 100 bu Surat (numerator) lekin "1" bu yerda Maxraj (denominator) xisoblanadi.   

print(result1, result2)









print ("======Strings======")

#METHODS : upper(), lower(), title(), find(), replace()  Bularni Biz ko'proq String Methodlari desak Bo'ladi chunki ular Ko'pincha shu Stringni o'zgartirishga Yordam beradi  

course = "Ai python fullstack"

result = type(course)
print(f"Type of this  sentence (1): {result}")

result = course.title()
print(f"Title of this  sentence (2): {result}")

result = course.upper()
print(f"All are uppercases in this  sentence (2): {result}")

result = course.replace("fullstack","engineering")
print(f" Some words are replaced  in this sentence (2): {result}")

result = course.find("f")   # Demak "Find" methodi bu Valuedagi Ma'lum bir Xarf nechinchi Indeks raqamda Joylashganligini aytish uchun ishlatiladi 
print(f"  word (python) is found in this sentence (2): {result}")









print("=====Booleans======")

# Functions > type(), input(), bool(), int(), str()  bu Methodlarning yozilishiga sabab Ular Bizga Shu Booleanlarni (True, False, None) larni chiqarishga  yordam beradi 

y = input("Give Your Value to this y: ")
print(y)


natija = y.isnumeric()  # Value Raqam yoki Raqam emasmi shu Tekshiradi agar raqam bo'lsa True qaytaradi agar bo'lmasa False qaytaradi
print(f"If your entered value is a really number it says True, if it is not it will say False, we will see it: {natija}")



# TRUTHY vs FALSY values

# TRUTHY : True, Raqamlar (Manfiy ham Kiradi), Mavjud bo'lgan Stringlar

# FALSY : False, 0, "", None

test_falsy = "" or False or None or 0   # shu yerda Ko'radigan Bo'lsak "or" bilan bir nechta Falsy bo'lgan Valuelarni Kiritib ketdik, endi shunda Python engine nima qiladi, Python engine bu holatda Toki Oxirgi "or" gacha bo'raveradi va oxirgi Valueni Oladi, va yana qiziq Joyi shuki Agar shu yerga Bitta Truthy Value qo'shib qo'yila Unda Python engine ayan shuni oladi, chunki Bizga qoida Bor "or" doim Trueni oladi agar Valueda True qiymat Bor bo'lsa
print("test_falsy:", bool(test_falsy) )



test_truthy = "Fuzayl" 
print("test_truthy:", bool(test_truthy) )


