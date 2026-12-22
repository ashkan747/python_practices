"""
class Gun:
    #defining a gun in general
    def __init__(self,name,make,year):
        self.name = name
        self.make = make
        self.year = year
        self.shots_fired = 40

    def make4(self):
        print("this gun was made in " + self.make)

    def get_name(self):
        long_name = "this is an " + str(self.name.title()) + " and it was made in " + str(self.make)
        return long_name

    def shots_fired4(self):
        print(str(self.shots_fired) + " rounds has been shot by this gun.")

    def update_shots(self,rounds):
        if rounds >= self.shots_fired:
            self.shots_fired = rounds
        else:
            print("you can't roll back the shot's that has been fired.")


class SemiAuto(Gun):
    #semi automatic gun
    def __init__(self, name, make, year):
        super().__init__(name, make, year)
        

my_semigun = SemiAuto('m4', 'U.S', '2019')
my_semigun.update_shots(60)
my_semigun.shots_fired4()
"""
"""
#task-level-2-number-2:
pizza = {'dogh type':'wheat', 'ingredients':['mushrooms','bell peppers','ketchup']}
for g in pizza['ingredients']:
    print(f"ingridients: {g}")
order_summary = {pizza['dogh type'],len(pizza['ingredients'])}
print(order_summary)
"""
"""
def get_name(name,last_name,middle_name=''):
    if middle_name:
        full_name = name + ' ' + middle_name + ' ' + last_name
    else:
        full_name = name + ' ' + last_name
    return full_name

name1 = get_name('donald', 'trump')
print(f"president {name1.title()}")
name2 = get_name('robert', 'oppenheimer', 'j')
print(f"mr {name2.title()}")
"""
"""
student = {
    "name":'ali',
    "age":22,
    "scores":[18, 25, 70],
    "last_name":{'ali':'poor', 'nima':'vakili'}
}
def get_name():
    print(student["name"])

def avg(s):
    #calculating the average score
    for s1 in s["scores"]:
        t = 0
        if s1 == int(s1):
            t += s1
            a1 = t / len(student["scores"])
            print(f"average score: {a1}")

avg(student)

def last(s):
    #
    for score in s["scores"]:
        if score <= 70:
            s["scores"][s["scores"].index(score)] = 70

    for k,v in s["last_name"].items():
        print(k, v, s["scores"][0])


last(student)
"""
"""
#def-task-number-1:
def get_car(brand,model,year=''):

    if year:
        full_name = "this car is a " + ' ' + brand + ' ' + model + " and it was made in " + '' + year
    else:
        full_name = "this car is a " + ' ' + brand + ' ' + model
    return full_name

my_car1 = get_car('porsche', 'panamera', '2006')
print(my_car1)
my_car2 = get_car('lambourghini', 'aventador')
print(my_car2)
"""
"""
class Employee:
    #modeling-an-employee
    def __init__(self,name,salary):
        self.name = name
        self.salary = salary

    def increase_salary(self,amount):
        self.salary += amount

    def show_salary(self):
        print(self.name.title() + "'s salary is " + str(self.salary) + "$")

my_employee1 = Employee('mike', 2000)
my_employee1.increase_salary(500)
my_employee1.show_salary()
my_employee1.increase_salary(1500)
my_employee1.show_salary()
"""
"""
class BankAccount:
    #Modeling-a-bank-account:
    def __init__(self,owner,balance):
        self.owner = owner
        self.balance = balance

    def deposit(self,amount):
        self.balance += amount
        print(f"{amount}$ deposited, your balance is now {self.balance}$")

    def whithdraw(self,amount):
        if amount <= self.balance:
            self.balance -= amount
            print(f"{amount}$ withdrawn, your balance is now {self.balance}$")
        else:
            print("insufficient balance!")

    def show_balance(self):
        print(f"{self.owner} has {self.balance}$ balance.")


my_bank1 = BankAccount('arash', 2000)
my_bank1.deposit(500)
my_bank1.whithdraw(1500)
my_bank1.show_balance()
"""
class Car:
    def __init__(self,model,country=''):
        self.model = model
        self.country = country
        self.odometer_reading = 40
        self.location = "tabriz"

    def get_name(self):
        if self.country:
            full_name = "this car is a " + ' ' + self.model + ' ' + "made in " + ' ' + self.country 
        else:
            full_name = "this car is a " + ' ' + self.model
        return full_name

    def license_p(self):
        print(f"my {self.model} 's license plate is 44786750")

    def read_odometer(self):
        print(f"this car has {self.odometer_reading} miles in it.")

    def update_odometer(self,amount):
        if amount >= self.odometer_reading:
            self.odometer_reading = amount
        else:
            print("you can't roll back an odometer!")

    def show_location(self):
        if self.odometer_reading < 100:
            self.location = "mashhad"
        elif self.odometer_reading == 100:
            self.location = "sabzevar"
        elif self.odometer_reading > 120:
            self.location = "tehran"
        print(f"location: {self.location}")


class FormulaOne(Car):
    def __init__(self, model, country=''):
        super().__init__(model, country)

my_f1 = FormulaOne('meredes benz', 'germany')
print(my_f1.get_name())
my_f1.update_odometer(140)
my_f1.read_odometer()
my_f1.show_location()