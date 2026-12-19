#revision problem
#27.employee hierarchy
class employee:
    def __init__(self,name,salary):
        self.name = name
        self.salary = salary

    def display_details(self):
        print(self.name)
        print(self.salary)

class developer (employee):
    def display_details(self,role):
        self.role = role
        print (f"developer name:{self.name}\ndeveloper salary:{self.salary}")
        print("role:", self.role)

class manager(employee):
    def display_details(self,role ):
        self.role = role
        print(f"manager name:{self.name}\nmanager salary:{self.salary}")
        print("role:", self.role)

checkdeveloper = developer("jk",4000)
checkdeveloper.display_details("python developer")
checkmanager =  manager("vismitha",40000)
checkmanager.display_details("project manager")

#28.shape polymorphism
class shape:
    pass

class rectangle(shape):
    def __init__(self,length,breadth):
        self.length = length
        self.breadth = breadth

    def area(self):
        rectangle = self.length * self.breadth
        print("Rectangle area:",rectangle)

class square(shape):
    def __init__(self,sides):
        self.sides = sides

    def area(self):
        square = self.sides * self.sides
        print("square area:",square)

class circle(shape):
    def area(self,radius):
        self.radius = radius
        circle = 3.14 * radius * radius
        print("circle area:",circle)

r = rectangle(10,5)
r.area()
s = square(5)
s.area()
c = circle()
c.area(5)

#29.complete student class
class student:
    def __init__(self,name,age,marks):
        self.name = name
        self.age = age
        self._marks = marks

    def display(self):
        print("Student name:",self.name)
        print("Age:",self.age)
        print("Marks:",self._marks)

    def update(self,marks):
        self._marks = marks
        print("Updated marks:",self._marks)

    def check(self):
        if self._marks >= 35 :
            print("Result:Pass")
        else:
            print("Result:Fail")
student1 = student("Vismitha",21,80)
student1.display()
student1.update(90)
student1.check()






