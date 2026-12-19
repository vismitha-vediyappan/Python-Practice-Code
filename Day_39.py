#FILE HANDLING
#1.write a file
file =open("geek.txt.txt","w")
content = file.write("\nvismitha")
file.close()

#2.read the file
file = open("geek.txt.txt","r")
context = file.read()
print(context)
file.close()

#3.appended data
file = open("geek.txt.txt","a")
text = file.write("\n21\nECE")
print(text)
file.close()

#4.context manager
with open("geek.txt.txt","r") as file:
    text = file.read()
    print(text)

#5.student details
name = input("enter name:")
age = int(input("enter age:"))
branch = input("enter branch:")
marks = int(input("enter marks:"))

with open("student.txt","a") as file:
    file.write (f"student name:{name}")
    file.write(f"student age:{age}")
    file.write(f"student branch:{branch}")
    file.write(f"student marks:{marks}")
    print("students name saved sucessfully")

with open("student.txt","r") as file:
     text = file.read()
     print(text)

#6.many students details stored in the file
enter = int(input("how many student input:"))
for i in range(enter) :
    name = input("enter name:")
    age = int(input("enter age:"))
    branch = input("enter branch:")
    marks = int(input("enter marks:"))
    with open("student.txt","a") as file:
        file.write (f"student name:{name}\n")
        file.write(f"student age:{age}\n")
        file.write(f"student branch:{branch}\n")
        file.write(f"student marks:{marks}\n")
        file.write("\n")
        print("students name saved sucessfully")

with open("student.txt","r") as file:
     text = file.read()
     print(text)

#7.search student details
name2= input("enter name:")
with open("student.txt","r") as file:
  text = file.read()
  if name2.lower() in text.lower():
      print("student found")
  else:
      print("student not found")

#8.count file contents
with open("student.txt","r") as file:
    reader = file.read()
    #charater count
    print("character:",len(reader))
    #line count
    text = reader.splitlines()
    print("lines:",len(text))
    #word count
    word =reader.split()
    print("word:",len(word))

#9.read and write
with open ("student.txt","r+") as file:
    file.read()
    print(file.write("\nvismitha"))

