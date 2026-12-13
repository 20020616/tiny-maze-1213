import math
import os
import re
import sys
from collections import Counter, defaultdict, deque
for value in os.listdir('/input'):
    line = open('/input/' + value).read()
    out = open('/output/' + value[:-2] + 'out', 'w')
    rows = list(re.sub(r'\d+ \d+', '#' * 101, line + '#' * 101))
    for file in map(int, re.findall(r' \d+', line)):
        point = rows.index("E")
        rows[point] = "."
        start = rows.index("S")
        rows[start] = "."
        dist = [-1] * len(rows)
        dist[start] = 0
        queue = deque([start])
        while queue:
            node = queue.popleft()
            for nxt in node + 1, node - 1, node - file - 1, node + file + 1:
                if rows[nxt] == "." and dist[nxt] == -1:
                    dist[nxt] = dist[node] + 1
                    queue.append(nxt)
        print(dist[point], file=out)