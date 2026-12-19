#constructor and instance variable
#5.student
class student :
    def __init__ (self,name,age,branch) :
        self.name = name
        self.age = age
        self.branch = branch
name1 = student("vismitha",21,"ECE")
print(name1.name)
print(name1.age)
print(name1.branch)

#6.rectangle
class rectangle :
    def __init__ (self,length,width) :
        self.length = length
        self.width = width

    def area (self) :
        c =   self.length * self.width
        print(c)


    def perimeter(self):
        return 2 * (self.length + self.width)

calculation = rectangle(10,20)
calculation.area()
print(calculation.perimeter())

#7.destructor
class check :
    def __init__ (self) :
        print("object created")

    def __del__(self):
        print("object destroyed")
check1 = check ()

#8.string
class empolyee :

    def __init__ (self,name,salary) :
        self.name = name
        self.salary = salary

    def __str__(self):
        return f"Employee : {self.name} ,Salary :{self.salary}"
employee1 = empolyee("vismitha",35000)
print(employee1)

#9.string(__repr__)
class book :
    def __init__ (self,title):
        self.title = title

    def __repr__ (self) :
        return f"book ('{self.title}')"
about_book = book("taekook fiction")
print(about_book)

#10.instance,class and static method
class student :
    college = "abc college"

    def __init__(self,name) :
        self.name = name

    def display_name(self):
        print("student name:",self.name)

    @classmethod
    def display_college (cls) :
        print("college name :",cls.college)

    @staticmethod
    def check_age(age):
        return age >= 18

student1 = student("vismitha")
student1.display_college()
print(student1.check_age(21))
