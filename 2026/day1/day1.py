#!/usr/bin/env python

from collections import defaultdict
import heapq

TEST=0
DAY=1

# set to 1 for min heap, and -1 for max heap
MIN_MAX = -1

if TEST:
	input_file_name=f'day{DAY}_test.in'
else:
	input_file_name=f"day{DAY}.in"

with open(input_file_name, "r") as input_file:
	lines = input_file.readlines()

counts = defaultdict(int)

for line in lines:
	counts[int(line)] += 1

heap = [ (MIN_MAX * count, item) for item, count in counts.items() ]
heapq.heapify(heap)

product 1 * heapq.heappop(heap)[1]
heapq.heapify(heap)
product *= heapq.heappop(heap)[1]
heapq.heapify(heap)
product *= heapq.heappop(heap)[1]
               
print(f'{product=}')



