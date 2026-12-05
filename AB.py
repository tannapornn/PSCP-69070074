"""AB"""
def main():
    """AB"""
    A = int(input())
    B = int(input())
    d = int(input())
    r = int(input())
    count = 0
    for k in range(A, B + 1):
        if k % d == r:
            k += 0
            count += 1
    print(count)
main()
