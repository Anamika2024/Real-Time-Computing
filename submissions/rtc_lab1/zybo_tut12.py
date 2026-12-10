# -*- coding: utf-8 -*-
"""
Created on Mon Mar  8 21:08:32 2021

@author: Net
$list 110
$comment Dictionary conversion into list
"""
import time,os

price_dict = {'bananas':70,'oranges':110,'apples':100}

price_list = list(price_dict)
print(type(price_list),price_list)

price_items = price_dict.items()
print(type(price_items),price_items)

sorted_price_items = sorted(price_items)
print(type(sorted_price_items),sorted_price_items)
print(type(sorted_price_items[0]),sorted_price_items[0])

for item in sorted_price_items:
    fruit, price = item
    print(fruit,price)

sorted_price_items = sorted(price_items,key=lambda x: x[1])
print(type(sorted_price_items),sorted_price_items)

for item in sorted_price_items:
    fruit, price = item
    print(fruit,price)

#==========================================================
# TODO 1: Count Python, VHDL and text files

py_count = 0
vhd_count = 0
txt_count = 0

for file in os.listdir("."):
    if os.path.isfile(file):
        if file.endswith(".py"):
            py_count += 1
        elif file.endswith(".vhd"):
            vhd_count += 1
        elif file.endswith(".txt"):
            txt_count += 1

# TODO 2: Create a dictionary

file_dict = {
    '.py': py_count,
    '.vhd': vhd_count,
    '.txt': txt_count
}

print('\nFile dictionary:', file_dict)

# TODO 3: Convert to a list and sort in descending order

file_list = list(file_dict.items())

sorted_file_list = sorted(file_list,
                          key=lambda x: x[1],
                          reverse=True)

print('Sorted file list:', sorted_file_list)

while True:
    time.sleep(1)
