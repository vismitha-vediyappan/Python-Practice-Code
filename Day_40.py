#csv file
#1.write csv file
import csv
with open("sample.csv","w",newline="") as file:
    content = csv.writer(file)
    content.writerow(("names","age","branch"))
    content.writerows([
        ["vismitha",2,"ece"],
        ["jk",23,"cse"],
        ["v",21,"IT"]
    ])
#2.appened a new record
with open("sample.csv","a",newline="") as file:
    content = csv.writer(file)
    content.writerow(("ram",21,"ece"))

#3.read all csv
with open("sample.csv","r",newline="") as file:
    text =csv.reader(file)
    for items in text:
        print(items)

#4.display only student names
with open("sample.csv","r",newline="") as file:
    text =csv.reader(file)
    next(text)
    for name in text:
        print(name[0])

#5.count student
    with open("sample.csv", "r", newline="") as file:
        counter = csv.reader(file)
        next(counter)
        count = 0
        for name in counter:
            print(name[0])
            count += 1
        print("total student:",count)

#6.DictReader
with open("sample.csv","r",newline="") as file:
    dict_reader =csv.DictReader(file)
    for i in dict_reader:
        print(i["names"],i["age"],i["branch"])

#7.Dictwriter
import csv
data = [
    {"name":"jk","role":"developer","salary":30000},
    {"name":"vismitha","role":"tester","salary":25000}
]
with open("employee.csv","w",newline="") as file:
    dict_writer = csv.DictWriter(file,fieldnames=["name","role","salary"])
    dict_writer.writeheader()
    dict_writer.writerows(data)

#8.expense tracker
import csv
import os

date = input("enter date:")
category = input("enter category:")
amount=int(input("enter amount:"))
description =input("enter description:")

with open ("expense.csv","a",newline="") as file:
    text = csv.DictWriter(file,fieldnames=["date","category","amount","description"])
    if os.path.getsize("expense.csv")==0:
       text.writeheader()
    text.writerow({
           "date":date,
           "category":category,
           "amount":amount,
           "description":description
       })
print("expenses added sucessfully")

with open("expense.csv","r",newline="") as file:
     context =csv.DictReader(file)
     total=0
     for i in context:
         total += int(i['amount'])
         print(i['date'],i['category'],i['amount'],i['description'])
     print("total_amount:",total)

import csv
a = input("enter category:")
with open("expense.csv","r",newline="") as file:
    text=csv.DictReader(file)
    for i in text:
        if i["category"]==a:
            print(i["category"])
        else:
            print("invalid input")

with open("expense.csv","r",newline="") as file:
     context =csv.DictReader(file)
     total=0
     for i in context:
         total += int(i['amount'])
         print(i['date'],i['category'],i['amount'],i['description'])
     print("total_amount:",total)


