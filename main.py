import os
import re
name,= os.listdir('/input')
for maze in re.split('\d+ .*', open('/input/' + name).read())[1:]:
    width = maze.find('\n', 1)
    maze += '#' * width
    start = maze.find('S')
    dist = [-1] * len(maze)
    dist[start] = 0
    queue = [start]
    for node in queue:
        for nxt in node + width, node - width, node + 1, node - 1:
            if maze[nxt] > '#' and dist[nxt] == -1:
                dist[nxt] = dist[node] + 1
                queue.append(nxt)
    print(dist[maze.find('E')], file = open('/output/' + name[:-2] + 'out', 'a'))