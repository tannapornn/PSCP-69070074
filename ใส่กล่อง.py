"""ใส่กล่อง"""
def main():
    """ใส่กล่อง"""
    W, L, M, N = map(int, input().split())
    best = float('inf')
    for A in range(M, N + 1):
        leftover = (W % A) * (L % A)
        if leftover < best:
            best = leftover
            if not best:
                break
    print(best)
main()
