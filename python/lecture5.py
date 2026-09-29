# i = 1
# while i <= 100:
#     print("hello")
#     i += 1
# print(i)
    
    
# #print number from 1 to 100
# i = 1
# while i <= 100: #stoping condition
#     print(i)
#     i += 1

# #print number from 100 to 1
# i = 100
# while i >= 1:
#     print(i)
#     i -= 1

# print the multiplication table of a number n
# n = int(input("enter your number : "))
# i = 1
# while i <= 10:
#     print(n * i)
#     i += 1
    
# # print the element of the following List using a loop [1,4,9,16,25,36,49,64,81,100]
# i = 1
# while i <= 10:
#     print(i ** 2) # i^2
#     i += 1    # wrong 
###right
# nums = [1 ,4 ,9 ,16 ,25 ,36 ,49 ,64 ,81 ,100]
# print(type(nums))
# index = 0
# while index < len(nums):
#     print(nums[index])
#     index += 1
    
# search for a number X in this tuple using loop. (1,4,9,16,25,36,49,64,81,100)
# nums = (1, 4, 9, 16, 25, 36, 49, 64, 81, 100)
# X = 36
# i = 0
# while i < len(nums):
#     if(nums[i] == X):
#        print("found at index ",i)
#     else:
#        print("finding..............")    
#     i += 1
    
    
# break & continue keyword
# i = 1 
# while i <= 10:
#     print(i)
#     if(i == 3):
#         break
#     i += 1
    
# print("end of loop")    

# i = 1 
# while i <= 10 :
#     if(i == 3):
#         i+=1
#         continue
#     print(i)
#     i += 1 


########### for loop ( we can use "else" in for loop as optional part)
# nums = [1, 2 ,3 ,4, 5, 6 ,7 ,8, 9]
# for val in nums:
#     # print(val)
    
# veggies = ("raj", "krishna", "wword", "yas")
# for name in veggies:
#     print(name) 

# str = "rajkumar"
# for char in str:
#     if(char == 'u'):
#         print("u found")
#         break
#     print(char)
# else:
#     print("end")   
     
# list = (1, 4, 9, 16, 25, 36, 49, 64, 81, 100) #leanier search
# i = 0
# for val in list:
#     if(val == 49):
#         print("val found", i)
#     i += 1
    
    
###Range() Function in python

# seq = range(10) #range(stop)
# for i in seq:
#     print(i)

# for i in range(2, 10): #range(start, stop)
#     print(i)

# for i  in range(2, 10 ,2): #range(start, stop, step)
#     print(i)

# for i in range(100, 0 ,-1):
#     print(i)
    
## pas function in python

# for i in range(5):
#     print(i)
#     pass
# print("....")


# WAP to find the sum of first n numbers ( using while)
# n = int(input("enter value"))
# sum = 0 
# i = 1
# while i <= n:
#     sum = sum + i
#     i += 1
# print(sum)    

# WAP to find the factorial of first n numbers . ( using for )
# n = int(input("enter value"))
# fact = 1
# for i in range(1, n+1):
#     fact *= i
# print("factorial =", fact)
