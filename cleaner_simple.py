import sys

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

    x, y, dirtyCells = 0, 0, 0
    for i in range(n):
        for j in range(m):
            if grid[i][j] == 'S': x, y = i, j
            if grid[i][j] == 'D': dirtyCells += 1

    dx, dy = [0, 1, 0, -1], [1, 0, -1, 0]
    cleaned, movements, totalActions, repeatedVisits = 0, 0, 0, 0
    visited = [[False] * m for _ in range(n)]
    visited[x][y] = True

    while cleaned < dirtyCells:
        if grid[x][y] == 'D':
            grid[x][y] = 'C'
            cleaned += 1; totalActions += 1
            print(f"CLEAN at ({x}, {y})")
        else:
            moved = False
            for k in range(4):
                nx, ny = x + dx[k], y + dy[k]
                if 0 <= nx < n and 0 <= ny < m and grid[nx][ny] != 'X':
                    x, y = nx, ny
                    movements += 1; totalActions += 1
                    if visited[x][y]: repeatedVisits += 1
                    else: visited[x][y] = True
                    moved = True
                    print(f"MOVE to ({x}, {y})")
                    break
            if not moved: break

    print(f"\n--- Simple Reflex Agent ---\nDirty cells cleaned: {cleaned}")
    print(f"Movements: {movements}\nTotal actions: {totalActions}\nRepeated visits: {repeatedVisits}\n\nFinal Grid:")
    for row in grid: print(" ".join(row))

if __name__ == "__main__": main()
