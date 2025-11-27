class Car:
    def __init__(self,carname,carnomer,dayprice):
        self.carname=carname
        self.carnomer=carnomer
        self.dayprice=dayprice
class Rentcompany:
    def __init__(self,company):
        self.company=company
        self.balans=0
        self.car=[]
    def add_car(self):
        carname = input("carname")
        carnomer = input("carnomer")
        dayprice = float(input('dayprice'))
        addcar = Car(carname, carnomer, dayprice)
        self.car.append(addcar)
    def view_car(self):
        count = 0
        for i in self.car:
            count+=1
            print(f"{count}.carname:{i.carname} carnomer:{i.carnomer} dayprice:{i.dayprice}")
    def edit_car(self):
        carname=input("carname")
        for i in self.car:
            if carname==i.carname:
                new_car=i
                new_carname=input("new_carname")
                new_carnomer=input("new_carnomer")
                new_dayprice=input("new_dayprice")
                new_car.carname=new_carname
                new_car.carnomer=new_carnomer
                new_car.dayprice=new_dayprice

    def view_balans(self):
        print(f"company balansi: {self.balans} so'm")
rentcompany=Rentcompany("Rentcompany",)
class User:
    def __init__(self,username,day,tolov,jami,car:Car):
        self.username=username
        self.tolov=tolov
        self.day=day
        self.jami=jami
        self.car=car
        self.rentcar=[]
    def rent(self,rentcompany):
        rentcompany.view_car()
        tanlov=int(input("tanlang"))-1
        if 0<=tanlov<len(rentcompany.car):
            car=rentcompany.car[tanlov]
            self.username = input("name")
            self.day=int(input("kun"))
            jami=car.dayprice * self.day
            print(jami)
            self.tolov = float(input("so'm"))
            if self.tolov==jami:
                rentcompany.balans += jami
                chek = User(self.username, self.day, self.tolov, jami, car)
                self.rentcar.append(chek)
                rentcompany.car.pop(tanlov)
            else:
                print("mablagis yetarlimas")
        else:
            print("bu mashina yo'q")

    def view_rent(self):
        count = 0
        for i in self.rentcar:
            count += 1
            print(f"{count}. username:{i.username} day:{i.day} tolov:{i.tolov} jami:{i.jami} car:{i.car.carname} nomer:{i.car.carnomer}")
    def rent_stop(self,rentcompany):
        count=0
        for i in self.rentcar:
            count += 1
            print(f"{count}. username:{i.username} day:{i.day} tolov:{i.tolov} jami:{i.jami} car:{i.car.carname} nomer:{i.car.carnomer}")
            tugadi=int(input("car_ID"))-1
            if 0<=tugadi<len(self.rentcar):
                a = self.rentcar[tugadi]
                self.rentcar.pop(tugadi)
                rentcompany.car.append(a.car)
                print("shartnoma tugadi")
            else:
                print("car yo'q")
user = User(" ",0,0,0,0)
def menejercar(rentcampany:Rentcompany):
    while True:
        kod= input(" 1.add_car\n 2.view_car\n 3.edit_car\n 4.view_balans\n 5.break")
        if kod=="1":
            rentcampany.add_car()
        elif kod=="2":
            rentcampany.view_car()
        elif kod=="3":
            rentcampany.edit_car()
        elif kod=="4":
            rentcampany.view_balans()
        else:
            break
def menejeruser(user:User,):
    while True:
        kod=input(" 1.rent\n 2.menejercar\n 3.view_rent\n 4.rent_stop\n 5.break")
        if kod=="1":
            user.rent(rentcompany)
        elif kod=="2":
            menejercar(rentcompany)
        elif kod=="3":
            user.view_rent()
        elif kod=="4":
            user.rent_stop(rentcompany)
        else:
            break
menejeruser(user)






















