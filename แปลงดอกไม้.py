"""แปลงดอกไม้"""
def main():
    """แปลงดอกไม้"""
    L, N = map(int, input().split())
    k = 0
    total = 0
    while total < N:
        k += 1
        total = (k * L) * (k * L + 1) // 2
    print(k)
main()
