#### function & recursion

#function definition
# def calc_sum(a, b):  #parameters
#     return a + b 

# sum = calc_sum(10, 10) #function call
# print(sum)

# def printhello(): #function definition
#     print("Hello world")
    
# printhello() #function call

# #average of 3 numbers 
# def average(a, b, c):
#     sum = a + b + c
#     ave = sum / 3
#     print(ave)
#     return ave

# average(1, 2, 3) 

 
# #lenth of list
# # cities = ["delhi", " jaipur", "alwar", "gurugram", "jodhpur"]
# def lenth(list):
#     print(len(list))
#     return len
# # lenth(cities)

# nums = [1, 2, 3 ,4, 5, 6, 7]
# lenth(nums)


##print the element of a list in a single line
# nums = [1, 2, 3 ,4, 5, 6, 7]
# cities = ["delhi", " jaipur", "alwar", "gurugram", "jodhpur"]
# def element(list):
#     for el in list:
#         print(el ,end = " ")
        
# element(nums)

# ##for calculate factorial
# def fact(n):
#     i = 1
#     fac = 1
#     while i <= n:
#         fac = fac * i
#         i += 1
#     print("factorial = ",fac)
# fact(5)


# ###to convert USD to INR.
# def INR(usd):
#     inr = usd * 83
#     print(inr)
#     return(inr)
# INR(50)
    
# ###check even & odd
# def check(n):
#     if(n%2 == 0):
#         print("EVEN")
#     else:
#         print("ODD")
        
# check(45)

###recursion
# def show(n):
#     if(n == 0):  ###base case
#         return
#     print(n)
#     show(n-1)
    
# show(6)

# def fact(n):
#     if(n == 0 or n == 1):
#         return 1
#     else:
#         return fact(n-1) * n
    
# print(fact(5))


# def sum(n):
#     if(n == 0):
#         return 0
#     return sum(n-1) + n
# sum(5)
# print(sum(5))



# fruits = ["mango", "banana", "payaya", "apple"]
# def print_list(list ,idx=0):
#     if(idx == len(list)):
#         return
#     print(list[idx])
#     print_list(list ,idx+1)
# print_list(fruits)