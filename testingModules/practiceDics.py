dic={
    "other":{
        "name":"daniel",
        "lastname":"Figueroa"
    }
}

def createUser(name,lastname):
    print(f"My name is {name} {lastname}")

print(dic["other"]["name"])
user=dic["other"]

createUser(**user)