"""Dart"""
def main():
    """Dart"""
    n = int(input())
    total = 0

    for _ in range(n):
        x, y = map(int, input().split())
        d2 = x * x + y * y  # ระยะทางยกกำลังสอง (เลี่ยงทศนิยม)

        if d2 <= 4:
            total += 5
        elif d2 <= 16:
            total += 4
        elif d2 <= 36:
            total += 3
        elif d2 <= 64:
            total += 2
        elif d2 <= 100:
            total += 1

    print(total)
main()
