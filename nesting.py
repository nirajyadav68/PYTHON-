#nested if else 
age = int(input("enter your age:"))
if age >=18 and age <=80:
    if age >=60 and age <=80:
        print ("you are a senior citizen")
    else:
        print("you are an eligible for driving")
else:
    print("you are a not eligible for driving")


