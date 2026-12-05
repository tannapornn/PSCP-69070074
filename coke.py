"""coke"""
def main():
    """coke"""
    a = int(input())
    b = int(input())
    c = int(input())
    d = int(input())
    if not d:
        print(0)
    elif not b:
        print(a * d)
    else:
        exchanged = (d - 1) // b
        bought = d - exchanged
        print(bought * a + exchanged * c)
main()
