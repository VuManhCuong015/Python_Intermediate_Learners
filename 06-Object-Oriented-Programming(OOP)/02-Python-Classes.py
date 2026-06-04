#ex1
class MyClass:
    x = 5

#ex2
class Dog:
    species = "Canine"

    def __init__(self, name, age):
        self.name = name
        self.age = age

    def bark(self):
        return f"{self.name} đang sủa: Gâu gâu!"

    def get_info(self):
        return f"{self.name} là chó {self.species}, năm nay {self.age} tuổi."

dog1 = Dog("Lu", 2)
dog2 = Dog("Ki", 5)

print(dog1.get_info())
print(dog2.get_info())

print(f"Cả {dog1.name} và {dog2.name} đều thuộc loài {Dog.species}")

print(dog1.bark())