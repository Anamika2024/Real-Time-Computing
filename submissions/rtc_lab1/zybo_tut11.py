# -*- coding: utf-8 -*-
"""
Created on Mon Mar  8 21:08:32 2021

@author: Net
$list 100
$comment Dictionary introduction
"""
import time
import ast

price_dict = {'apples': 100, 'bananas':70,'oranges': 110}

print(type(price_dict),price_dict)

for key in price_dict:
    print('KEY=',key,'VALUE=',price_dict[key])
    
with open('dict.txt','w') as f:
    f.write(str(price_dict))
    
with open('dict.txt','r') as f:
    loaded_dict = ast.literal_eval(f.read())

print('loaded dictionary:',loaded_dict)

#==================================================================================================
# TODO 1: Reverse the keys and values

reversed_dict = {}

for key in price_dict:
    reversed_dict[price_dict[key]] = key

print('Reversed dictionary:', reversed_dict)

# TODO 2: Save the reversed dictionary to a text file

with open('reversed_dict.txt','w') as f:
    f.write(str(reversed_dict))

# TODO 3: Reload and print the reversed dictionary

with open('reversed_dict.txt','r') as f:
    loaded_reversed_dict = ast.literal_eval(f.read())

print('Loaded reversed dictionary:', loaded_reversed_dict)

while True:
    time.sleep(1)
