# -*- coding: utf-8 -*-
"""
Created on Tue Mar  9 17:45:39 2021

@author: Net
$list 90
$comment  Search for the $comment string
"""
import time,os
import shutil

wdir = os.getcwd()
print('Current Working Directory:',wdir)

def list_scripts():
    file_list = []
    for file in os.listdir("."):
        if file.endswith(".py"):
            file_list.append(file)
    
    for i,file in enumerate(file_list):
        print('{:4d}\t{}'.format(i,file))
    return file_list

file_list = list_scripts()

# Check whether the string '$comment' is included in a file
print('\nPython scripts with comment string:-----------------')
c_list = []

for file in file_list:
    with open(file,'r') as f:
        found = False
        for line in f:
            if '$comment' in line:
                found = True
                position = line.find('$comment')
                comment = line[position+8:].strip()
                break  # TODO: Stop after the first occurrence
        if found:
            c_list.append([file,comment])

for item in c_list:
    print(item[0],item[1])

print('\nPython scripts with list index:-----------------')

# Check whether the string '$list' is included in a file
l_list = []

for file in file_list:
    with open(file,'r') as f:
        cfound = False
        lfound = False
        comment = ''

        for line in f:
            if not cfound:
                if '$comment' in line:
                    cfound = True
                    position = line.find('$comment')
                    comment = line[position+8:].strip()

            if not lfound:
                if '$list' in line:
                    lfound = True
                    position = line.find('$list')
                    index = line[position+5:].strip()
                    index = int(index)

            # Stop searching once both strings are found
            if cfound and lfound:
                break

        if lfound:
            l_list.append([file,index,comment])

l_list = sorted(l_list, key=lambda x: x[1])

for item in l_list:
    print('{}\t{}\t{}'.format(item[0],item[1],item[2]))

if True:
    os.makedirs('tuts', exist_ok=True)

    for i,item in enumerate(l_list):
        destination = os.path.join('tuts', 'zybo_tut{:d}.py'.format(i))
        print('Copying', item[0], 'to', destination)
        shutil.copyfile(item[0], destination)

#===========================================================================
# TODO COMPLETED:
# Only the first occurrence of $comment is found.

while True:
    time.sleep(1)

    
    