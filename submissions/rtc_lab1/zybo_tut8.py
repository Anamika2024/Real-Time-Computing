# -*- coding: utf-8 -*-
"""
Created on Tue Mar  9 17:45:39 2021 

@author: Net
$list 70
$comment Demonstration of List operations append,pop, sorting
"""
import time

list1 = ['a','z',True,False]
list2 = [0,1,2,3.14159265]
print('Sum of 2 lists:',list1+list2)

list3 = [1,2,3]*3
print('\nList multiple:',list3)

list4 = []
for i in range(10):
    list4.append(i*i)
print('\nAppending values to empty list:',list4)    

element = list4.pop()
print('\nPop last element from list:',element,'Remaining List:',list4)    

list5 = ['toast','butter','honey']
list6 = sorted(list5)
list7 = sorted(list5,reverse = True)
print('\n',list5,list6,list7)

#==================================================================================
# TODO: Create a list and perform list operations

list8 = ['raw', 'well-done', 'medium']

# 1) Sorted list in ascending and descending order
print('\nOriginal list:', list8)
print('Ascending order:', sorted(list8))
print('Descending order:', sorted(list8, reverse=True))

# 2) Pop the first element and append 'burnt'
list8.pop(0)
list8.append('burnt')
print('\nModified list:', list8)

# 3) Sort the modified list again
print('Ascending order:', sorted(list8))
print('Descending order:', sorted(list8, reverse=True))

while True:
    time.sleep(1)
