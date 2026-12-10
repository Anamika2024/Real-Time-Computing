# -*- coding: utf-8 -*-
"""
Created on Mon Mar  8 21:08:32 2021

@author: Net
$list 160
$comment Access sliders and pmod - write similar function for buttons
"""
import time
from regBlockEMU import RegBlock

#--- information from the Vivado hardware platform--------
ip_dict = {'bridge': 0x43C00000, 'core': 0x83C10000}
profiler_addr = 0x200
sliders_addr = 0x0
buttons_addr = 0x0

ip = dict()

# create memory mappings for the 2 ip-cores
for i,key in enumerate(ip_dict):
    ip[key] = RegBlock(ip_dict[key],0x1000,'D:\\mem{:d}.bin'.format(i))
    
def profiler(n):
    return ip['bridge'].get_u32(profiler_addr+n)        

def get_sliders():
    value = ip['core'].get_u32(sliders_addr)
    value >>= 4
    value &= 0xF
    return value

def set_pmod(val):
    ip['core'].set_u32(pmod_addr,val)
    
#=============================================================================================
# TODO: Access the buttons and print the button state

def get_buttons():
    value = ip['core'].get_u32(buttons_addr)
    value &= 0xF
    return value

pmod_addr = 0x0F
cnt = 0

while True:
    profiler(0)                 # dummy read from profiler register

    sliders = get_sliders()
    buttons = get_buttons()

    set_pmod(sliders)

    deltatime = profiler(0)     # time difference since dummy read

    if (cnt % 10) == 0:
        print('sliders = {:X} | buttons = {:X}\r'.format(
            sliders, buttons), end='', flush=True)

    cnt += 1
    time.sleep(0.1)
