# #####dictionary

# info = {
#     "ram" : "siyaram",
#     "radhe" : "shreeradhe",
#     "subject" : ["python", 56.98, 98357],
#     "topics" : ("divh", 66, 78),
#     "bhole" : 56.09,
#     78.657 : 79
# }
# print(info)
# print(info["radhe"])
# info["ram"] = "dashrath"
# info["surname"] = "789048"

# print(info)

#### nested dictionary

# knoledge = {
#     "name" : "rajkumar ghiya",
#     "subjects" : {
#         "phy" : 97,
#         "chem" : 98,
#         "math" : 95,
#         "hindi" : 78
#     },
#     "teacher" : "shreeradhe"
# }
# print(knoledge)
# print(knoledge.keys()) ###returns all keys 
# print(len(knoledge))
# print(knoledge.values())   ##returns all values
# print(knoledge.items())     ##returns all (key,val) pairs as tuple 
# print(knoledge.get("name"))  ##returns the key according to value 
# knoledge.update({"school" : "BHANA SR SRC SCHOOL MACHARI"})  
# print(knoledge)


# horse = {}   ##empty dictionary
# print(horse)



### sets  ( sets are mutable but elements are immutable)
# collections = {1, 2, 2, 2, 3 , 4, 6 ,"shreeradhe"}    #repeated elements stored only once so set print (2) only one time 
# print("collection")
# print(type(collections))
# print(len(collections))      ##total number of items


# collections = set()              #empty set syntax
# print(collections)
# print(type(collections))

# collections.add(56)
# collections.add(57)
# collections.add("rajkumar ghiya ") # adds an elements 
# collections.add((90, 91, 95))
# collections.remove(2)

# collections.clear()
# print(collections.pop())#### print elements rendom 
# print(collections.pop())
# set2 = { 4, 5 ,6, 7, 8 , 9}
# print(collections.union(set2))       #combines both set values & return new

# print(collections)


# set1 = {1, 2 ,3 ,4}
# set2 = {3, 4, 5, 6, 7 ,8}
# print(set1.intersection(set2))

#####test que 1st = store the following word meanings in a python dictionary

# dictionary = {
#     "cat" : "a small animal",
#     "table" : ["a piece of furniture." , "List of facts & figures"]
# }
# print(dictionary)

##### 2nd = you are given a list of subjects for students .Assume one classroom is required for 1 subject. How many classroom are needed by all students.
#####"python", "java", "c++", "python", "javascript", "java", "python", "java", "c++", "c"

# subject = {"python", "java", "c++", "python", "javascript", "java", "python", "java", "c++", "c"}
# print(subject)
# print(len(subject))

######3rd = WAP to enter marks of 3 subjects from the user and store them in a dictionary. 
# Start with an empty dictionary &add one by one . Use subject name as keys & marks as values .

# marks = {}
# X = float(input("enter phy: "))
# Y = float(input("enter chem : "))
# Z = float(input("enter math : "))
# marks.update({"phy" : X})
# marks.update({"chem" : Y})
# marks.update({"math" : Z})
# print(marks)


#####4th = Figure out a way to store 9 & 9.0 as separate values in the set. (you can take help of built- in data types)

# values = {("float",9.0),("int",9)}
# print(values)

