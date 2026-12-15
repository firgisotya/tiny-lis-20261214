import os, bisect
name, = os.listdir('/input')
for line in list(open('/input/' + name))[2::2]:
    rows = []
    for value in [int(token) for token in line.split()]:
        start = bisect.bisect(rows, value - 1)
        rows[start:start + 1] = value,
    print(len(rows), file=open('/output/' + name[:-2] + 'out', 'a'))
