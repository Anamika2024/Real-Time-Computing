# -*- coding: utf-8 -*-
"""
Created on Mon Mar  8 21:08:32 2021

@author: Net
$list 140
$comment Determine runtime jitter of for-loop with profiler register
"""
import time
from regBlockEMU import RegBlock  

ip_dict = {'bridge': 0x43C00000, 'core': 0x83C10000}
profiler_addr = 0x200
ip = dict()

for i,key in enumerate(ip_dict):
    ip[key] = RegBlock(ip_dict[key],0x1000,'D:\\mem{:d}.bin'.format(i))
    
def profiler(n):
    return ip['bridge'].get_u32(profiler_addr+n)        

# get profiler register value, timetick in multiples of clk cycles = 10ns
timestamp = []

for i in range(10):
    timestamp.append(profiler(0))
    time.sleep(0.1)

print(timestamp)

#===================================================
# TODO 1: Determine the runtime jitter of the for-loop

delta = []

for i in range(len(timestamp)-1):
    ticks = (timestamp[i+1] - timestamp[i]) % (2**32)
    delta.append(ticks / 100)

min_delta = min(delta)
max_delta = max(delta)
avg_delta = sum(delta) / len(delta)

jitter = max_delta - min_delta

print('Delta times (us):', delta)
print('Minimum time: {:.2f} us'.format(min_delta))
print('Maximum time: {:.2f} us'.format(max_delta))
print('Average time: {:.2f} us'.format(avg_delta))
print('Runtime jitter: {:.2f} us'.format(jitter))

#===================================================

cnt = 0

while True:
    ip['core'].set_u32(0x5,cnt)
    cnt += 1

    time.sleep(0.001)
