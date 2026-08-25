def main():
    a, b = 0, 0
    print(f"({a},{b})")

    a = 4
    print(f"({a},{b})")

    x = min(a, 3 - b)
    a, b = a - x, b + x
    print(f"({a},{b})")

    b = 0
    print(f"({a},{b})")

    x = min(a, 3 - b)
    a, b = a - x, b + x
    print(f"({a},{b})")

    a = 4
    print(f"({a},{b})")

    x = min(a, 3 - b)
    a, b = a - x, b + x
    print(f"({a},{b})")

    print("Exactly 2 litres obtained in the 4L jug.")

if __name__ == "__main__": main()
