name = str(input("enter your name "))
age= int(input("enter your age"))
father = str(input("tumhara baap : "))

if age < 18:
    print(name, "you cannot the drivr ")
elif age >= 18 and age <61:
    print("you can drive")
else:
    print("you are to old to dsrive")


