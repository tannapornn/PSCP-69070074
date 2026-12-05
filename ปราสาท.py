"""ปราสาท"""
n = int(input())
row = 1
while row * row < n:
    row += 1
position = n - (row - 1) ** 2 - 1
if not position % 2:
    print(2 * row - 2)
else:
    print(2 * row - 3)
