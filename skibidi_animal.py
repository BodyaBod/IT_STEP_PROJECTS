class Animal:
    def __init__(self, name, age, color):
        self.name = name
        self.age = age
        self.color = color

    def show_info(self):
        print("Name:", self.name)
        print("Age:", self.age)
        print("Color:", self.color)

    def eat(self):
        print(self.name, "is eating")


class Dog(Animal):
    def bark(self):
        print(self.name, "- Woof")


class Cat(Animal):
    def meow(self):
        print(self.name, "- Meow")


dog = Dog("Skibidi", 4, "Brown")
cat = Cat("Aura", 2, "White")

dog.show_info()
dog.eat()
dog.bark()

print()

cat.show_info()
cat.eat()
cat.meow()
