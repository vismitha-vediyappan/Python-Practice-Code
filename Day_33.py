#Inheritance
#15.vehicle and car
class vehicle :
    def show_brand(self,brand):
        self.brand = brand
        return self.brand

class car (vehicle) :
    def show_model(self,model):
        self.model = model
        return self.model

car1 = car()
print("brand:",car1.show_brand("toyota"))
print("model:",car1.show_model("innova"))

#16.person and student
class person:
    def name_store(self,name):
        self.name = name
        return self.name

class student(person) :
    def roll_no (self,rollno):
        self.rollno = rollno
        return self.rollno
student1 = student()
print("Name:",student1.name_store("vismitha"))
print("roll Number:",student1.roll_no("047"))

#17.multilevel inheritance
class grandparent:
    def show_gp(self):
        print("i am the grandparent")

class parent(grandparent) :
    def show_parent(self):
        print("i am the parent")

class child (parent):
    def show_child(self):
        print("i am the child")

child1 = child()
child1.show_gp()
child1.show_parent()
child1.show_child()

#18.multiple inheritance
class father:
    def show_father(self):
        quality = "hardworking"
        return quality

class mother:
    def show_mother(self):
        quality  = "caring"
        return quality

class child (father,mother):
    pass

check = child()
print(check.show_father())
print(check.show_mother())

#19.super()
class parent:
    def __init__(self):
        print("parent constructor")

class child(parent) :
    def __init__(self):
        super().__init__()
        print("child constructor")

obj = child()
