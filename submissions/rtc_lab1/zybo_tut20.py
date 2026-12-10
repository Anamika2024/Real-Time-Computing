# -*- coding: utf-8 -*-
"""
Created on Mon Mar  8 21:08:32 2021 

@author: Net
$list 150
$comment Determine min/max/average times to access pmod pins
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
# TODO: Determine min, max and average times for 1000 PMOD write operations

pmod_addr = 0x0F
cnt = 0
delta = []

while True:
    profiler(0)                       # dummy read
    ip['core'].set_u32(pmod_addr, cnt & 0xFF)
    deltatime = profiler(0)           # elapsed clock ticks

    delta.append(deltatime / 100)     # convert to microseconds

    cnt += 1

    if (cnt % 1000) == 0:
        min_time = min(delta)
        max_time = max(delta)
        avg_time = sum(delta) / len(delta)

        print('\nResults for 1000 PMOD write operations:')
        print('Minimum time: {:.2f} us'.format(min_time))
        print('Maximum time: {:.2f} us'.format(max_time))
        print('Average time: {:.2f} us'.format(avg_time))

        delta.clear()

    time.sleep(0.001)
