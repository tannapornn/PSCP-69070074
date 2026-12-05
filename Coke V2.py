"""Coke V2"""
def main():
    """Coke V2"""
    a = int(input())
    b = int(input())
    c = int(input())
    d = int(input())

    if not b or d <= b:
        print(d * a)
        return

    money = b * a
    rest = d - b

    cycles = rest // b
    left = rest % b
    money += cycles * (c + (b - 1) * a)

    if left > 0:
        money += c + (left - 1) * a
    print(money)
main()
