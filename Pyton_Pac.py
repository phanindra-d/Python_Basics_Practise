# _thala_for_a_reason = 7 #Snake_case 
# print("_thala_for_a_reason".isidentifier()), '''isidentifier() method works on identifier names, if you asign values we should use another method'''
# print(id(_thala_for_a_reason))
# sam = 7
# print(id(sam))
# print(type(sam))

# val = -23
# val = abs(val)


# print(chr(ord('A')+12))




# String Manipulation
# string = '##########Phan##ind@@ra@@'
# a = '12'
# print(string[8]) #a
# print(len(string)) #9
# print( 'Dharmavarapu '+ string[-9::1])#Dharmavarapu Phanindra
# print(string.swapcase())
# print(string.capitalize())#Cap only first charater
# print(string.title())#First character of each word, 'Hello World Again'
# print(string.find('a'))#left to right
# print(string.rindex('r'))#right to left
# print(string.rfind('a'))#right to left
# print(string.replace('P','p'))
# print(string.islower())
# print(a.isdigit())
# print(string.ljust(15,'@'))#{Phanindra@@@@@@}:Total len 15, towards the right, justuu comman sense
# print(string.rjust(20,'#'))#{###########Phanindra}:Total len 20, bounds in side the string len only towards the left side
# print(string.strip('@'))#string:'##########Phan##ind@@ra@@', o/p:##########Phan##ind@@ra and Removes all characters in chars from both the start and end of the string.
# It does not remove characters in the middle of the string.
# print(string.strip('#'))#string = '##########Phan##ind@@ra@@', o/p:Phan##ind@@ra@@
# print(string.rstrip('#'))#Removes from the ride side start 
# print(string.lstrip('#'))#Removes leading chars from left side
# print(string.center(30,'!'))#string = '##########Phan##ind@@ra@@'
#Original length: 27, Target width: 35, Total padding needed: 35 - 27 = 8, So: 4 spaces on the left, 4 on the right, Python pads extra on the right



# string1 = 'Kiju NO 8 is the fav series in the anime write now'
# print(string1.split())#o/p:['Kiju', 'NO', '8', 'is', 'the', 'fav', 'series', 'in', 'the', 'anime', 'write', 'now']
# string2 = 'Kiju # NO, 8, is the fav series in the, anime write now'
# print(string2.split('#'))#['Kiju', ' NO', ' 8', ' is the fav series in the', ' anime write now'], splits if sep is matched then return full list 
# string3 = '''Vizag is destinaion\n Travelling is main goal\n Long Drive $ nature\t '''
# print(string3)#Return Strings
# print(string3.splitlines())#Returns list with of group of strings
# string4 = 'Phanindra'
# print('***'.join(string4))#P***h***a***n***i***n***d***r***a
# print('@'.join(string4))#P@h@a@n@i@n@d@r@a


# li = ['Phanindra', 'Dharmavarapu','CSE Graduate']
# print('_'.join(li))#Phanindra_Dharmavarapu_CSE Graduate
#F string Examples 
# num = 34
# print(f'By using fstring {num:.2f}')


#LIST opeartions:
lis = ['Phanindra','Kiju',[2,3,4,6,7]]
# print(lis[::-3])#[[2, 3, 4, 6, 7]]
# l1 = [1,23,2]
# l2 = [2,67,8,2]
# lis[:3] =l1 + l2#[1, 23, 2, 2, 67, 8, 2]
# print(lis)#['Phanindra', 'Kiju', [2, 3, 4, 6, 7], 1, 23, 2]

# lis = lis[0:2] + [55,66,67] + lis[2:3]#['Phanindra', 'Kiju', 55, 66, 67, [2, 3, 4, 6, 7]]
# print(lis)

# lis += ['Varma']
# print(lis)#['Phanindra', 'Kiju', [2, 3, 4, 6, 7], 'Varma']
# for char in lis[0]:
    # print(f'{char}\n')

#ADDING ELEMENTS BY USING METHODS
# 1.APPEND
# try:
#     lis.append(23,'phani') #list.append() takes exactly one argument (2 given), even the arguemnts are primitive or collection datatypes
# except Exception as error:
#     print(error)       

# try:
#     lis.append(['pandu','wsa'])
#     #IF U CONCAT ITEMS with  COLLECTION DATA IT WILL  ADDED NORMALLY in list BUT IF USE APPEND WITH PASSING ONE ARGUMENT THEN ADDED AS NESTED COLLECTION DATA
#     # lis += ('samu',12)#['Phanindra', 'Kiju', [2, 3, 4, 6, 7], ['pandu', 'wsa'], 'samu', 12]
#     print(lis)#['Phanindra', 'Kiju', [2, 3, 4, 6, 7], ['pandu', 'wsa']]
#     #['Phanindra', 'Kiju', [2, 3, 4, 6, 7], ('pandu', 'wsa')]
#     #['Phanindra', 'Kiju', [2, 3, 4, 6, 7], {'wsa', 'pandu'}]
# except Exception as error:
#     print(error)         


#2.EXTEND 
# try:
#     lis.extend(['Kiju','sam'])
#     print(lis)#['Phanindra', 'Kiju', [2, 3, 4, 6, 7], 'Kiju', 'sam']
# except Exception as e:
#     print(e)    
     
#INSERT(INDEX, VALUE)
# 
# l1 = lis     
# print(f'{id(l1)} and {id(lis)}')

#INDEXING AND SLICING CAN BE DONE IN TUPLE AND LIST NOT ON SET
# tup = (1994,2,22)
# print(tup[2])

# print(lis*3)#['Phanindra', 'Kiju', [2, 3, 4, 6, 7], 'Phanindra', 'Kiju', [2, 3, 4, 6, 7], 'Phanindra', 'Kiju', [2, 3, 4, 6, 7]]
# print(lis*True)#['Phanindra', 'Kiju', [2, 3, 4, 6, 7]]