"""กบน้อยกระโดด"""
x, y = map(int, input().split())

distance = 0
jumps = 0
jump_length = x

while jump_length > 0 and distance < y:
    distance += jump_length
    jumps += 1
    jump_length -= 2

if distance >= y:
    print(jumps)
else:
    print(-1)
