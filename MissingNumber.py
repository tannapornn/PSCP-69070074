"""MissingNumber"""
def main():
    """MissingNumber"""
    n = int(input())

    given = set()
    while True:
        x = int(input())
        if not x:
            break
        given.add(x)

    for i in range(1, n + 1):
        if i not in given:
            print(i)
main()
