def check_win(a, p):
    for i in range(3):
        if a[i][0] == p and a[i][1] == p and a[i][2] == p: return True
        if a[0][i] == p and a[1][i] == p and a[2][i] == p: return True
    if a[0][0] == p and a[1][1] == p and a[2][2] == p: return True
    if a[0][2] == p and a[1][1] == p and a[2][0] == p: return True
    return False

def display(a):
    for row in a: print(" ".join(row))

def main():
    a = [['-' for _ in range(3)] for _ in range(3)]
    player = 'X'
    
    turn = 0
    while turn < 9:
        display(a)
        try:
            inp = input(f"Player {player}, enter row and column: ").split()
            r, c = int(inp[0]), int(inp[1])
        except (ValueError, IndexError):
            print("Invalid input format. Enter two numbers separated by space.")
            continue

        if r < 0 or r >= 3 or c < 0 or c >= 3 or a[r][c] != '-':
            print("Invalid move. Try again.")
            continue

        a[r][c] = player

        if check_win(a, player):
            display(a)
            print(f"Player {player} wins!")
            return

        player = 'O' if player == 'X' else 'X'
        turn += 1

    display(a)
    print("Draw!")

if __name__ == "__main__": main()
