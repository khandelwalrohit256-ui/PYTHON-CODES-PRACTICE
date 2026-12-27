# year = int(input("enter year :"))

# if (year % 400 == 0) or (year % 4 ==0 and year % 100 ==0):
#     print("leap year")
# else:
#     print("not a leap year.")
    
    
# password = input("creat your password: ")
# #lenth shoudl be 8 ya jyada at least 1 digit honi chahiye atleast 1 upper case char any is_digit is_upper
# if (len(password) >= 8 and any(c.isdigit() for c in password) and any(c.isupper() for c in password)):
#    print("password is correct.")
# else:
#     print("password is weak")
    
    
#agar income 25000 ya usse kam h to print no tax ya 0 agr 250001 se 5 lac tak h to print 5 % tax agr 500000 se 10 lac tak h to print 20 % tax 1o lakh se 1 to 30 % 

# income = float(input("enter your income = "))
# if income <= 250000:
#     print("no tax on your income", income)
# elif income > 250000 and income <= 500000:
#     print("tax = ", income * (5/100))
# elif income > 500000 and income <= 100000:
#     print("tax = ", income * (20/100))
# else:
#     print("tax = ", income * (30/100))    
    
    
    
    
    
# #atm with drow logic - 1 . ammount is multiplayer of 100, balance >= amount
# balance = int(input("enter your balance: "))
# ammount = int(input("enter your input"))
# if ammount % 100 == 0 and ammount <= balance:
#     print("ammount is debitable .")
# else:
#     print("try again.......")




# city_name = ['pune','mumbai','delhi','kolkata']
# count = 0 
# for city in city_name:
#     print(f'at index[count] city is [city]')
#     count+=1

# city_name = ['pune','mumbai','delhi','kolkata']
# for i,j in enumerate (city_name):
#     print(f'at index [i] city is [j]')
    

# set = {10,20,30}
# print(set)
# set.add(40)
# print(set)
# set.remove(20)
# print(set)

# a = {}
# b = set()
# print(type(a))
# print(type(b))

# fruits = {"apple","banana"}
# fruits.add("guava")
# print(fruits)
# fruits.remove("apple")
# print(fruits)
# fruits.update(["mango","orange","banana"])
# print(fruits)


#difference function
# a = {1,2,3,4,5}
# b = {1,3,5,6,7}
# # print(b-a)
# print(b.difference(a))
# fruits = {"banana","mango","orange","guava"}

# # print(fruits)
# fruits_list= list(fruits)
# print(fruits_list)
# print(type(fruits_list))
# ############################################################sorted function

# fruits = ['apple','banana','orange','guava']
# sorted_fruits= sorted(fruits)
# print(sorted_fruits)
# print(type(sorted_fruits))

# set1 = {2,3,7,300,'python','java','science',4,5,6,700}
# set1.remove(7)
# # set1.remove(500)   ##ye error dega 
# set1.discard(500)    ## but ye error nhi dega
# print(set1)

# set1.pop()
# print(set1)
# set1.clear()
# print(set1)


# s1 = {2,3,40,50,10,5,10,20}
# list1 = [1,10,20,30]

# s1.update(list1)
# print(s1)
s2 ={2,3,4,5,6,7,8}
s1 = (2,3,4,5,6,7,8)
fs1 = frozenset(s1)
fs2 = frozenset(s2)
print(fs1)
print(fs2)
