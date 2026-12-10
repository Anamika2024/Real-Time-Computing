# -*- coding: utf-8 -*-
"""
Created on Mon Mar  8 21:08:32 2021

@author: Net
$list 170
$comment read button state and output on leds and console
"""
import time
from regBlockEMU import RegBlock

ip_dict = {'bridge': 0x43C00000, 'core': 0x83C10000}
profiler_addr = 0x200
sliders_addr = 0x0
buttons_addr = 0x0
leds_addr = 0x01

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
    
def set_leds(val):
    ip['core'].set_u32(leds_addr,val & 0xF)
    
def get_buttons():
    value = ip['core'].get_u32(buttons_addr)
    value &= 0xF
    return value
    
#=========================================================================================
# TODO: Read button state and output values on console and LEDs

pmod_addr = 0x0F
cnt = 0

while True:
    profiler(0)                 # dummy read from profiler register

    buttons = get_buttons()
    set_pmod(buttons)
    set_leds(buttons)

    deltatime = profiler(0)

    if (cnt % 10) == 0:
        print('buttons = {:X}\r'.format(buttons),
              end='', flush=True)

    cnt += 1
    time.sleep(0.1)
