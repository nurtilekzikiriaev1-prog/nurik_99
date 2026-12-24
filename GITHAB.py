class Vehicle:                                           
    def move(self):
        print("Транспорт кыймылдап жатат")

class Car(Vehicle):
    def honk(self):
        print("машина сигналын берди Бип - бип")

class Motorcycle(Vehicle):
    def wheelie(self):
        print("машина от алды")

n1 = Car()        
n2 = Motorcycle()

n1.move
n2.move

n1.honk()
n2.wheelie()


a=10
b=4
result=a-b
print(result)

a=6
b=2
result=a-b
print(result)

a=20
b=5
result=a/b
print(result)

width=5
height=3
aria=width*height
print(aria)

print("Мен python тилин уйронуп жатам.")
print("Мен программист болгум келет.")

pro=int(input("Даанасы канча сом:"))
qua=int(input("Канча даана аласыз:"))
print("Даанасы", pro, "сом")
print("Канча даана аласыз:", qua)
print("Жалпы баа:", pro * qua, "сом")
number=int(pro * qua)
if number >=1000:
    print("Сизге 10% арзандатуу берилет.")
else:
    print("Сизге арзандатуу берилбейт.")


num1=float(input("Биринчисин жазыныз: "))
num2=float(input("Экинчисин жазыныз: "))
if num1 > num2:
    aiyrma=num1 - num2
    print("Биринчиси экинчисинен чон. Айырмасы:" ,aiyrma)
elif num1 < num2:    
    aiyrma=num2 - num1
    print("Экинчиси биринчисинен чон. Айырмасы:" ,aiyrma)
else:
    print("Эки сан тен,")


km = float(input("Канча километр жүрдүңүз? "))

if km < 0:
    print("Туура эмес аралык")
else:
    # Баштапкы баа 75 сом, ар бир км үчүн 20 сом
    total_price = 75 + (km * 20)
    print(f"Жалпы баасы: {total_price} сом")

    if total_price > 500:
      print("Кымбат жол")
    else:
      print("Жеткиликтүү баа")
except ValueError:
  print("Сураныч, сан гана киргизиңиз!")


age = int(input("Жашыңызды киргизиңиз: "))
    
if age < 0:
      print("Туура эмес жаш")
elif 0 <= age <= 12:
      print("Бала")
elif 13 <= age <= 17:
      print("Өспүрүм")
elif 18 <= age <= 59:
    print("Чоң адам")
else:  
    print("Улуу кур