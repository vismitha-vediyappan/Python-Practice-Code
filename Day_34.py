#polymorphism
#20.same method
class Dog :
    def sound (self):
        print("dog barks")


class Cat :
    def sound (self):
        print("cat meows")

dog1 = Dog()
dog.sound()

cat1 = Cat()
cat.sound()

#21.method overriding
class animal:
    def sound(self):
        print("animal makes a sound")


class dog(animal):
    def sound(self):
        print("dog barks")

sound_animal = dog()
sound_animal.sound()

#22.calculate()
class addition:
    def calculate(self,a,b):
        self.a = a
        self.b = b
        return a + b

class subtraction:
    def calculate(self,a,b):
        self.a = a
        self.b = b
        return a - b

class multiplication:

    def calculate(self,a,b):
        self.a = a
        self.b = b
        return a * b

add = addition()
print(add.calculate(10,5))

sub = subtraction()
print(sub.calculate(10, 5))

mul = multiplication()
print(mul.calculate(10, 5))

#23.duck typing
class dog :
    def sound(self):
        print("dog barks")

class cat :
    def sound(self):
        print("cat meows")

def make_sound(animal ) :
    animal.sound()


dog1 = dog()
dog1. sound()#normal method
make_sound(dog1) #duck typing

cat1 = cat()
cat1. sound()#normal method
make_sound(cat1) #duck typing