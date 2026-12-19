#JSON HANDLING
#1.store expense data
import json
dict={
    "name": "vismitha",
    "category": "food",
    "amount": 250,
    "payment": "upi"
}
with open("expense.json","w") as file:
    json.dump(dict,file,indent=4)

#2.retrive expense data
with open("expense.json","r") as file:
    text=json.load(file)
    print("name:",text["name"])
    print("category:",text["category"])
    print("amount:",text["amount"])
    print("payment:",text["payment"])

#3.convert dictionary into json string
data={
    "category":"travel",
    "amount":150
}
write=json.dumps(data,indent=4)
print(write,type(write))

#4.convert json string into dictionary
data='{"category":"shopping","amount":150}'
read=json.loads(data)
print(read)
print(type(read))

#5.mini challenges
expenses = [
    {"category": "Food", "amount": 250},
    {"category": "Travel", "amount": 150},
    {"category": "Shopping", "amount": 500}
]
with open("expense.json","w")as file:
    json.dump(expenses,file,indent=4)

with open("expense.json","r") as file:
    text=json.load(file)
    total=0
    for i in text:
        total += i["amount"]
    print("total expenses:",total)