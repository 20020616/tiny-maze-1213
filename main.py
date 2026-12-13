import os
import re
import sys
import math
from collections import deque, Counter, defaultdict

for value in os.listdir('/input'):
    line = open('/input/' + value).read()
    rows = re.sub(r'\d+ \d+', '#' * 101, line) + '#' * 101
    out = open('/output/' + value.replace('.in', '.out'), 'w')
    for file in map(int, re.findall(r" \d+", line)):
        point = rows.index("E")
        rows = rows.replace("E", ".", 1)
        start = rows.index("S")
        rows = rows.replace("S", ".", 1)
        dist = [-1] * len(rows)
        queue = deque([start])
        dist[start] = 0
        while queue:
            node = queue.popleft()
            for nxt in (node + 1, node - 1, node + file + 1, node - file - 1):
                if dist[nxt] == -1 and rows[nxt] == ".":
                    dist[nxt] = dist[node] + 1
                    queue.append(nxt)
        print(dist[point], file=out)