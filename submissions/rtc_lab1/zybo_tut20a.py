# -*- coding: utf-8 -*-
"""
Created on Mon Mar  8 21:08:32 2021 

@author: Net
$list 153
$comment Access the buzzer
"""
import time
from regBlockEMU import RegBlock 

ip_dict = {'bridge': 0x43C00000, 'core': 0x83C10000}
profiler_addr = 0x200
ip = dict()

# create memory mappings for the 2 ip-cores
for i,key in enumerate(ip_dict):
    ip[key] = RegBlock(ip_dict[key],0x1000,'D:\\mem{:d}.bin'.format(i))
    
def profiler(n):
    return ip['bridge'].get_u32(profiler_addr+n)        

#===================================================
# TODO: Print out the buzzer frequency

buzzer_addr = 0x09
cnt = 0
buzzer_state = 0
buzzer_select = 1

profiler(0)

try:
    while True:
        buzzer_state = 1-buzzer_state
        buzzer_reg = (buzzer_state << 4) + buzzer_select

        ip['core'].set_u32(buzzer_addr,buzzer_reg)

        deltatime = profiler(0) / 100000

        if (cnt % 1000) == 0 and cnt > 0:
            frequency = 1000 / (2 * deltatime)

            print('Loop iteration time = {:.3f} ms'.format(deltatime))
            print('Buzzer frequency = {:.2f} Hz'.format(frequency))

        cnt += 1
        sleeptime = 0.001
        time.sleep(sleeptime)

except KeyboardInterrupt:
    ip['core'].set_u32(buzzer_addr, buzzer_select)
    print('\nBuzzer switched off.')
