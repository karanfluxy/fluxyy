import sys
from collections import deque

def main():
    input_data = sys.stdin.read().split()
    if not input_data: return
    n, m = int(input_data[0]), int(input_data[1])
    grid = input_data[2:2+n]

    start = (-1, -1)
    for i in range(n):
        for j in range(m):
            if grid[i][j] == 'S': start = (i, j)

    vis = [[0] * m for _ in range(n)]
    dist = [[-1] * m for _ in range(n)]
    parent = [[(-1, -1)] * m for _ in range(n)]
    q = deque([start])
    vis[start[0]][start[1]] = 1
    dist[start[0]][start[1]] = 0

    dr, dc = [-1, 0, 1, 0], [0, 1, 0, -1]
    emergency = (-1, -1)

    while q:
        r, c = q.popleft()
        if grid[r][c] == 'E':
            emergency = (r, c)
            break
        for k in range(4):
            nr, nc = r + dr[k], c + dc[k]
            if 0 <= nr < n and 0 <= nc < m:
                if not vis[nr][nc] and grid[nr][nc] in ('C', 'E'):
                    vis[nr][nc] = 1
                    dist[nr][nc] = dist[r][c] + 1
                    parent[nr][nc] = (r, c)
                    q.append((nr, nc))

    if emergency == (-1, -1):
        print("No reachable emergency room found.")
        return

    path, cur = [], emergency
    while cur != start:
        path.append(cur)
        cur = parent[cur[0]][cur[1]]
    path.append(start)
    path.reverse()

    print(f"Nearest available emergency room: {emergency}")
    print(f"Minimum number of movements: {dist[emergency[0]][emergency[1]]}")
    print(f"Route: {' -> '.join([f'({r}, {c})' for r, c in path])}")

if __name__ == "__main__": main()
