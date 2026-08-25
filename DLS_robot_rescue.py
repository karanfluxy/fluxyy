import sys

def main():
    input_data = sys.stdin.read().split()
    if not input_data: return
    n, m = int(input_data[0]), int(input_data[1])
    grid = input_data[2:2+n]

    sr, sc = 0, 0
    for i in range(n):
        for j in range(m):
            if grid[i][j] == 'S': sr, sc = i, j

    dr, dc = [0, 1, 0, -1], [1, 0, -1, 0]

    def run_dls(limit):
        vis = [[0] * m for _ in range(n)]
        path = []

        def dls(r, c, depth):
            if grid[r][c] == 'G': return 1
            if depth == limit: return 2
            cutoff = False
            for i in range(4):
                nr, nc = r + dr[i], c + dc[i]
                if 0 <= nr < n and 0 <= nc < m:
                    if grid[nr][nc] != 'X' and not vis[nr][nc]:
                        vis[nr][nc] = 1
                        path.append((nr, nc))
                        res = dls(nr, nc, depth + 1)
                        if res == 1: return 1
                        if res == 2: cutoff = True
                        path.pop()
                        vis[nr][nc] = 0
            return 2 if cutoff else 0

        vis[sr][sc] = 1
        path.append((sr, sc))
        result = dls(sr, sc, 0)

        print(f"\n--- Depth-Limited Search: Limit = {limit} ---\n")
        if result == 1:
            print("Result: SUCCESS\n\nRoute:")
            print(" -> ".join([f"({r},{c})" for r, c in path]) + "\n")
            print(f"Solution depth / movements: {len(path) - 1}")
        elif result == 2:
            print(f"Result: CUTOFF / Goal not found within limit\nMaximum allowed depth: {limit}")
        else:
            print("Result: FAILURE / Goal is unreachable")

    run_dls(18)
    run_dls(25)

if __name__ == "__main__": main()
