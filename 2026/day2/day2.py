#!/usr/bin/env python

from collections import defaultdict
from enum import Enum

class Stations(Enum):
	R = 0
	O = 1
	Y = 2
	G = 3
	B = 4
	V = 5

TEST=0
DAY=2
PART2=1


if TEST:
	input_file_name=f'day{DAY}_test.in'
else:
	input_file_name=f"day{DAY}.in"

with open(input_file_name, "r") as input_file:
	program = input_file.readline().strip()

if PART2:
	stations = defaultdict(int)

	for station in program:
		stations[station] += 1

	program = ""
	for station in ['r', 'v', 'b', 'g', 'y', 'o']:
		program += station * stations[station]

skip = [ 
  [6, 1, 2, 3, 4, 5],
  [5, 6, 1, 2, 3, 4],
  [4, 5, 6, 1, 2, 3],
  [3, 4, 5, 6, 1, 2],
  [2, 3, 4, 5, 6, 1],
  [1, 2, 3, 4, 5, 6]
]

current_station = 0
distance_traveled = 0

for station in program:
	next_station = Stations[station.upper()].value
	distance_traveled += skip[current_station][next_station]
	current_station = next_station

print(f'{distance_traveled}')
