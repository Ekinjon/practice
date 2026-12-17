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


print("=====special methods ======")
# Python's most common special methods r below
# __init__ __new__ __str__ __cal__ __getitem__ __eq__ __len__ ...


class Car():
    # state
    description = "this class makes car"
    # constructor

    def __new__(cls, *arg):
        print("*__new__*")
        return super().__new__(cls)

    def __init__(self, name, year):
        self.name = name
        self.year = year

    # method

    def start_engine(self):
        print(f"the {self.name} start engine")

    def stop_engine(self):
        print(f"the {self.name} stop engine")

    def __str__(self):
        return f"the car name {self.name} was produced in {self.year} year"

    def __call__(self, *args, **kwds):
        print("objct called as function")
        return True


my_car = Car("Fearari", 2026)
my_car.start_engine()
my_car.stop_engine()


print("-------")
u_car = Car("Toyot", 2020)
print(u_car)
response = u_car()  # look like function
print(response)
