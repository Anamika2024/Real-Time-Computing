# -*- coding: utf-8 -*-
"""
Created on Mon Mar  8 21:08:32 2021 

@author: Net
$list 130
$comment RegBlock example with dma bridge - reading profiler time stamps
"""
import time

from regBlockEMU import RegBlock 

ip_dict = {'bridge': 0x43C00000, 'core': 0x83C10000}

ip = dict()

for i,key in enumerate(ip_dict):
    ip[key] = RegBlock(ip_dict[key],0x1000,'D:\\mem{:d}.bin'.format(i))
    
print(ip)     

ip['bridge'].set_u32(0x1,0x12345678)

# get profiler register value, timetick in multiples of clk cycles = 10ns
reg_addr = 0x200

timestamps = []

for i in range(10):
    timestamps.append(ip['bridge'].get_u32(reg_addr))
    time.sleep(0.1)

print(timestamps)

# convert timestamps to ms
# timestamp is given in 10ns steps
print('List of timestamps from profiler register 0x200 in IP-core "dma_axi_bridge":')

for item in timestamps:
    print('{} ms'.format(item/100000))

#=============================================================================================
# TODO: Determine minimum, maximum and average delta times in microseconds

delta = []

for i in range(len(timestamps)-1):
    ticks = (timestamps[i+1] - timestamps[i]) % (2**32)
    delta.append(ticks / 100)

min_delta = min(delta)
max_delta = max(delta)
avg_delta = sum(delta) / len(delta)

print('\nDelta times (us):', delta)

print('Minimum delta time: {:.2f} us'.format(min_delta))
print('Maximum delta time: {:.2f} us'.format(max_delta))
print('Average delta time: {:.2f} us'.format(avg_delta))

while True:
    time.sleep(1)
