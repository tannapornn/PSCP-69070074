"""แคลลอรี่"""
def main():
    """แคลลอรี่"""
    total = 0

    while True:
        cal = int(input())

        if cal == 1:
            total += 100
        elif cal == 2:
            total += 120
        elif cal == 3:
            total += 200
        elif cal == 4:
            total += 60
        elif cal == 5:
            print("Bye Bye")
            print("Total Calories:", total)
            break
main()
