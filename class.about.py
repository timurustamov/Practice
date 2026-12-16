"""
CLASS
(1) What is ClASS
(2) Ordinary vs Static properties
(3) Special/Magic  methods

"""



print(" ============= What is Class =============  ")
# Class - Blueprint/Template for object creation
# Structure --> State, Constructor, Method





class Person():
    # state
    xabar = "Stateda yoziladigan So'zlar Static ga tegishli bo'lar ekan,Pythonda shunaqa ekan "
    jumla = "Demak bu yerda Yozilgan so'zlar Static Xisoblanadi."

    # constructor

    def __init__(self, name, age, cityWish):
        self.name = name
        self.age = age
        self.cityWish = cityWish
    #Demak  "_init_"  bu o'sha o'zimizning "Contstructor" xisobalanar ekan agar ossonroq tushuntiradigan bo'lsak.    

    # Methods

    def tanishtir(self):
        print(
            f"Hello Man I am {self.name}. I am right now {self.age} years old.")

    def sayWishCity(self):
        print(
            f" Some Cities that make me feel about soul piece and see such wonderful creations, One of them is {self.cityWish}. This city to tell truth is really great place. ")

    @classmethod
    def explain(cls):
        print("Static Method executed")


Person_1 = Person("Timur", 20, "Istanbul")
Person_2 = Person("Fuzayl", 21, "Bukhara")
Person_3 = Person("Yusuf", 20, "Rome")


#Ordinary State:

Person_1.cityWish
print( Person_1.cityWish )

Person_2.cityWish
print( Person_2.cityWish )

Person_3.cityWish
print( Person_3.cityWish )


#Ordinary Method
Person_1.sayWishCity()
Person_2.tanishtir()
Person_3.sayWishCity()





print(" ============= Ordinary vs Static properties =============  ")

# Demak aytdik Pythonda Class ning State qismida yoziladigan so'zlar avtomatik Ravishda "Static" bo'lib ketaverar ekan, ya'ni bilamiz  Static faqat Class bilan yashaydi va u Bilan chaqiriladi


# static state 
new_xabar = Person.xabar
print(new_xabar)

Person.jumla
print(Person.jumla)





""" 
Endi "Static Mehodlar" - qanday Bo'ladi, ular o'zi qanday yasaladi, 
Pythonda Static Methodlar "@classmethod" shu Code orqali yasalar ekan.
Tepadegi Class ga Demak bitta shu code Bilan yozilgan Static Method qo'shib ko'ramiz :

Demak bo'ldi qo'shib ko'rdik Va Uni pasda chaqirib oldik

""" 

Person.explain()







print(" ============= Special/Magic Methods =============  ")

# Python's most common Special Methods are below: 
# _init_, _new_, _str_, _call_, _getitem_, _eq_, _len_ ...


class Car():

    #State 
    tavsif = "This Class makes different types of Cars"


    # Constructor
    def __new__(cls, *args):
        print(" Demak bu o'sha o'zimiz Bilgan New ekan faqat U classni ichida yashiringan holatda yashar ekan Pythonda  ")
        return super().__new__(cls)

    # Demak bu o'sha o'zimiz Bilgan "New"  ekan faqat U classni ichida yashiringan holatda yashar ekan Pythonda, ya'ni Bizda bilar edik Boshqa Languagelarda "New" yozilishi Kerak bo'lar edi qachonki Class Boshqa Objectga Tenglanyatgan payti, Lekin Pythonda Class ni o'zida "New" yashar Ekan, Va U Constructorni bir Turi xisobalanar ekan. Bizda Bilar edik aynan Class bir holatini yangilab olish, pageni yangilab olish uchun Unga "New" kerak bo'lar edi qachonki U yangi objectga tenglanyatganda



    def __init__(self, name, year):
        self.name = name
        self.year = year



    # Method 
    def start_engine(self):
        print(f"The {self.name} started engine")

    def stop_engine (self):
        print(f"The {self.name} stopped engine")

    def __str__(self):
        return f"{self.name} was produced in {self.year}"
    
    def __call__(self, *args, **kwds):
        print("Demak bu Code Objectimiznini Funksiya hoatiga o'tkizganimizda va keyin chaqirganimizda Ishlab berar ekan")


my_car_1 = Car("Cadillac Escallade", 2026)

my_car_1.start_engine()
my_car_1.stop_engine()




my_car_2 = Car("Lamborghini Aventador", 2026)
print(my_car_2)  

"""   Demak Ko'rdik Tepada Class ichiga Yozilgan "_str_" methodi bu 
Objectimizni tasavvur qilaylik Classdagi odatiy Methodlarni Biz chaqirganimz Yo'q. 
Hozir Obectimizda deyarli Hech nima yo'q Va shu holatda Biz anu 
teapdegi "_str_" ni ham yozmasdan shunday mashu Obejctimizni "Print" ga 
solsak Unda Terminal Bizga ayrimm natijlar Va "Bu Object clasning Objecti" degan Xabarlarni 
chiqaradi. Lekin Bizga bu narsa Kerak mas Bizga shu Objectimizni Printni ichiga 
solganimizda Mashu Obejctimiz chiroyli Gapda chiqishi Kerak, Ya'ni Print qilinganda 
Objectni o'zi chiqishi kerak, endi shu Holatda bizga mashu Special Method 
Bo'lmish "_str_" yordam beradi, biz Uning ichiga Objectimizni ochib beruvchi 
Gaplarni yozamiz, Va qachonki Objectimizni "Printga" olganimzda Pasda shunda Natija Mashu "Str" dagi Gapni olib chiqadi.
 """






my_car_2() 


"""
Demak endi bu Tepadegi : 
Biz aytdik  "_call_"  methodi bu - Objectimizni agar Funksiyaga aylantirsak Va 
shu Funksiya bo'lgan objectimizni chaqirganimizda, Natija shu "_call_" methodidagi gapni chiqaradi

"""  





