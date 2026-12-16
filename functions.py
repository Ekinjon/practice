'''FUNCTIONS
  (1) DEFINE & CALL
  (2) Parametr VS Argument
  (3)Keywors & Default Arguments
  (4)Scope
'''
print("=======DEFINE vs CALL=======")
# build in function > print(), type()
# Function - reusable block of code !
# Instead of block {} in JAVA, PYTHON uses indentation!


# DEFINE
# we use def for creating  Function
# void function
def greet(a):
    # pass must to be
    print(f"How do u do, {a}")
    # CALL -execute


result = greet("Martin")
print("result:", result)

# return function


def greet(b):
    print("greet is executed")
    return f"Hi {b}"


result1 = greet("Justin")
print("result1:", result1)


print("=======Keywors & Default Arguments======")


def give_greet(name, age):
    print("give_greet is executed")
    return f"Hi {name} u r years {age} old"


result2 = give_greet(name="Adam", age=28)
print("result2:", result2)
'''keyword arguments is use for understanding code '''

# default arguments


def give_greet1(name, age=22):
    print("give_greet1 is executed")
    return f"Hi {name} u r years {age} old"


result4 = give_greet1("Sergio")
print("result4:", result4)


print("=========Scope======")


def calculate(a, b):
    c = a*b
    print(f" the c value:{c}")


calculate(5, 50)
