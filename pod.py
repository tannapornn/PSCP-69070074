"""pod"""
n, k = map(int, input().split())
line = [0] * k
for _ in range(n):
    queue_number = int(input()) - 1
    line[queue_number] += 1
    ready = True
    for i in range(k):
        if not line[i]:
            ready = False
    if ready:
        for i in range(k):
            line[i] -= 1
answer = 0
for i in range(k):
    answer += line[i]
print(answer)
