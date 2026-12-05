"""Heads and Legs"""
def main():
    """Heads and Legs"""
    a = int(input())
    b = int(input())
    extra = b - 2 * a
    if extra < 0 or extra % 2 or extra // 2 > a:
        print("Impossible")
    else:
        rabbit = extra // 2
        print(rabbit, a - rabbit)
main()
