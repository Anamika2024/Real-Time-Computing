# -*- coding: utf-8 -*-
"""
Created on Thu Mar 11 23:20:19 2021

@author: Net
$list 180
$comment matplotlib demo - display image - X11 output on ZYBO
"""

import os
import time
import matplotlib

if os.name == 'posix':
    matplotlib.use('TkAgg')

import matplotlib.pyplot as plt
from matplotlib import image
from regBlockEMU import RegBlock

# FPGA register configuration
ip_dict = {'bridge': 0x43C00000, 'core': 0x83C10000}
buttons_addr = 0x00

ip = dict()

for i,key in enumerate(ip_dict):
    ip[key] = RegBlock(ip_dict[key],0x1000,'D:\\mem{:d}.bin'.format(i))

# Load image as pixel array
img = image.imread('python_logo.png')

print(img.dtype)
print(img.shape)

#=======================================================================
# TODO: Plot the image when a ZYBO button is pressed

def get_buttons():
    value = ip['core'].get_u32(buttons_addr)
    return value & 0xF

def plot_image():
    plt.figure()
    plt.imshow(img)
    plt.title('Python Logo')
    plt.show()

print('Press any button on the ZYBO to display the image.')

previous_buttons = 0

while True:
    buttons = get_buttons()

    if buttons != 0 and previous_buttons == 0:
        plot_image()

    previous_buttons = buttons

    time.sleep(0.1)
