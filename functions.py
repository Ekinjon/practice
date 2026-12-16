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
