"""Milk"""
def main():
    """Milk"""
    a = int(input())
    b = int(input())
    c = int(input())
    d = int(input())
    bottles = d // a
    if b > 0:
        empty = bottles
        while empty >= b:
            exchanged = (empty // b) * c
            empty = (empty % b) + exchanged
            bottles += exchanged
    print(bottles)
main()
