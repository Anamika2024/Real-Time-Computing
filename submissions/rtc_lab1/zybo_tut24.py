# -*- coding: utf-8 -*-
"""
Created on Tue Jan 6 11:20:54 2026

@author: Net
$list 200
$comment simple loop to determine wall time and cpu time

"""

import time

cpu_start = time.process_time()
wall_start = time.perf_counter()

for i in range(10_000_000):
    pass

cpu_end = time.process_time()
wall_end = time.perf_counter()

print("Loop finished")

cpu_time = cpu_end - cpu_start
wall_time = wall_end - wall_start

print("CPU time:", cpu_time, "s")
print("Wall time:", wall_time, "s")
print("Waiting / preemption:", wall_time - cpu_time, "s")
