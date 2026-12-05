"""Calculator V2"""
def main():
    """Calculator V2"""
    n = int(input())

    if n == 1:
        print(1)
        return

    digits = 0
    start = 1
    length = 1

    while start <= n:
        end = min(n, start * 10 - 1)
        digits += (end - start + 1) * length
        start *= 10
        length += 1


    print(digits + (n - 1) + 1)
main()
