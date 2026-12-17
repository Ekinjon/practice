print("Iterable objects & range")
# Iterable object > string,dict,tuple,lis,range,map,filter

range_obj = range(3)
print("range_obj", range_obj)

# text = "MIT"
for letter in "MIT":  # text
    print(f"the letter: {letter}")
for ele in range_obj:
    print(f"ele:", ele)

print("==========Dicctionary===========")
# dictionary is json object
person = {"name": "Rembo", "age": "799", "single": True}
person_obj = dict(name="Justin", age=89, single=True)
print(f"the person: {person}")
print(f"the person_obj: {person_obj}")

name = person_obj["name"]
print("name:", name)
# method
name = person_obj.get("name")
hobby = person_obj.get("hobby", "judo")
balance = person_obj.get("balance", 10000000000000000000000)
print(f"name: {name}, hobby {hobby} and balanbce {balance}")

del person_obj["single"]
for key in person_obj:
    print(f"the key: {key} => value {person_obj[key]}")
