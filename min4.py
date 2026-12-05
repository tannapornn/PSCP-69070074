"""min"""
n = int(input())
lowest = int(input())
count = 1
while count < n:
    number = int(input())
    if number < lowest:
        lowest = number
    count += 1
print(lowest)
