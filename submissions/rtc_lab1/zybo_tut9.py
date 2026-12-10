# -*- coding: utf-8 -*-
"""
Created on Tue Mar  9 17:45:39 2021

@author: Net
$list 80
$comment  Nested lists demo
"""
import time,os

wdir = os.getcwd()
print('Current Working Directory:',wdir)

def list_scripts():
    file_list = []
    for file in os.listdir("."):
        size = os.path.getsize(file)
        file_list.append([file,size])
    
    for i,file in enumerate(file_list):
        print('{:4d}\t{}\t{} bytes'.format(i,file[0],file[1]))  
    return file_list

result = list_scripts()

sorted_result = sorted(list_scripts(),reverse = True) 
print('\n---------------------------------------')
print(result)
print('\n---------------------------------------')
print(sorted_result)
print('\n---------------------------------------')
    
#====================================================================================
# TODO 1: Create a list containing only file sizes

file_sizes = [file[1] for file in result]

# TODO 2: Sort the list in ascending order and print

sorted_sizes = sorted(file_sizes)
print('Sorted file sizes:', sorted_sizes)

# TODO 3: Compute and print the sum of all file sizes

total_size = sum(file_sizes)
print('Total file size:', total_size, 'bytes')

while True:
    time.sleep(1)

    
    