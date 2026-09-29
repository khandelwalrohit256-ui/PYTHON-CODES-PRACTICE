class student:
    name = "karan"
    def __init__(self):
        print("adding new student in database..")
    
s1 = student()  ###instance/object
print(s1.name)

s2 = student()
print(s2.name)


class car:
    colour = "blue"
    brand = "mercidies"
car1 = car()
print(car1.colour)
car2 = car()
print(car2.brand) 


class student:
    college_name = "JECRC college" ###class attributes
    name = "shree"
    #default constructors
    def __init__(self):
        pass
    #parameterized constructors
    def __init__(self, name , marks):   ###(name / marks /or any data in init braces is call attributes)
        self.name = name### object attributes   #obj attr > class attr
        self.marks = marks
        print("adding new student in database..") 
          
s1 = student("karan" , 74)
print(s1.name, s1.marks)
print(student.college_name)

s2 = student("arjun", 75)
print(s2.name, s2.marks)
print(s2.college_name)

    


######### METHODS

class student:
    college_name = "ABC college"   ##class attributes
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks
        
    def welcome(self):
        print("welcome student", self.name)
        
    def get_marks(self):
        return self.marks
    
s1 = student("karan", 67)
s1.name
print(s1.name)
s1.welcome()

print(s1.get_marks())


#############let"s practice
#creat students class that takes name & marks of 3 subjects as arguments in constructor.then creat a method to print the Average 
class students:
    def __init__(self, name ,marks):
        self.name = name
        self.marks = marks
        
    #other jo que me puchha nhi h fir bhi ham seekhenge
    @staticmethod
    def hello():   ### static method ka use krte time ham braces me self ka use nhi krte 
        print("hello")
            
    def get_avg(self):
        sum = 0
        for val in self.marks:
            sum += val
        print("hi", self.name, "your avg score is:", sum / 3)
        
        
s1 = students("tony srark", [99, 98, 97])
s1.get_avg() 
s1.hello()
   

##########ABSTRACTION
class car:
    def stop(self):
        self.acc = False
        self.brk = False
        self.clutch = False
        print("car is stop.", "you can go outside.")
        
    def start(self):
        self.clutch = True
        self.acc = True
        print("car started..")
        
car1 = car()
car1.start()         ####Encapsulation bhi important h
car1.stop()



## for practice( create account class with 2 attributes - balance & account no. Create methods for debit, credit & printing the balance)
class account:
    def __init__(self, bal, acc):
        self.balance = bal
        self.account_no = acc
        
    #debit method
    def debit(self, amount):
        self.balance -= amount
        print("rs", amount, "was debited")
        print("total balance =", self.get_balance())
        
    def credit(self, amount):
        self.balance += amount
        print("rs", amount, "was credited")
        print("total balance =", self.get_balance())
        
    def get_balance(self):
        return self.balance
    
    
acc1 = account(15000, 12345)

acc1.credit(5000)
print(acc1.balance)
acc1.debit(5000)
print(acc1.balance)

        
        
        



            
###lecture 9 

#del keyword
class student:
    def __init__(self, name):
        self.name = name
        
s1 = student("raj")
print(s1.name)
del s1       ####del keyword ka use kisi class me se kisi bhi cheej ko delete krne k liye hota h (yha s1 student ko delete krne k liye hua h )
print(s1.name)


##private(like) attributes & methods     ( mtlb ham in attributes / metods ko internaly  class k anadr use kr skte h but outside class use nhi kr skte h)

class account:
    def __init__(self, acc_no, acc_pass):
        self.acc_no = acc_no
        self. __acc_pass = acc_pass  ###("__") ye kisi attributes k peechhe use krne se wo attributes private ho jata h      
    def resetpass(self):  ### hmne is function ka use kiya kyoki ham pass ko directly "print(acc1.__acc_pass)" use se nhi print kra skte
        print(self.__acc_pass) ###ham ise sirf function k dwara hi print krwa skte h 
        
acc1 = account(12345, 98766) 
print(acc1.acc_no)
print(acc1.resetpass())  #resetpass sirf acces kr rha h pass ko , ye kuchh return nhi kr rha h so sath me none bhi print hoga 


###Ineheritance("single") ## isme ek class (child class) doosri class (parent class) ke properties aur methods ko acquire karti hai.
class car:  ## parant class
    @staticmethod 
    def start():
        print("car started.")
        
    @staticmethod
    def stop():
        print("car stopped..")
        
class toyotacar(car):  ## child class
    def __init__(self, name):
        self.name = name
        
car1 = toyotacar("fotuner")
car2 = toyotacar("prius")

print(car1.start())
print(car1.stop())


#### multi level inheritance
class car:
    @staticmethod
    def start():
        print("car started.")
        
    @staticmethod
    def stop():
        print("car stopped..")
        
class toyotacar(car):
    def __init__(self, brand):
        self.brand = brand
        

class fortuner(toyotacar):
    def __init__(self, type):
        self.type = type

car1 = fortuner("diesel")
car1.start()

######## multiple inheritance
class a:  ### class b ki parant class
    varA  = "welcome to class a"
class B(a):   ### a ki child class or c ki parant class
    varB = "welcome to class b "
class c(B):   ## a & b ki child class 
    varc = "welcome to class c "

c1 = c()
print(c1.varc)
print(c1.varB)
print(c1.varA)
    
    
##super method
class car:
    def __init__(self, type):
        self.type = type
    @staticmethod
    def start():
        print("car started.")
        
    @staticmethod
    def stop():
        print("car stopped..")
        
class toyotacar(car):
    def __init__(self, name, type):
       
        super().__init__(type)
        self.name = name
        super().start()
        
         
car1 = toyotacar("fotuner", "electric")


print(car1.type)





# ####class method
class person :
    name = "anonymous"
    
    @classmethod
    def changeName(cls, name):
        cls.name = name
p1 = person()
p1.changeName("rahul kumar")
print(p1.name)
print(person.name)        
    
    
#property method.

class student:
    def __init__(self, phy, chem, math):
        self.phy = phy
        self.chem = chem
        self.math = math
        
        
    @property
    def percentage(self):
        return str((self.phy + self.chem + self.math) / 3) + "%"
    
stu1 = student(98, 98, 98)
print(stu1.percentage)

stu1.phy = 87
print(stu1.percentage)   




## polymorphism  (use of dunder function)
class complex:
    def __init__(self, real , img):
        self.real = real
        self.img = img
        
    def shownumber(self):
        print(self.real,"i +", self.img,"j")
        
    def __add__(self, num2):
        newreal = self.real + num2.real
        newimg = self.img + num2.img
        return complex(newreal, newimg)
    
    def __sub__(self, num2):
        newreal = self.real - num2.real
        newimg = self.img - num2.img
        return complex(newreal, newimg)
    
num1 = complex(1, 3)
num1.shownumber()

num2 = complex(4, 6)
num2.shownumber()
num3 = num1 - num2
num3.shownumber()
##polymorphism is an object-oriented programming concept in which the same 
##method, function, or operator can perform different actions depending on the object or data type on which it is used.
    
  
  
  