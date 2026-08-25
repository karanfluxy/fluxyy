import sys
import heapq

def get_cost(ch):
    if ch == 'R': return 1
    if ch == 'M': return 3
    if ch == 'T': return 5
    if ch == 'G': return 1
    return 0

def main():
    input_data = sys.stdin.read().split()
    if not input_data: return
    n, m = int(input_data[0]), int(input_data[1])
    
    grid = []
    idx = 2
    for _ in range(n):
        row = []
        for _ in range(m):
            row.append(input_data[idx])
            idx += 1
        grid.append(row)

    sr, sc, gr, gc = 0, 0, 0, 0
    for i in range(n):
        for j in range(m):
            if grid[i][j] == 'S': sr, sc = i, j
            if grid[i][j] == 'G': gr, gc = i, j

    INF = int(1e9)
    dist = [[INF] * m for _ in range(n)]
    parent = [[(-1, -1)] * m for _ in range(n)]

    pq = []
    heapq.heappush(pq, (0, sr, sc))
    dist[sr][sc] = 0

    dr, dc = [-1, 1, 0, 0], [0, 0, -1, 1]
    expanded = []

    while pq:
        cost, r, c = heapq.heappop(pq)
        if cost != dist[r][c]: continue
        expanded.append((r, c))
        if r == gr and c == gc: break

        for k in range(4):
            nr, nc = r + dr[k], c + dc[k]
            if 0 <= nr < n and 0 <= nc < m:
                if grid[nr][nc] != 'X':
                    newCost = cost + get_cost(grid[nr][nc])
                    if newCost < dist[nr][nc]:
                        dist[nr][nc] = newCost
                        parent[nr][nc] = (r, c)
                        heapq.heappush(pq, (newCost, nr, nc))

    if dist[gr][gc] == INF:
        print("No path exists")
        return

    print("--- Uniform Cost Search ---\n")
    print(f"Start: ({sr}, {sc})\nGoal: ({gr}, {gc})\n\nExpansion order:")
    print(" ".join([f"({r}, {c})" for r, c in expanded]) + "\n")

    path, r, c = [], gr, gc
    while r != -1 and c != -1:
        path.append((r, c))
        if r == sr and c == sc: break
        r, c = parent[r][c]

    path.reverse()
    print("Minimum-cost route:\n" + " -> ".join([f"({r}, {c})" for r, c in path]) + "\n")
    print(f"Total movements: {len(path) - 1}\nTotal path cost: {dist[gr][gc]}")

if __name__ == "__main__": main()
