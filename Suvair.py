"""Airport"""
def main():
    """Airport"""
    start = input()
    end = input()
    sh, sm = map(int, start.split("."))
    eh, em = map(int, end.split("."))
    start_min = sh * 60 + sm
    end_min = eh * 60 + em
    total = end_min - start_min
    if sh > 23 or sm > 59 or eh > 23 or em > 59 or total < 0:
        print("ERROR")
    elif total <= 15:
        print("FREE")
    else:
        hour = (total + 59) // 60
        price = [0, 25, 50, 80, 110, 145, 180, 250]
        if hour >= 7:
            print(price[7])
        else:
            print(price[hour])
main()
