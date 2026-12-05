"""สมดุลย์ชีวิต"""
def main():
    """สมดุลย์ชีวิต"""
    n = int(input())
    h = [int(input()) for _ in range(n)]
    big = sum(1 for x in h if x > 18)
    small = n - big
    extra_rest = max(0, big - 1 - small)
    print(n + extra_rest)
main()
