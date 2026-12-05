"""Taxi"""
def main():
    """Taxi"""
    km = int(input())
    if km == 1:
        print(35)
    elif 1 < km <= 10:
        print(35 + (km - 1) * 5)
    elif km > 10:
        print(35 + (10 - 1) * 5 + (km - 10) * 8)
    else:
        print(0)
main()
