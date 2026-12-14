import os
import sys
from bisect import bisect_left

entry, = os.scandir('/input')
sys.stdout = open('/output/' + entry.name[:-2] + 'out', 'w')
for line in open(entry).read().splitlines()[2::2]:
    tails = []
    for item in map(int, line.split()):
        i = bisect_left(tails, item)
        tails[i:i + 1] = item,
    print(len(tails))
