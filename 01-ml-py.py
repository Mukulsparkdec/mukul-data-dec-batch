#Python is a high-level,In computer science, a "high-level language" means a programming language designed to be easily read, written, and 
# understood by humans
#In our world (Databricks, Spark, pipelines), Python is one of the primary languages used to build data workflows, transformations, and integrations.
# #Who developed Python?
# Python was created by Guido van Rossum in 1991.
# His goal was simple: create a language that is:
# Easy to read and write
# Powerful enough for real-world applications
# Flexible for different use cases
# That’s why Python syntax looks very close to plain English.
# Why Python became so popular?
# Python didn’t just become popular randomly—it solved real problems:
# Simple syntax → Faster learning and development
# Huge community → Tons of libraries and support
# Versatile → Works in web, data, AI, automation, scripting
# Integration-friendly → Easily connects with databases, APIs, cloud services
# For us as data engineers, the biggest advantage is speed + ecosystem.


# print() --- its a function where we can give some input and it will give some output
# which is created by some one and we are using it like wheical

print(4) # int
print(4.5) # float
print(mukul) #it will fail
print(1,"mukul") # it will fail or not 
print(1:"mukul") #syntax error
print("mukul") #string always wrap in double cote
print(True) # python is case sensative language
print(4+6j) # python support complex
# syntex error means you are not write properly like speaking english 


# user input means youtube pe search karna ,insta pe photo ,koi web pe login karna

# kis chij ko input nahi dete ,like clock 

# print(True) its a program or not -- yes its a program //// Its a static or dynamic ?
#there is a diffrence between programer and user , kuch kar para hai ky is me ,user kuch nahui kar para so its is static
#difference between programer and user yaha programer input dera or user dekhra so its a static  
#jis me input nahi dena padta us ko static bolte
#dynamic means in which we or user need to give input and it will give output  

# input
input()
input("enter your name : ")
#when we save code it save in ROM and when we run so it will come in RAM and this code run in RAM 
# RAM is fast as compair to rom becuase it made up of silicon and rom made up from gemanium  # 
# input("Enter your first name:- ")
# input("Enter your last name :- ")

# both are store in ram how you can call to add first name and last name so to store that output or value or string we use variable 
first_name = input("Enter your first name:- ")
print("my name is " + first_name)
last_name = input("Enter your last name :- ")
# for storing valuer in int or take input in int
result = int(first_name) + int(last_name)
print(result)
# user se jo bhi input ara hai us ko variable me dal diya so whenever we want to use that value we call variable 
print(first_name + last_name)
print(type(first_name + last_name))

print(int(4.5))
print(int("4"))
print(int("hello"))
print(str(4))
print(type(str(4))) #float,complex we can not convert string into float
 #output always store in string formate why because whatever we can write int in string but we not write string in int
# print(first_name)


# ----------------------------------------------------------------------------------------------------------------------------#

print(1,2,3) # by default it is seprated by space 
print(1,2,3, sep="/") 


#variable binding = to store value in variable we can alsoe use a,b,c=1,2,3 ,a=b=5

#implisit type conversion it will conver automatically like 4 +6.5 = 10.5 explisit means we need to tell python will not understand  
#interprater english high level to machine level code me convert karta by using software 
#kuch chijo ko apa as a variables apan use nahi kar sakte 
#identifiers -combination of lowercase, uppercase, and digit #variable name not styart by no #keywards not = identifier #not special charector #no length limit
#indentation
#good coding practice - descriptive identifier ,descriptive filename, use comments ,identation
#statement - any line of code which is executable called 
#expression = 2+4
#literaqls - are value given to variables ---- need t o lea rn a=1.5e4 ,a=0x123 , a=0b0011 , x=None , which will help to store value in future currently it will pass 
#Operators = +/*+-**% , >=<,!=,1 and 0 ,1 or 0 ,not 1,True+4 =  5 ,False +3 = 3 ,2 |3 = 3,2 & 3= 2,2 ^3,2>>3,2<<3 ,~2,a+=2 is equal to a=a+2 ,++a
# city = "NAgpur"
#'Nag' in city , not in city
#

#--------------------------------------------Where we use IF ELSE (age check)-------------------------------------------------
email = input("Enter your email")
password = input("Enter your passord")

# if email=="Mukul@gmail.com" and password == "123":
#     print("welcome")
# else:
#     print("sorry")

#-----------------------------------------------------------------------------------------------------------------------------------------------------

#else if 
email = input("Enter your email :")
password = input("Enter your passord :")

if email=="Mukul@gmail.com" and password == "123":
    print("Welcome")
elif email=="Mukul@gmail.com" and password != "123":
    print("password is wrong")
    password = input("enter your password again :")
    if password == "123":
        print("Wel good")
    else:
        print("sorry")
else:
    print("incorrect")
#-----------------------------------------------------------------------------------------------------------------------------------------------------
email = input("Enter your email :")


if "@" in email:
    password = input("Enter your passord :")
    if email=="Mukul@gmail.com" and password == "123":
        print("Welcome")
    elif email=="Mukul@gmail.com" and password != "123":
        print("password is wrong")
        password = input("enter your password again :")
        if password == "123":
            print("Wel good")
        else:
            print("sorry")
    else:
        print("incorrect")
else:
    print("enter your correct email")

#----------------------------------------------LOOPS--------------------------------(example in flipcart)-------------------------------------
number = int(input("enter your no :- "))
# number = int(number)
# print(type(number))

i = 0

while i != 11:
    print(number * i)
    i = i+1

#-----------------------------------------------------------------------------------------------------------------------------------------------------

for i in range(1,11):
    print(i)

for i in range(1,11,2):
    print(i)


for i in range(10,0,-1):
    print(i)


for i in "nagpur":
    print(i)


for i in "Nagpur":
    print("Poha")

for i in range(1,11):
    if i == 8:
        break
    print(i)
#-----------------------------------------------------------------------------------------------------------------------------------------------------

import random
jackpot = random.randint(1,100)

guess = int(input("Enter your no :- "))
counter = 1
while guess != jackpot:
    if guess < jackpot:
        print("guess slightly upper")
        guess = int(input("Enter your no again:- ")) 
        counter = counter+1
    else:
        print("guess slightly Lowwer")
        guess = int(input("Enter your no again:- "))
        counter = counter+1
        
else:
    print("Congrates")
    print("no of attemps :-",counter)

#### PYTHON IS THE ONLY LANGUAGE WHERE WE CAN USE ELSE IN WHILE OR FOR LOOP FOR MAKING CONDITION TRUE 
#brerak #pass(confuse what you want to include but not sure ans you will upload it latter) #comtinue

#string we can put in single double inverted coma 'm',"m",'''M''',"""M""" for multilinr string ,str("M")
#city =""
#print(city)          empty string
city = "NAGPUR"
print(city[2])
print(city[1:5])
print(city[1:5:2])
#positive indexing ,negative indexing ,0,left to right , for negative right to left
city[1] = "W"


#strings in py are immutable you can change all value 
city = "NAGPUR"
city = "wardha"
print(city)
del city
print(city)

city1 = "NAGPUR"
city2 = "wardha"

print(city1>city2) # output is false bcx jo dicory me bad me aya wo bada 
print(city1 * 3)
print(city1+city2)
print("N" in "Nag")
print("N" not in "Nag")
print(("India is my {} country. {}").format("HH","MM"))
print(("India is my {1} country. {1}").format("HH","MM"))
print(("India is my {1} country. {0}").format("HH","MM"))

print(len("hello"))
#ASKEY
print(min("Nagpur"))
print(max("Nagpur"))
print(sorted("Nagpur"))
print(sorted("Nagpur",reverse=True))
city1 = "NAGPUR"
print((city1).upper())
print((city1).lower())
print((city1).capitalize())
print(("hello ebr bnjscb kkj").split())