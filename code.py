#!/bin/python3

import os
from heapq import heappush as happend, heappop as hpop

#
# Complete the 'minimumAverage' function below.
#
# The function is expected to return an INTEGER.
# The function accepts 2D_INTEGER_ARRAY customers as parameter.
#

def minimumAverage(customers):
    n = len(customers)
    customers = sorted(customers, reverse=True)
    clock, waited, pq = 0, 0, []
    while customers or pq:
        while customers and customers[-1][0] <= clock:
            arrive, dur = customers.pop()
            happend(pq, (dur, arrive))
        if pq:
            dur, arrive = hpop(pq)
            clock += dur
            waited += clock - arrive
        else:
            arrive, dur = customers.pop()
            happend(pq, (dur, arrive))
            clock = arrive
    return waited // n


if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')
    n = int(input().strip())
    customers = []
    for _ in range(n):
        customers.append(list(map(int, input().rstrip().split())))
    result = minimumAverage(customers)
    fptr.write(str(result) + '\n')
    fptr.close()
