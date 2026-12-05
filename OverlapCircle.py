"""OverlapCircle"""
def main():
    """OverlapCircle"""
    x1 = int(input())
    y1 = int(input())
    r1 = int(input())
    x2 = int(input())
    y2 = int(input())
    r2 = int(input())
    distance_squared = (x2 - x1) ** 2 + (y2 - y1) ** 2
    radius_sum_squared = (r1 + r2) ** 2
    if distance_squared <= radius_sum_squared:
        print("overlapping")
    else:
        print("no overlapping")
main()
