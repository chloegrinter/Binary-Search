
#Binary List
import sys
list1 = [1,2,3,4,5,6,7,8,9]
target = input('Input a number to search ')
searchtarget=(len(list1))//2   #Selecting The Middle Value
left = 0
right = len(list1)-1
for i in range(len(list1)):
    if int(list1[searchtarget]) == int(target):
        print('Target Found')
        sys.exit()
    elif int(list1[searchtarget]) > int(target):
        right = int(searchtarget) - 1
        searchtarget = (left+right)//2
    elif int(list1[searchtarget]) < int(target):
        left = searchtarget+1
        searchtarget = (left+right)//2

print('Item Not Found')