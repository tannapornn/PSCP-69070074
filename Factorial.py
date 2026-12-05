"""Factorial"""
def main():
    """Factorial"""
    num = int(input())
    total = 1
    for i in range(num, 0 , -1):
        total *= i
    print(total)
main()
