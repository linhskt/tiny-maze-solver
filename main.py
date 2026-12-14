import os
import re
import sys
from collections import deque
for row in os.listdir('/input'):
    sys.stdout = open('/output/' + row[:-2] + 'out', 'w')
    for row in re.findall(r"\n\D+", open('/input/' + row).read()):
        size = row.find('\n', 1)
        start = row.find('E')
        dist = [-(row > '-') for row in row] + [0] * size
        dist[start] = 0
        queue = deque([start])
        while queue:
            node = queue.popleft()
            for nxt in [node + 1, node - 1, node - size, node + size]:
                if dist[nxt] == -1:
                    dist[nxt] = dist[node] + 1
                    queue.append(nxt)
        print(dist[row.find('S')])