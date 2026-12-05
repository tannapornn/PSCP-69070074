"""Calculator"""
def main():
    """Calculator"""
    num = int(input())
    digit = 0
    for _ in range(1, num + 1):
        digit += len(str(_))
    if num == 1:
        print(1)
    else:
        print(digit + (num - 1) + 1)
main()
