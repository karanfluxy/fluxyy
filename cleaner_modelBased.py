import sys

def main():
    input_data = sys.stdin.read().split()
    if not input_data: return
    n, m = int(input_data[0]), int(input_data[1])
    a = [list(row) for row in input_data[2:2+n]]

    sx, sy, dirty = 0, 0, 0
    for i in range(n):
        for j in range(m):
            if a[i][j] == 'S': sx, sy = i, j
            if a[i][j] == 'D': dirty += 1

    dx, dy = [0, 1, 0, -1], [1, 0, -1, 0]
    vis = [[0] * m for _ in range(n)]
    st, vis[sx][sy] = [[sx, sy, 0]], 1
    cleaned, moves, actions = 0, 0, 0

    while st and cleaned < dirty:
        x, y, dir_idx = st[-1]
        if a[x][y] == 'D':
            a[x][y] = 'C'
            cleaned += 1; actions += 1

        moved = False
        while st[-1][2] < 4:
            curr_dir = st[-1][2]
            nx, ny = x + dx[curr_dir], y + dy[curr_dir]
            st[-1][2] += 1

            if 0 <= nx < n and 0 <= ny < m:
                if a[nx][ny] != 'X' and not vis[nx][ny]:
                    vis[nx][ny] = 1
                    st.append([nx, ny, 0])
                    moves += 1; actions += 1
                    moved = True
                    break

        if not moved:
            st.pop()
            if st: moves += 1; actions += 1

    print(f"Cleaned: {cleaned}\nMoves: {moves}\nActions: {actions}\n\nFinal Grid:")
    for row in a: print("".join(row))

if __name__ == "__main__": main()
