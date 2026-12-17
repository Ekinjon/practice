'''CLASS
(1)What is class
(2)ordinary vs static property 
(3) special methods

'''
print("========what is class=====")
# class - blueprint for object creation!
# structure >state constructor method


class Person():
    # state
    message = "static state property"

    # constructor
    def __init__(self, name, age):
        self.name = name
        self.age = age
        pass
    # method

    def introduce(self):
        print(f"{self.name} says: How r u")

    def say_age(self):
        print(f"{self.name} says I am {self.age}")

    @classmethod
    def explains(cls):
        print("method property executed")


person1 = Person("Riko", 35)
person2 = Person("Chiko", 24)
person3 = Person("Hiko", 15)

# ordinary state property
print("person.name:", person1.name)

# ordinary method
person1.introduce()
person2.say_age()

print("=====static property ======")
# static state
new_message = Person.message
print("new_message:", new_message)

# static method
Person.explains()
