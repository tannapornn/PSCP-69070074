"""BUNNY"""
def main():
    """Bunny"""
    s1, s2, s3 = map(int, input().split())
    price = int(input())
    suqare = 2 * (s1 + s2) * s3
    total_price = suqare * price
    print(suqare)
    print(total_price)
main()
