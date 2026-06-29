class Dog:
    def sound():
        print("BOW BOW!")
    def eat(self):
        print("Dog's eating.")

class Cat(Dog):
    def sound():
        print("MEOW MEOW!")
        

# Instance
d=Cat()
d.eat()

class Father:
    def eat(self):
        print("NOM NOM")


class Son(Father):
    pass

son=Son()
son.eat()