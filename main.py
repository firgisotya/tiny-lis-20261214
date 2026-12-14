import os
from bisect import bisect_left

entry, = os.scandir('/input')
out = []
for line in open(entry).read().splitlines()[2::2]:
    tails = []
    for item in map(int, line.split()):
        i = bisect_left(tails, item)
        if i == len(tails):
            tails.append(item)
        else:
            tails[i] = item
    out.append(str(len(tails)))
open('/output/' + entry.name[:-2] + 'out', 'w').write('\n'.join(out))
