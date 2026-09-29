# #concatenation
# str1 = "raj"
# str2 = "kumar"

# str = str1 + str2
# print(str)


# #lenth of str
# print(len(str2))
# print(len(str1))


# final_str = str1 + "  " + str2
# print(len(final_str))

# #indexing
# str3 = str2[3]
# print(str3)

# #slicing
# str = "raj  kumar ghiya"
# print(str[:4])  #[0:4]
# print(str[5:])  #[5:len(str)]

# #slicing negative index
# str = "apple"
# print(str[-5 : -2]) ###isme -2 wala word mtlb "l" print nhi hoga 


# # #string functions
# str = "i am a coder"

# print(str.endswith("er"))  ### print true and false
# print(str.capitalize())  ### print all sentence but first letter capital krke
# print(str.replace("a", "o"))    ### ye function is sentence me jha jha bhi a hoga usko o print krega  
# print(str.find("am"))  ### ye function str me se "am" ko find krke iska word no. btaega 
# print(str.count("a"))         #### ye function ye count krega ki a str me kitni bar aaya h 


# #conditional statement
# age = int(input("enter your age"))
# if(age >= 18):
#     print("you can vote.\nyou can drive")
# elif(age < 18):
#     print("you can not drive .\nyou can not vote")
        
 
# #ex2
# marks = int(input("enter your marks: "))
# if(marks >= 90):
#     grade = "A"
# elif(marks >= 80 and marks < 90):
#     grade = "B"
# elif(marks >= 70 and marks < 80):
#     grade = "c"
# else:
#     grade = "Fail"
    
# print("grade of the student",grade)

# #nesting
# age = 95
# if(age >= 18):
#     if(age >= 80): #nesting
#         print("cannot drive")
#     else:
#         print("you can drive")
        
        
# #ex1(cheak even or odd)
# num = float(input("enter a number : "))
# if(num % 2 == 0):
#     print("enen")
# else:
#     print("odd")

# #ex2(find the greatest of 3 numbers entered by the user)
# num1 = int(input("enter your first number : "))
# num2 = int(input("enter your second number : "))
# num3 = int(input("enter your third number : "))
# if(num1 > num2 and num2 > num3):
#     print(num1," is largest number.")
# elif(num2 > num3):    
#     print(num2,"is largest number .")
# else:
#     print(num3,"is largest number.")


# #ex3(cheak if a number is a multiple of 7 or not)
# num = int(input("enter number : "))
# if(num % 7 == 0):
#     print(num,"is multiple of 7")
# else:
#     print(num,"is not multiple of 7.")        
                
          

# a = """we can use single quote for string single
# we can also use double quotes"""
# print(a)
# name = "jecrc"
# a = list(name)
# print(a)

# \' = print the next character as a single quete
# \n = print a new line character
# \t = print a tab character 
# \r = print a carriuege return
# \s = print the next character as a doller,not as part of a variable 
# \\ = print the next character as a backslash , not an escape character


# # \'  = print single quote character
# print('It\'s Python')

# # \"  = print double quote character
# print("He said \"Hello\"")

# # \n  = new line
# print("Hello\nWorld")

# # \t  = tab space
# print("Hello\tWorld")

# # \r  = carriage return (cursor line ke start me aa jata hai)
# print("Hello\rWorld")

# # \\  = print backslash
# print("This is a backslash \\")

# # \b  = backspace (ek character delete karta hai)
# print("Helloo\b")

# # \f  = form feed (rarely used)
# print("Hello\fWorld")
# template = "{0:2f} {1:s} are word usd {2:d}$"    #{0:2f} means to format the first arguments as a floating point number with two decimal places
# ## {1:s} means to format the second arguments as a string 
# ##  {2:d}  means to format the third arguments as an exact integer
# print(type(template))
# print(template)
# template.format(82.12345, 'INR', 1)
