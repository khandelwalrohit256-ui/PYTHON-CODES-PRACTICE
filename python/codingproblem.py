# ##1. check even or odd
# num = int(input("enter  number : "))
# if(num % 2 == 0):
#     print("number is even.\n","enter your second number")
# else:
#     print("number is odd.\n", "enter your second number")
    
# ##2. check given number is positive negetive or zero 
# num = int(input("enter number: "))
# if(num < 0):
#     print("number is negative.")
# elif(num == 0):
#     print("number is zero.")
# else:
#     print("number is positive.")

# ##3. print largest number 
# a = int(input("enter first  number: "))
# b = int(input("enter second number: "))
# if a > b:
#     print(a, "is largest.")
# elif b > a:
#     print(b, "is largest.")
# else:
#     print("Both numbers are equal.")

# ##4. simple calculater
# a = int(input("enter first  number: "))
# operater = (input("enter operater like + ,- ,* ,/, %, ^: "))  
# b = int(input("enter second number: "))
# if (operater == "+"):
#     print(a + b)
# elif (operater == "-"):
#     print(a - b)
# elif (operater == "*"):
#     print(a * b)
# elif (operater == "/"):
#     print(a / b)
# elif (operater == "^"):
#     print(a ** b)
# else:
#     print(a % b)

# ##5. take number as input by user and count digit 
# num = input("enter first  number: ")
# idx = 0
# if (num[idx] == "-"):
#     print(len(num) - 1)
# else:
#     print(len(num))

# ## OR

# num = int(input("enter number: "))

# # negative number handle
# if num < 0:
#     num = -num

# count = 0

# # special case: 0
# if num == 0:
#     count = 1
# else:
#     while num > 0:
#         num = num // 10
#         count += 1

# print("number of digits =", count)

# ##6. reverse number print
# num = int(input("enter number"))
# sign = 1
# if num < 0:
#     sign = -1
#     num = -num
    
# rev = 0
# while num != 0:
#     digit = num % 10
#     rev = rev*10+digit
#     num = num // 10
    
# print("reverse number is : ", sign* rev)
    
# ##7. check palimdrom
# num = int(input("enter number :"))
# sign = 1
# j = num
# if j < 0:
#     sign = -1
#     j = -j
    
# rev = 0
# while j != 0:
#     digit = j % 10
#     rev = rev*10+digit
#     j = j // 10
    
# if (rev == num):
#     print(num ,"is palimdrom!")
# else:
#     print(num,"is not palimdrom!")
    
# ##OR

# num = int(input("enter number: "))

# # negative numbers are not palindrome
# if num < 0:
#     print(num, "is not palindrome")
# else:
#     temp = num
#     rev = 0

#     while temp != 0:
#         digit = temp % 10
#         rev = rev * 10 + digit
#         temp = temp // 10
#     if rev == num:
#         print(num, "is palindrome")
#     else:
#         print(num, "is not palindrome")

# ###8. Prime number check 
# num = int(input("enter number : "))
# if num <= 1:
#     print("num is not prime !")
# else:
#     n = 2
#     prime = True
#     while n < num:
#         if num % n == 0:
#             prime = False
#             break
#         n += 1
    
# if prime:
#     print(num , "is prime number !")
# else :
#     print(num, "is not prime number!")


# ####9. prime number print between 1 to N 
# N = int(input("enter end of prime number : "))
# num = 2
# while num <= N:
#     i = 2
#     Prime = True
#     while i < num:
#         if num % i == 0:
#             Prime = False
#             break
#         i += 1
    
#     if Prime:
#         print(num, end=" ")
#     num += 1


# ##10. fibonacci series 
# n = int(input("enter number of series :  "))
# print("fibonacci series : ")
# a = 0
# b= 1
# count = 0
# while count < n:
#     print(a , end=" ")
#     temp = a + b
#     a = b
#     b = temp
#     count += 1   


# ###11 factorial 
# N = int(input("enter factorial number : "))
# j = N
# fact = 1 
# while N > 0:
#     fact = fact * N
#     N -= 1
# print("factorial of",j)
# print(fact) 
    
# ### count vowel in string 
# str = input("enter any string : ")
# count = 0
# for v in str:
#     if v in "aeiouAEIOU":
#         count += 1
        
# print("total vowel in",str)
# print(count)


# ### 12. armstrong number check 
# number = int(input("enter number : "))
# j = number 

# sum = 0  
# while number > 0  :
#     remain = number % 10
#     sum = (remain ** 3) + sum
#     number = number // 10
    
# if sum == j:
#     print(j ,"is a armstrong number.")
# else:
#     print(j,"is not a armstron number.")
      

### 13. star pattern in trigle 
# num = int(input("enter input : "))
# r = 1
# while r <= num :
#     c = 1
    
#     while c <= r :
#         print("*",end=" ")
#         c+=1
#     print()   
#     r += 1  
   
#### reverse pattern
# num = int(input("enter : "))
# r = num
# while r >= 1:
#     c = 1
#     while c <= r:
#         print("*",end=" ")
#         c += 1
#     print()
#     r -= 1 


# # 14 .## 1234 patter in tringle 
# num = int(input("enter number :"))
# r = 1
# while r <= num:
#     c = 1
    
#     while c <= r:
#         print(c , end=" " )
#         c+=1
#     print()
#     r += 1

#  15.strong number check 
# num = int(input("enter a number : "))
# temp = num
# sum = 0
# while num > 0:
#     fact = 1
#     remain = num % 10
#     while remain >= 1:
#         fact = fact * remain
#         remain -= 1
#     sum = sum + fact 
#     num = num // 10
# if sum == temp:
#     print(temp ,"is a super value.")
# else:
#     print(temp,"is not a super value.")
            
        
# 16. ##perfect number check 
# num = int(input("enter a number : "))
# j = num 
# sum = 0 
# n = 1
# while num > n:
#     mod = num % n
#     if mod == 0:
#         sum = sum + n
#     n+=1
# if sum == j:
#     print(j,"is a perfect number.")
# else:
#     print(j,"is not a perfect number.")
    
# 17. ## Harshad number check 
# num = int(input("enter a number : "))
# temp = num 
# sum = 0 
# while num >= 1:
#     remain = num % 10
#     sum = sum + remain
#     num = num // 10
# if temp % sum == 0:
#     print(temp,"is a harshad number.")
# else:
#     print(temp,"is not a harshad number.")

###### MINI PROJECT #####
# 1. Check Prime
# 2. Check Armstrong
# 3. Check Perfect
# 4. Check Harshad
# 5. Exit
# while True:
#     print("\n1. Armstrong Number")
#     print("2. Prime Number")
#     print("3. Perfect Number")
#     print("4. Harshad Number")
#     print("5. Strong Number")
#     print("6. Exit")

#     choice = input("enter choice (1-6): ")

#     if choice == "6":
#         print("Program exited.")
#         break

#     num = int(input("enter number: "))

#     # 1. Armstrong
#     if choice == "1":
#         temp = num
#         total = 0
#         while num > 0:
#             d = num % 10
#             total += d ** 3
#             num //= 10

#         if total == temp:
#             print("Armstrong Number")
#         else:
#             print("Not Armstrong")

#     # 2. Prime
#     elif choice == "2":
#         if num <= 1:
#             print("Not Prime")
#         else:
#             i = 2
#             prime = True
#             while i < num:
#                 if num % i == 0:
#                     prime = False
#                     break
#                 i += 1
#             print("Prime" if prime else "Not Prime")

#     # 3. Perfect
#     elif choice == "3":
#         total = 0
#         i = 1
#         while i < num:
#             if num % i == 0:
#                 total += i
#             i += 1
#         print("Perfect Number" if total == num else "Not Perfect")

#     # 4. Harshad
#     elif choice == "4":
#         temp = num
#         s = 0
#         while num > 0:
#             s += num % 10
#             num //= 10
#         print("Harshad Number" if temp % s == 0 else "Not Harshad")

#     # 5. Strong
#     elif choice == "5":
#         temp = num
#         total = 0
#         while num > 0:
#             d = num % 10
#             f = 1
#             while d > 1:
#                 f *= d
#                 d -= 1
#             total += f
#             num //= 10
#         print("Strong Number" if total == temp else "Not Strong")

#     else:
#         print("Invalid choice")
        
        
# 17. ## prime number check in function

# def prime_number():
    
#     if(num <= 1):
#         print(num,"is not prime number.")
#         return
#     else:
#         prime = True
#         i = 2
#         while(num > i):
#             if(num % i == 0):
#                 prime = False
#                 break
#             i += 1
#     if prime == True:
#         print(num,"is prime.")
#     else:
#         print(num,"is not a prime a number.")
# num = int(input("enter number : "))
# prime_number() 


# def prime_number_between_1_to_100():
#     n = 100
#     num = 2
#     sum = 0 
#     while (num <= n):
#         i = 2
#         prime = True
#         while(num > i):
#             if(num % i == 0):
#                 prime = False
#                 break
#             i += 1
#         num += 1
#         if prime == True:
#             sum += 1

    
#     print("total prime number 1 to 100 is", sum)
# prime_number_between_1_to_100()      

# # 18.##armstrong number function
# def check_armstrong_number(n):
#     j = n
#     sum = 0
#     while n >= 1:
#        remain = n % 10
#        sum = sum + (remain ** 3)
#        n = n // 10 
       
#     if sum == j:
#         print(j,"is a armstrong number.")
#     else :
#         print(j,"is not a armstrong number.") 
            

# check_armstrong_number(153)
# check_armstrong_number(121)


    
# def prime(n):
    
#     if n <= 1:
#        return False
      
#     else:
#         i = 2
       
#         while(n > i) :
#             if(n % i == 0):
#                 return False
               
#             i += 1
    
#         return True 
# n = int(input("enter number: "))

# if prime(n):
#     print("Prime number")
# else:
#     print("Not prime number")


# def armstrong(n):
#     j = n
#     sum = 0 
#     while n > 0:
#         remain = n % 10
#         sum = (remain ** 3) + sum
#         n = n // 10
#     if sum == j:
#         return True
#     else:
#         return False
# n = int(input("enter number : "))
# if armstrong(n):
#     print(n,"is a armstrong number.")
# else:
#     print(n,"is not a armstrong number.")                   
           
### mini project using function           
# def prime(n):
#     if n <= 0:
#         return False
#     else:
#         i = 2
#         while n > i:
#             if(n % i == 0):
#                 return False
#             i += 1
#         return True

    
# def armstrong(n):
#     j = n
#     total = 0 
#     while n > 0:
#         remain = n % 10
#         total = (remain ** 3) + total
#         n = n//10
#     if total == j:
#         return True
#     else:
#         return False

    
# def perfect(n):
#     j = n
#     total = 0 
#     i = 1 
#     while n > i:
        
#         if n % i == 0:
#            total = total + i
#         i += 1
#     if total == j:
#         return True
#     else:
#         return False

    
# def harshad(n):
#     j = n
#     total = 0 
#     while n > 0 :
#         remain = n % 10 
#         total = total + remain
#         n = n // 10
#     if j % total == 0:
#         return True
#     else:
#         return False

# while True:    
#     print("MENU :- ")
#     print(" 1. prime number check\n","2. armstron number check\n","3. perfect number check\n","4. harshad number check\n","5. EXIT")
#     choose = input("select one of these : ")
#     if choose == '5':
#         print("THANK YOU.")
#         break
#     n = int(input("enter number = "))
#     if choose == '1':
#         print("prime" if prime(n) else "not prime")
#     elif choose == '2':
#         print("armstrong." if armstrong(n) else "not armstrong")
     
#     elif choose == '3':
#         print("perfect." if perfect(n) else "not perfect") 
#     elif choose == '4':
#         print("harshad" if harshad(n) else"not harshad")
    
#     else:
#         print("invalid number. please try again. ") 
    
##19.### 
# list = []

# i = 1
# while i <= 5:
#     n = int(input("enter a number."))
#     list.append(n)
#     i += 1
    
# print(list)
# sum = 0 
# for j in list:
#     sum = sum + j
# print(sum)


### 20.print a list jisme user se value lo 5 bar fir ek nyi list creat kro usme even number dalo us list me se
# number = []

# i = 1
# while i <= 5:
#     n = int(input("enter a number."))
#     number.append(n)
#     i += 1

# print(number)
# even = []
# for n in number:
#     if n % 2 == 0:
#         even.append(n)
# print(even) 


####21. print a list and then usme se max or minimum value print kre 
# number = []
# i = 1
# while i <= 10:
#     n = int(input("enter a number="))
#     number.append(n)
#     i += 1
# print(number)
# idx = 1
# maximum = number[0]
# while idx < (len(number)):
   
#     if maximum < number[idx]:
#         maximum = number[idx]
#     idx += 1
# print(maximum,"value is maximam in this list")
# minimum = number[0]
# idx = 1 
# while idx < len(number):
   
#     if minimum > number[idx]:
#         minimum = number[idx]
#     idx += 1
# print(minimum,"value is minimam in this list")

###print second largest in list
# number = []
# i = 1
# while i <= 10:
#     n = int(input("enter a number="))
#     number.append(n)
#     i += 1
# print(number)
# idx = 1
# maximum = number[0]
# while idx < (len(number)):
   
#     if maximum < number[idx]:
#         maximum = number[idx]
#     idx += 1
# number.remove(maximum)
# print(number)
# maximum2 = number[0]
# idx = 1
# while idx < (len(number)):
   
#     if maximum2 < number[idx]:
#         maximum2 = number[idx]
#     idx += 1
# print(maximum2,"value is 2nd largest in this list")
######################################################OR BY CHATGPT
# numbers = []

# for i in range(10):
#     n = int(input("Enter a number: "))
#     numbers.append(n)

# largest = numbers[0]
# second = None

# for n in numbers:
#     if n > largest:
#         second = largest
#         largest = n
#     elif n != largest and (second is None or n > second):
#         second = n

# if second is None:
#     print("No second largest number")
# else:
#     print(second, "is the second largest")


###23. print no. of frequency in list
# numbers = []
# for i in range(10):
#     n = int(input("Enter a number: "))
#     numbers.append(n)
# numbers.sort()
# i = 0 
# while i < len(numbers):
#     count = 1 
#     j = i + 1
#     while j < len(numbers) and numbers[j]==numbers[i]:
#         count +=1 
#         j +=1 
#     print(numbers[i],"=",count)
#     i = j

###24. user se string lo or usme chaeck kro ki konsa alphabet kitni bar aaya h 
# str = input("enter a string. : ")
# str = ''.join(sorted(str))                           ##### ham is function ka use krke phle sring ko sort krke list se wapas string me convert krte h
# i = 0 
# while i < len(str):
#     count = 1
#     j = i +1 
#     while j < len(str) and str[j]==str[i]:
#         count+=1
#         j +=1 
#     print(str[i],'=',count)
#     i = j
     
### 25. check palindrome in string
# string = input("write a sring.=")
# j = string
# i = len(string)-1
# k = ''
# while i >= 0:
#     k = k + string[i]
#     i -=1
# if k == j:
#     print(j,"is a palimdrone string.")
# else:
#     print(j,"is  not a  palimdrone string.")


## 26.user se string input lo or usme se check kro kitne vowel h or kitne constant h
# sen = input("write a sen=")
# vowel = 0
# constant = 0 
# for ch in string:
#     if ch in 'aeiouAEIOU':
#         vowel += 1
#     elif ch in 'bcdfghjklmnpqrstvwxyzBCDFGHJKLMNPQRSTVWXYZ':
#         constant += 1
# print('vowel= ',vowel,'constant=',constant)

    
## 27. sentence me word count krna 
# sentence = input("enter a sentence = ")

# count = 0
# inside_word = False

# for ch in sentence:
#     if ch.isalpha():
#         if inside_word == False:
#             count += 1
#             inside_word = True
#     else:
#         inside_word = False

# print("Total words =", count)

### work on mini project based on sring 
# Ek program jo:
# length bataye
# reverse kare
# palindrome check kare
# vowels / consonants bataye
# word count kare

#ans 
# print(" Welcome............")
# while True:
#     n = input( " Please Press '1' for next movement. And for exit press '0' = ")
#     if n == '1':
#         print(' I Can Do Only These Works On String And Sentence........\n')
#         print(' 1.lenth of string/sentence\n','2.string/sentence ko reverse krna.\n','3.check palindrome in string/sentence.\n','4.count vowel / constant\n','5.count word in a sentence')
#         str = input("Enter your string/sentence....= ")
#         u = input('choose a function(0/1/2/3/4/5/6)...... = ')
#         if u == '1':
#             lenth= len(str)
#             print("The length of string is = ",lenth)
        
       
#         elif u == "2":
#             rev = str[::-1]
#             print(rev)
#         elif u == "3":
#             rev = str[::-1]
#             if rev == str:
#                 print("this string or sentence is palindrome.")
#             else:
#                 print("this string is not a palindrome string.")
#         elif u == "4":
#             vowel = 0
#             constsnt = 0 
#             for ch in str:
#                 if ch in "aeiouAEIOU" :
#                     vowel += 1
#                 elif ch.isalpha():
#                     constant += 1
#             print("in this string no.of vowel is",vowel,"and constanr is ",constant)
#         elif u == "5":
#             count = 0 
#             inside_word = False
#             for ch in str:
#                 if ch.isalpha():
#                     if inside_word == False:
#                         count+=1
#                         inside_word = True
#                     else:
#                         inside_word = False
#             print("total word in this sentence",count)
            
#         else :
#             print("invalid input..... ")
#     if n == "0":
#         print("Program ended.....")
#         break


##28 . make a dictionary
# dictn = {
#     "Name" : 'Rajkumar Ghiya',
#     'Age' : 17,
#     'city' : 'jaipur'
# }
# for key in dictn:
#     print(key,'->',dictn[key])

##29. 
# l = [1,2,2,3,3,3,4,4,4,4]
# dictn= {}
# for n in l :
#     if n in dictn:
#         dictn[n] += 1
#     else :
#         dictn[n] = 1
# print(dictn)

    
# l = [5,5,5,2,2,9,1,1,1,1]  
# dictn = {}
# for n in l:
#     if n in dictn:
#         dictn[n] += 1
#     else:
#         dictn[n] = 1 
# print(dictn) 
    

# #30. ## in dictionary most frequent number 
# dictn = {
#     5 : 3,
#     2 : 2,
#     9 : 1,
#     1 : 4
# }
# # count = min(dictn.values())
# count= float('inf')
# min_key = None
# for n in dictn:
#     if count > dictn[n]:
#         count = dictn[n]
#         min_key = n
    
# print('min frequent number',min_key,':',count)   

     
#31 ##list me se most frequent number or least frequent number nikalna 
# l= [1,2,2,3,3,3,4,4,4,4,5,5,5,5]
# dictonary = {}
# for n in l:
#     if n in dictonary:
#         dictonary[n] += 1
#     else :
#         dictonary[n] = 1
# print(dictonary)
# count = 0 
# total = float('inf')
# max_key = None
# min_key = None
# for k in dictonary:
#     if count < dictonary[k]:
#         count = dictonary[k]
        
        
# for m in dictonary:
#     if total > dictonary[m]:
#         total = dictonary[m]
#         min_key = m
# print("max key & min key is ",max_key,k,'&',min_key,"in this dictonary.")       

#32## [1,2,2,3,3,3,4,4,4,4,5,5,5,5] most frequent or least frequent 
# l = [1,2,3,3,3,4,4,4,4,5,5,5,5]
# dictan = {}
# for n in l:
#     if n in dictan:
#         dictan[n] += 1
#     else :
#         dictan[n] = 1
# print(dictan)
# max_count = 0
# count = []
# min_count = float('inf')
# total = []
# max_key = None
# min_key = None

# for n in dictan:
#     if max_count < dictan[n]:
#         max_count = dictan[n]
        
# for m in dictan:
#     if max_count == dictan[m]:
#         count.append(m)
    
# for k in dictan:    
#     if min_count > dictan[k]:
#         min_count = dictan[k]
        
# for o in dictan:
#     if min_count == dictan[o]:
#         total.append(o) 
           
# print("most frequent number in this dict is",count,"and least frequent number is",total)

# ### using functions and loops
# l = [1,2,3,3,3,4,4,4,4,5,5,5,5]
# dictan = {}
# for n in l:
#     if n in dictan:
#         dictan[n] += 1
#     else :
#         dictan[n] = 1
# print(dictan)

# max_count = max(dictan.values())
# min_count = min(dictan.values())
# most_frequent = []
# least_frequent = []
# for key in dictan:
#     if dictan[key] == max_count:
#         most_frequent.append(key)
#     if dictan[key] == min_count:
#         least_frequent.append(key)

# print("Most frequent =", most_frequent)
# print("Least frequent =", least_frequent)
        


# ##33.##  print Common numbers & All unique numbers combined
# A = [1,2,3,4,5]
# B = [4,5,6,7]
# A = set(A)
# B = set(B)
# print(A.intersection(B))
# print(A.union(B))
# print(A & B)
# print(A | B)


##34.## elements jo sirf ek list me hain (common nahi)
# A = [1,2,3,4,5]
# B = [4,5,6,7]
# setA = set(A)
# setb = set(B)
# print(setA ^ setb)
# print(setb.difference(setA))
# print(setb - setA)


# ##35## numbers jo sirf A me hain, B me nahi
# A = [1,2,3,4,5]
# B = [4,5,6,7]
# setA = set(A)
# setB = set(B)
# print(setA - setB)
# print(setA.intersection(setB))

# ##36##  numbers jo sirf B me hain, A me nahi
# A = [1,2,3,4,5]
# B = [4,5,6,7]
# setA = set(A)
# setB = set(B)
# print(setB - setA)
         
         
         
##37. ## file creat kro or write kro
# f= open("myfile.txt","w")
# f.write("I am learning Python")
# f.close()



##38.## user se name ka input lo usko file me write kro fir read krke prnt kro
# name = input("enter your name : ")
# with open('myfile.txt','w') as f:
#     f.write(name)
# with open('myfile.txt','r') as f:
#     data = f.read()
# print(data)


##39. ## user se 5 name ka input lo unko file me save kro and fir un name ko print kro
# name = input("enter your name : ")
# with open('myfile.txt','w') as f:
    # f.write(name)
# l = 1 
# while l <= 5:
#     name = input("enter name : ")
#     with open('newfile.txt','a') as f:
#         f.write(name + "\n")
#     l += 1
# print("5 name saved in file successfully....!")
# print("name in file.....")
# with open('newfile.txt','r') as f:
#     data = f.read()
# print(data)

############################################## OOPS ###########################################
## 1.## 40. class car bnao usme properties use kro brand color price contructer use kro object bnao print kro black bmw 2000000
# class car():
#     def __init__(self,color,brand,price):
#         self.color = color
#         self.brand = brand
#         self.price = price
# c1 = car('black','BMW',20000000)
# print(c1.brand)
# print(c1.color)
# print(c1.price)

##2. ## 41. class Car me star and stop method add kro .
# class Car():
#     def __init__(self,color,brand,price):
#         self.color = color
#         self.brand = brand
#         self.price = price
#     def start(self):
        
#         print("car is started............")
#     def stop(self):
#         print("car stopped...........")
# c1 = Car('black','BMW',20000000)
# print(c1.brand)
# print(c1.color)
# print(c1.price)
# c1.start()
# c1.stop()

## 3. ## 42. class "vehicle" method start and child class "bike" method stop
# class Vehicle():
#     def start(self):
#         return "vehicle started......!"
# class Bike(Vehicle):
#     def stop(self):
#         return 'bike stopped......!'
# v1 = Vehicle()
# print(v1.start())
# b1 = Bike()
# print(b1.start())
# print(b1.stop())

##4. ## 43.
# class Vehicle():
#     def start(self):
#         return "vehicle started......!"
# class Bike(Vehicle):
#     def stop(self):
#         return 'bike stopped......!'
#     def start(self):
#         return "bike run fast."
# v1 = Vehicle()
# print(v1.start())
# b1 = Bike()
# print(b1.start())
# print(b1.stop()) 

##5. ## 44.
# class Vehicle():
#     def start(self):
#         print("vehicle started......!")
# class Bike(Vehicle):
#     def stop(self):
#         print('bike stopped......!')   #### incapsulation
#     def start(self):
#         super().start()
#         print("bike turbo mode on.")
# v1 = Vehicle()
# v1.start()
# b1 = Bike()
# b1.start()
# b1.stop() 

## 6. ## 45.
# class Student:
#     def __init__(self, marks):
#         self.__marks = marks   # private variable

#     def setmarks(self, new_marks):
#         self.__marks = new_marks

#     def getmarks(self):
#         return self.__marks


# s1 = Student(85)

# print("Marks =", s1.getmarks())

# s1.setmarks(75)

# print("Updated Marks =", s1.getmarks())




### 7. ## 46.
# class BankAccount:
#     def __init__(self,accountno,Tbalance):
#         self.accountno = accountno
#         self.__Tbalance = Tbalance
#     def deposit(self,amount):
#         print("before deposit:",self.__Tbalance)
#         self.__Tbalance += amount
#         print('After deposit:',self.__Tbalance)
#     def withdraw(self,amount):
#         if amount <= self.__Tbalance:
#             self.__Tbalance -= amount
#             print("available balance",self.__Tbalance)
#         else:
#             print("insufficient balance...!")
#     def getbalance(self):
#         print('balance current status=',self.__Tbalance)
# b1 = BankAccount(234556,5)
# b1.deposit(500)
# b1.withdraw(500)
# b1.getbalance()
        
        
##8. ## 47 
# class Shape:
#     def Area(self):
#         return 
# class Circle(Shape):
#     def __init__(self,r):
#         self.r = r
#     def Area(self):
#         return 3.14 * self.r * self.r
# class Rectangle(Shape):
#     def __init__(self,l,b):
#         self.l = l 
#         self.b = b
#     def Area(self):
#         return self.l * self.b
          
# shapes = [Circle(2),Rectangle(2,2)]
# for s in shapes:
#     print(s.Area())        

##10. ## 48
# class Employee:
#     def __init__(self, salary):
#         self.__salary = salary 
        
#     def setsalary(self,amount):
#         if amount < 0 :
#             print("not possible. this amount could not be set ..")
            
#         else:
#             self.__salary = amount
            
#     def getsalary(self):
#         return self.__salary
    
# e1 = Employee(50000)
# e1.setsalary(-2000)
# print(e1.getsalary())
                        
## 11. ##49
# class person:
#     def __init__(self,name,age):
#         self.name = name 
#         self.age = age
        
#     def detail(self):
#         print('name = ',self.name)
#         print('age',self.age)
        
# class teacher(person):
#     def __init__(self,name,age,subject):
#         super().__init__(name,age)
#         self.subject = subject
        
#     def detail(self):
#         super().detail()
#         print('subject = ',self.subject)
# t1 = teacher('ram',20,'math')
# t1.detail()

##12.## 50
# class payment:
#     def __init__(self,balance):
#         self.balance = balance
#     def pay(self,amount):
#         self.balance -= amount
#         pass
# class upi(payment):
#     def pay(self,amount):
#         print('before tranjection=',self.balance)
#         print("by upi your amount is paid in 24 hrs")
#         self.balance -= amount
#         print('after tranjection=',self.balance)
# class creditcard(payment):
#     def pay(self,amount):
#         print('before tranjection=',self.balance)
#         print("by upi your amount is paid in 12 hrs")
#         self.balance -= amount
#         print('after tranjection=',self.balance)
# class cash(payment):
#     def pay(self,amount):
#         print('before tranjection=',self.balance)
#         self.balance -= amount
#         print('after tranjection=',self.balance)
        
# payments = [upi(1000), creditcard(1000), cash(1000)]

# for p in payments:
#     p.pay(200)
    
            
            
# ATM machine

# class BankAccount:
#     def __init__(self,accountno,name,pin,balance):
#         self.accountno = accountno
#         self.name = name
#         self.__pin = pin
#         self.__balance = balance
#     def menu(self):
       
#         print("1.Deposit")
#         print("2.Withdraw")
#         print("3.Cange Pin")
#         print("4.Check Balance")
#         print("5.Exit")
#         while True:
#             n = input("Please choose a number for use atm function(1/2/3/4/5)...!  = ")
       
#             if n == '5':
#                 print("Thank You...!")
#                 break
#             elif n == '1':
#                 ammount = int(input("Enter ammount: "))
#                 self.__balance += ammount
#                 print("Ammount is successfully deposited....")
#                 print('please check balance...')
#             elif n == '2':
#                 pin = int(input("Enter your Pin"))
#                 if pin == self.__pin:
#                     withdraw = int(input("Enter Ammount: "))
#                     if withdraw <= self.__balance:
#                         self.__balance -= withdraw
#                         print('Ammount withdraw successfull..')
#                     else:
#                         print('account have not suffiecient balance for you')
#                 else:
#                     print('Invalid Pin...>> Try again..')
#             elif n=='3':
#                 opin = int(input("Enter Old Pin : "))
#                 if opin == self.__pin:
#                     npin = int(input("Enter New Pin: "))
#                     self.__pin = npin
#                     print('New Pin has Created successfully...')
#                 else:
#                     print("invalid old pin.")
#             elif n == '4':
#                 print('Total Balance in your account->',self.__balance)
#             else:
#                 print("invalid input  >> Try again...")
                
# a1 = BankAccount(568745,"rahul",8956,500)
# a1.menu()
                
                
################ Exception handling
## 51.
# try:
#     n1=int(input('Enter First Number:'))
#     n2 =int(input('Enter Second Number:'))
#     result=n1/n2
# except ValueError:
#     print("Invalid input! Please enter numbers only.")
# except ZeroDivisionError:
#     print("Cannot divide by zero!")
# else:
#     print("Result=",result)
#     print("Program Executed Successfully!")
# finally:
#     print('Program Ended Successfully!')
    
    
## 52.
# while True:
#     try:
#         n1=input('Enter First Number:')
#         if n1 == 'exit':7
#             print('Program Ended.')
#             break       
#         n2 =input('Enter Second Number:')
#         if n2 == 'exit':
#             print('Program Ended.')
#             break
#         n1=int(n1)  
#         n2=int(n2)     
#         result = n1/n2
#     except ValueError:
#         print('Invalid input! Please enter numbers only.')
#     except ZeroDivisionError:
#         print('Cannot divide by zero!')
#     else:
#         print('Result =',result)
        
## 53.
# tup = (2,2,4,4,5,6,7,7,6,1,2,3)
# lst = list(tup)
# lst.sort()
# print(lst)
# list = [1]
# for i in lst:
#     if i not in list:
#         list.append(i)
# print(list)
# tup = tuple(list)
# print(tup) 

##54.##
# class AccountLockedError(Exception):
#     pass

# correct_password = "python123"
# attempts = 3

# while attempts > 0:
#     try:
#         pwd = input("Enter Password: ")

#         if pwd == correct_password:
#             print("Access Granted")
#             break
#         else:
#             attempts -= 1
            
#             if attempts == 0:
#                 raise AccountLockedError("Account Locked")
#             else:
#                 print(f"Wrong password! Attempts left: {attempts}")

#     except AccountLockedError as e:
#         print(e)
#         break


##55.## 
# list = [10, 20, 4, 45, 99]
# largest = 0
# second_largest = 0
# for i in list:
#     if i >= largest:
#         largest = i
# for k in list:
#     if k >= second_largest and k < largest:
#         second_largest = k
# print(second_largest)

#Write a Python program to store student names and their marks using a dictionary. Calculate the average marks of all students. Identify the student who scored the highest marks and display the names of students who scored above the average.

# students = {    # Dictionary to store student names and marks
#     "Rahul": 85,
#     "Aman": 92,
#     "Priya": 78,
#     "Neha": 88,
#     "Kiran": 95
# }
# total_marks = sum(students.values())# Calculate average marks
# average_marks = total_marks / len(students)
# highest_student = max(students, key=students.get)
# highest_marks = students[highest_student]# Find student with highest marks

# print("Average Marks:", average_marks)# Display average marks

# print("Highest Scorer:", highest_student)# Display highest scorer
# print("Highest Marks:", highest_marks)

# print("Students scoring above average:")# Display students scoring above average

# for student, marks in students.items():
#     if marks > average_marks:
#         print(student)


# # String operations program
# text = input("Enter a string: ")

# vowels = "aeiouAEIOU"
# vowel_count = 0
# consonant_count = 0

# for ch in text:
#     if ch.isalpha():
#         if ch in vowels:
#             vowel_count += 1
#         else:
#             consonant_count += 1
# reversed_text = text[::-1]
# clean_text = ""
# for ch in text:
#     if ch.isalnum():
#         clean_text += ch.lower()
# if clean_text == clean_text[::-1]:
#     palindrome_result = "Yes, it is a palindrome."
# else:
#     palindrome_result = "No, it is not a palindrome."
# word_frequency = {}
# words = text.lower().split()
# for word in words:
#     if word in word_frequency:
#         word_frequency[word] += 1
#     else:
#         word_frequency[word] = 1
# print("\nNumber of vowels:", vowel_count)
# print("Number of consonants:", consonant_count)
# print("Reversed string:", reversed_text)
# print("Palindrome check:", palindrome_result)
# print("Word frequency:")
# for word in word_frequency:
#     print(word, ":", word_frequency[word])


# # Shopping cart using list of tuples
# cart = []
# while True:
#     print("\nShopping Cart Menu")
#     print("1. Add item")
#     print("2. Remove item")
#     print("3. View cart")
#     print("4. Calculate total cost")
#     print("5. Exit")
#     choice = input("Enter your choice: ")
#     if choice == "1":
#         item_name = input("Enter item name: ")
#         price = float(input("Enter item price: "))
#         cart.append((item_name, price))
#         print(item_name, "added to cart.")
#     elif choice == "2":
#         item_name = input("Enter item name to remove: ")
#         found = False
#         for item in cart:
#             if item[0].lower() == item_name.lower():
#                 cart.remove(item)
#                 found = True
#                 print(item_name, "removed from cart.")
#                 break
#         if found == False:
#             print(item_name, "not found in cart.")
#     elif choice == "3":
#         if len(cart) == 0:
#             print("Cart is empty.")
#         else:
#             print("Items in cart:")
#             for item in cart:
#                 print("Item:", item[0], "| Price:", item[1])
#     elif choice == "4":
#         total = 0
#         for item in cart:
#             total += item[1]
#         print("Total cost =", total)
#     elif choice == "5":
#         print("Thank you for shopping.")
#         break
#     else:
#         print("Invalid choice. Please try again.")


# Simple data pipeline for student data
# import pandas as pd
# input_file = "raw_student_data.csv"
# output_file = "processed_student_data.csv"
# raw_data = {
#     "Roll No": [101, 102, 103, 104, 105, 106],
#     "Name": ["Rahul", "Aman", None, "Neha", "Kiran", "Ravi"],
#     "Class": ["A", "B", "A", "B", None, "A"],
#     "Marks": [85, -10, 91, None, 95, 120]
# }
# raw_df = pd.DataFrame(raw_data)
# raw_df.to_csv(input_file, index=False)
# df = pd.read_csv(input_file)
# print("Original data:")
# print(df)
# # Clean missing names and classes
# df["Name"] = df["Name"].fillna("Unknown")
# df["Class"] = df["Class"].fillna("Not Assigned")\
# # Convert marks to numbers and replace incorrect marks
# df["Marks"] = pd.to_numeric(df["Marks"], errors="coerce")
# df.loc[(df["Marks"] < 0) | (df["Marks"] > 100), "Marks"] = None
# df["Marks"] = df["Marks"].fillna(df["Marks"].mean())
# # Analyze student performance
# df["Result"] = df["Marks"].apply(lambda marks: "Pass" if marks >= 40 else "Fail")
# df["Grade"] = df["Marks"].apply(
#     lambda marks: "A" if marks >= 80 else "B" if marks >= 60 else "C" if marks >= 40 else "F"
# )
# average_marks = df["Marks"].mean()
# highest_marks = df["Marks"].max()
# lowest_marks = df["Marks"].min()
# print("\nCleaned and processed data:")
# print(df)
# print("\nStudent performance analysis:")
# print("Average marks:", average_marks)
# print("Highest marks:", highest_marks)
# print("Lowest marks:", lowest_marks)
# df.to_csv(output_file, index=False)
# print("\nProcessed data saved into", output_file)


# Pandas program to read, filter, and group CSV data
# import pandas as pd
# csv_file = "students.csv"
# student_data = {
#     "Name": ["Rahul", "Aman", "Priya", "Neha", "Kiran", "Ravi"],
#     "Class": ["A", "B", "A", "B", "A", "B"],
#     "Marks": [85, 72, 91, 68, 95, 80],
#     "City": ["Jaipur", "Delhi", "Jaipur", "Mumbai", "Delhi", "Jaipur"]
# }
# data = pd.DataFrame(student_data)
# data.to_csv(csv_file, index=False)
# df = pd.read_csv(csv_file)
# print("First few rows of the dataset:")
# print(df.head())
# filtered_records = df[df["Marks"] > 80]
# print("\nStudents who scored more than 80 marks:")
# print(filtered_records)
# grouped_data = df.groupby("Class")["Marks"].mean()
# print("\nAverage marks grouped by class:")
# print(grouped_data)


# NumPy array operations
# import numpy as np
# array = np.array([10, 20, 30, 40, 50, 60])
# print("Original array:")
# print(array)
# mean_value = np.mean(array)
# median_value = np.median(array)
# print("Mean:", mean_value)
# print("Median:", median_value)
# reshaped_array = array.reshape(2, 3)
# print("\nReshaped array 2 x 3:")
# print(reshaped_array)
# matrix1 = np.array([[1, 2], [3, 4]])
# matrix2 = np.array([[5, 6], [7, 8]])
# matrix_sum = matrix1 + matrix2
# print("\nFirst matrix:")
# print(matrix1)
# print("Second matrix:")
# print(matrix2)
# print("Matrix addition:")
# print(matrix_sum)


# Contact book using dictionary and file handling
# contacts = {}
# file_name = "contacts.txt"
# while True:
#     print("\nContact Book Menu")
#     print("1. Add new contact")
#     print("2. Search contact")
#     print("3. Display all contacts")
#     print("4. Save contacts to file")
#     print("5. Load contacts from file")
#     print("6. Exit")
#     choice = input("Enter your choice: ")
#     if choice == "1":
#         name = input("Enter contact name: ")
#         phone = input("Enter phone number: ")
#         contacts[name] = phone
#         print("Contact added successfully.")
#     elif choice == "2":
#         name = input("Enter contact name to search: ")
#         if name in contacts:
#             print("Name:", name)
#             print("Phone:", contacts[name])
#         else:
#             print("Contact not found.")
#     elif choice == "3":
#         if len(contacts) == 0:
#             print("Contact book is empty.")
#         else:
#             print("\nAll Contacts:")
#             for name in contacts:
#                 print("Name:", name, "| Phone:", contacts[name])
#     elif choice == "4":
#         with open(file_name, "w") as file:
#             for name in contacts:
#                 file.write(name + "," + contacts[name] + "\n")
#         print("Contacts saved to file successfully.")
#     elif choice == "5":
#         contacts.clear()
#         try:
#             with open(file_name, "r") as file:
#                 for line in file:
#                     name, phone = line.strip().split(",")
#                     contacts[name] = phone
#             print("Contacts loaded from file successfully.")
#         except FileNotFoundError:
#             print("Contacts file not found. Please save contacts first.")
#     elif choice == "6":
#         print("Program ended.")
#         break
#     else:
#         print("Invalid choice. Please try again.")


# Set operations and frozenset example
# set1 = set()
# set2 = set()
# n1 = int(input("How many elements do you want in first set? "))
# for i in range(n1):
#     value = input("Enter element for first set: ")
#     set1.add(value)
# n2 = int(input("How many elements do you want in second set? "))
# for i in range(n2):
#     value = input("Enter element for second set: ")
#     set2.add(value)
# print("\nFirst set:", set1)
# print("Second set:", set2)
# print("Union:", set1.union(set2))
# print("Intersection:", set1.intersection(set2))
# print("Difference set1 - set2:", set1.difference(set2))
# print("Difference set2 - set1:", set2.difference(set1))
# frozen_set = frozenset(set1)
# print("\nFrozenset:", frozen_set)
# try:
#     frozen_set.add("new_element")
# except AttributeError:
#     print("Cannot modify frozenset because it is immutable.")

# # Lambda functions with filter, map, and reduce
# from functools import reduce
# numbers = []
# n = int(input("How many numbers do you want to enter? "))
# for i in range(n):
#     num = int(input("Enter number: "))
#     numbers.append(num)
# even_numbers = list(filter(lambda x: x % 2 == 0, numbers))
# squared_numbers = list(map(lambda x: x * x, numbers))
# total_sum = reduce(lambda x, y: x + y, numbers, 0)
# print("\nOriginal list:", numbers)
# print("Even numbers:", even_numbers)
# print("Squared numbers:", squared_numbers)
# print("Sum of all elements:", total_sum)


# # File handling program for student records
# file_name = "student_records.txt"
# # Create the file if it does not already exist
# with open(file_name, "a") as file:
#     pass
# while True:
#     print("\nStudent Records Menu")
#     print("1. Add student record")
#     print("2. Display all records")
#     print("3. Update student record")
#     print("4. Delete student record")
#     print("5. Exit")
#     choice = input("Enter your choice: ")
#     if choice == "1":
#         roll_no = input("Enter roll number: ")
#         name = input("Enter student name: ")
#         marks = input("Enter marks: ")
#         with open(file_name, "a") as file:
#             file.write(roll_no + "," + name + "," + marks + "\n")
#         print("Student record added successfully.")
#     elif choice == "2":
#         with open(file_name, "r") as file:
#             records = file.readlines()
#         if len(records) == 0:
#             print("No records found.")
#         else:
#             print("\nStudent Records:")
#             for record in records:
#                 roll_no, name, marks = record.strip().split(",")
#                 print("Roll No:", roll_no, "| Name:", name, "| Marks:", marks)
#     elif choice == "3":
#         search_roll = input("Enter roll number to update: ")
#         with open(file_name, "r") as file:
#             records = file.readlines()
#         found = False
#         with open(file_name, "w") as file:
#             for record in records:
#                 roll_no, name, marks = record.strip().split(",")
#                 if roll_no == search_roll:
#                     new_name = input("Enter new name: ")
#                     new_marks = input("Enter new marks: ")
#                     file.write(roll_no + "," + new_name + "," + new_marks + "\n")
#                     found = True
#                 else:
#                     file.write(record)
#         if found:
#             print("Student record updated successfully.")
#         else:
#             print("Student record not found.")
#     elif choice == "4":
#         search_roll = input("Enter roll number to delete: ")
#         with open(file_name, "r") as file:
#             records = file.readlines()
#         found = False
#         with open(file_name, "w") as file:
#             for record in records:
#                 roll_no, name, marks = record.strip().split(",")
#                 if roll_no == search_roll:
#                     found = True
#                 else:
#                     file.write(record)
#         if found:
#             print("Student record deleted successfully.")
#         else:
#             print("Student record not found.")
#     elif choice == "5":
#         print("Program ended.")
#         break
#     else:
#         print("Invalid choice. Please try again.")





# n = int(input())
# i = 0
# student_details = {}
# l = [] 
# while i < n :
#     l = [] 
#     name = input()
#     x = int(input())
#     l.append(x)
#     y = int(input())
#     l.append(y)
#     z = int(input())
#     l.append(z)
#     student_details[name] = l
    
#     i+=1
# wanted_student_details_name = input()
# for a , b in student_details.items():
#     if wanted_student_details_name == a:
#         avg  = sum(b) / len(b)
# print(f"{avg:.2f}")
        
n = int(input())
integer_list = map(int, input().split())
t = tuple(integer_list)

print(hash(t))
    

# Correct code in same way:

# n = int(input("enter number: "))
# records = []
#
# for x in range(n):
#     l = []
#     name = input("enter name: ")
#     grade = float(input("enter grade: "))
#     l.append(name)
#     l.append(grade)
#     records.append(l)
#
# Grade = []
# for i in records:
#     Grade.append(i[1])
#
# Grade.sort()
#
# min_grade = Grade[0]
# second_min = float("inf")
#
# for a in Grade:
#     if a > min_grade and a < second_min:
#         second_min = a
#
# Name = []
#
# for d in records:
#     if d[1] == second_min:
#         Name.append(d[0])
#
# Name.sort()
#
# for e in Name:
#     print(e)
