# print(dic["other"]["name"])

dic={
        "name":"daniel",
        "lastname":"Figueroa" 
}

def createUser(name,lastname):
    print(f"My name is {name} {lastname}")

user=dic
createUser(**user)

firstCopy=dic
secondCopy=dic.copy()

print("original")
print(dic)
print("normal copy")
print(firstCopy)
print("using copy()")
print(secondCopy)

dic["name"]='Andres'

print("\n\noriginal")
print(dic)
print("normal copy")
print(firstCopy)
print("using copy()")
print(secondCopy)

# Output
# {'name': 'daniel', 'lastname': 'Figueroa'}
# normal copy
# {'name': 'daniel', 'lastname': 'Figueroa'}
# using copy()
# {'name': 'daniel', 'lastname': 'Figueroa'}