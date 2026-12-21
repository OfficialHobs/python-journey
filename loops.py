# While loop--------------------------------------------------------------------------------------------
# We use the reserved word while to make a while loop.
# It is used to execute a block of statements repeatedly until a given
# condition is satisfied.
# When the condition becomes false, the lines of code after the loop will be
# continued to be executed.

# While loop
# syntax
# while condition:
# code goes herehile Loop
# a = 0
# while a < 5: #while a is less than 5
#     print(a) # print a
#     a = a+1 # next, add a+1 then store it in a
# # print 0 1 2 3 4
#  ----when a = 5, a(5) is not greater than 5 therefore the loop ends

# If we are interested to run block of code once the condition is no longer true,
# we can use else.
# a = 0
# while a < 5:
#     print(a)
#     a = a+1
# else:
#     print('loop ended')
#     print(a) # 5
# -----------------------------------------------------------------------------------------------------------
# Break and Continue
# Break: We use break when we like to get out of or stop the loop.

# digit = 0
# while digit < 4:
#     print(digit)
#     digit = digit + 1
#     if digit == 4:
#         break
#     #  0 1 2 3

# please it is not the same with else: rather, they work together
# E.g
# count = 0
# while count < 3:
#     password = input('Enter your password:')
#     count = count + 1 # look at the indentation, the count is still under the while loop just like the 'if'
#     if password == 'pass123': # quick check
#         print('login successful')
#         break # if true, stop loop
# else:
#     print('locked! too many attempt')

# continue
# With the continue statement we can skip the current iteration,
# and continue with the next:

# count = 0
# while count < 5: # while  count  is less than 5,
#     if count == 3: #check -- if we have 3 as count,
#         count += 1 # increment  ---count = 4
#         continue# and continue ----- i noticed is that of i comment out this line, it still gives same result
#     print(count) # 0 1 2 4
#     count = count + 1      #    =5 from here loop ends bcus this count here adds 1 after
#                             # it has been incremented to 4 due to count ==3 being true!
#     #  final output = 0 1 2 4
# ------------------------------------------------------------------------------------
# # my own test loop
# # have a list of fruit and ask user to enter one of them, else keep trying
# count = 1
# fruits = ['orange', 'apple', 'mango', 'banana']
# while count > 0:
#     user_input = input('enter a valid fruit:').lower().strip()
#     if user_input in fruits:
#         print('success!')
#         break
#     # count += 1
# --------------------------------------------------------------------------------------

# FOR loop
#  Loop is used for iterating over a sequence
# (that is either a list, a tuple, a dictionary, a set, or a string).

# we say
# num = [1, 2, 3, 4]
# for number in num:
#     print('hello')  # hello x4
# # string loop
# word  = 'redis'
# for letter in word:
#     print(letter) # r  e  d  i  s
# for i in range(len(word)): # for each num in range 5 == 0-4, ....i = 0-4
#     print(word[i]) # print each index i (word)
#     # r  e  d  i  s

# -Using For loop on tuple
# numbers = (0, 1, 2, 3, 4, 5)
# for number in numbers:
#     print(numbers)

# # for loop for dictionary
# person = {
#     "first_name" : "Uchiha",
#     "last_name" : "Sasuke",
#     "age" : "22",
#     "country" : "Japan",
#     "is_alive" : True,
#     "skills" : ["katana", "karate","jujutsu"],
#     "address" : {
#         "street" : "konoha",
#         "village" : "leaf"
#     }
# }
# for id in person:
#     print(id) # print the name of the list.
# for id, value in person.items(): # using .item create like a temporary object to store both
#                                 # id and value
#     print(id,value)   # prints id and value  

# # using for loop for a set
# fruits = {'mango', 'cherry', 'orange', 'apple'}
# for fruit in fruits:
#     print(fruit)

# # Break and Continue - Part 2
# number = (1,2,3,4,5)
# for num in number:
#     print(num)
#     if num == 3:
#         break

# # Continue: We use continue when we want to skip some of the steps in 
# # the iteration of the loop.
# numbers = (0,1,2,3,4,5)
# for number in numbers:
#     print(number)
#     if number == 3:
#         continue
#     if number != 5:
#         print('Next number should be ', number + 1)
# else: 
#     print("loop's end") # for short hand conditions need both if and else statements
# print('outside the loop')

# OR we say 
# the only diffence here is that the if else statement is written differently
# numbers = (0,1,2,3,4,5)
# for number in numbers:
#     print(number)
#     if number == 3:
#         continue
#     # the below code is saying print this if number is not 5 else print this. 
#     # it is called short hand condition 
#     print('Next number should be ', number + 1) if number != 5 else print("loop's end") # for short hand conditions need both if and else statements
# print('outside the loop')

# # short hand example
## id = 2
## print('i am a boy') if id ==1 else print("i am a girl")


# The Range Function
# The range() function is used to return a list of numbers. 
# The range(start, end, step) takes three parameters: starting, ending and increment. 
# By default it starts from 0 and the increment is 1. 
# The range sequence needs at least 1 argument (end).

# items = list(range(1,5))
# print(items) #[1, 2, 3, 4]

# item2 = list(range(5)) #[0, 1, 2, 3, 4]
# item3 = list(range(1,8,2)) #[1, 3, 5, 7] skips by 2
# print(item2)
# print(item3)
# item4 = list(range(11,0,-2)) #reverse order
# print(item4) #[11, 9, 7, 5, 3, 1]
# item5 = set(range(11,0,-2)) #[-1, -3, -5, -7, -9]
# print(item5)
# item6 = list(range(-1,-11,-2)) #[-1, -3, -5, -7, -9]
# print(item6)

# for num in range(10):
#     print(num) #0-9
# for number in range(1,5):
#--------------------------------------------------------------

# Nested For Loop
# biography = {
#     'full_name' : 'john doe',
#     'age' : 24,
#     'ids' : {
#         'bvn' : 234567876543,
#         'nin' : 987654456787
#     },
#     'nickname' : 'jd'
# }
# for keys in biography:
#     print(keys)
#     if keys == 'ids':
#         for ids in biography['ids']:
#             print(ids)

# for else
# If we want to execute some message when the loop ends, we use else.
for n in range(4):
    print(n)
else:
    print('11111') # just print something


#pass
# In python when statement is required 
# (after semicolon), but we don't like to execute any code there, 
# we can write the word pass to avoid errors.

# we can just use this as a placeholder 
# for some conditions we want to run later in the future
for n in range(2,10): #rnage 2-10 = 2-9
    pass