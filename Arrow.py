"""Arrow"""
directions = input().strip()
n = int(input().strip())
def rows():
    """rows"""
    for i in range(n):
        yield n - i           # ครึ่งบน: n, n-1, ..., 1
    for i in range(1, n):
        yield i + 1            # ครึ่งล่าง: 2, 3, ..., n

for idx, d in enumerate(directions):
    for stars in rows():
        if d == "R":
            spaces = 2 * (n - stars)   # เยื้องทีละ 2 ช่อง
        else:  # L
            spaces = stars - 1          # เยื้องตามจำนวนดาวลบ 1
        print(" " * spaces + "*" * stars)

    if idx != len(directions) - 1:
        print()
