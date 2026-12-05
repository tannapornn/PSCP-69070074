"""ATM"""
def main():
    """ATM"""
    money = int(input())
    if 100 <= money <= 20000 and not money % 100:
        for bank in (1000, 500, 100):
            bath = money // bank
            if bath > 0:
                print(f"{bank} = {bath}")
            money %= bank
    else:
        print("ERROR")
main()
