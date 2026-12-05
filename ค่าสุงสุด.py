"""ค่าสูงสุด"""
a = int(input())
b = int(input())
c = int(input())
highest = a
if b > highest:
    highest = b
if c > highest:
    highest = c
print(highest)
