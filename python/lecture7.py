# f = open("text.txt", "r")
# ##data = f.read() ##entire read
# ##print(data)
# line1 = f.readline()  ##read one line at a time 
# print(line1)
# line2 = f.readline()
# print(line2)
# f.close()


# f = open("text.txt", "w")  ##w ka use krne se hmara sara data jo us file me tha wo phle ud jaega or fir bad me nyi line add hogi
# f.write("i want to learn javascript tomorrow. 123")
# f.close()


# f = open("text.txt", "a")  ## iske andar apna data nhi udega usi data me or line jod skte h 
# f.write("\nafter that nodejs")
# f.close()

# with open("text.txt", "r") as f:
#     data = f.read()
#     print(data)

# with open("text.txt","w") as f:
#     data = f.write("java")
   
# with open("text.txt", "a") as f :
#     data = f.write("\n learn krunga")
    
    
# import os
# os.rename("appython.py", "lecture1.py") #ese hi ham os.remove bhi use kr skte h 


# ###let's practice

# # create a new file "practice.txt" using python. Add the following data in it :
# #     Hi everyone
# #     We are learning File I/OS
# #     Using Java.
# #     I like programming in java.
# # ANS
# with open("practice.txt", "w") as f:
#     f.write("Hi everyone\nWe are learning File I/OS\nUsing java.\nI like programming in java.")
# ##############
# with open("practice.txt", "r") as f:
#     data = f.read()

# new_data = data.replace("java", "python")
# print(new_data)
# with open("practice.txt", "w") as f:
#     f.write(new_data)
    
# ################
# word = "learning"
# with open("practice.txt", "r") as f:
#     data = f.read()
#     if(data.find(word) != -1):
#         print("found")
#     else:
#         print("not found")    

# #################
# def check_for_line():
#     word = "xlearning"
#     data = True
#     line_no = 1
#     with open("practice.txt", "r") as f:
#         while data:
#             data = f.readline()
#             if(word in data):
#                 print(line_no)
#                 return
#             line_no += 1
#     return -1        

##################

