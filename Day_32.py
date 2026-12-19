#methods
#11.calculate student mark
class student :
    def __init__(self,mark1,mark2,mark3):
        self.mark1 = mark1
        self.mark2 = mark2
        self.mark3 = mark3

    def calculate_total(self):
        return self.mark1 + self.mark2 +self.mark3
total = student(85,90,95)
print("Total marks:",total.calculate_total())

#12.Bankaccount
class bankaccount :
    def __init__ (self,inital_balance):
        self.inital_balance = inital_balance

    def view_balance(self):
        print("Inital balance:",self.inital_balance)

    def deposit(self):
        self.inital_balance += 500
        print("after deposit",self.inital_balance)

    def withdraw(self):
        self.inital_balance -= 300
        print("after withdraw:",self.inital_balance)

money = bankaccount(1000)
money.view_balance()
money.deposit()
money.withdraw()

#13.person - check adult status
class person :
    def is_adult(self,age):
        if age >= 18 :
            return True
        else:
            return False
person1 = person()
person2 = person()
print("Is adult: ",person1.is_adult(21))
print("Is adult: ",person2.is_adult(16))

#14.calculator
class calculator :
    def __init__(self,a,b):
        self.a = a
        self.b = b

    def add(self):
        return self.a + self.b

    def sub(self):
        return self.a  - self.b

    def mul (self):
        return self.a * self.b

    def div (self):
        return self.a / self.b
calculator1 = calculator(20,10)
print("addition:",calculator1.add())
print("subtraction:",calculator1.sub())
print("multiplication",calculator1.mul())
print("division",calculator1.div())


