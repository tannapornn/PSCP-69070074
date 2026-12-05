"""ตั๋วหนังสุดป่วน"""
def main():
    """ตั๋วหนังสุดป่วน"""
    seats = int(input())

    while seats > 0:
        try:
            age, amount = map(int, input().split())
        except EOFError:
            break

        if age < 15:
            print(-1)
        elif amount > seats:
            print(-2)
        else:
            if 15 <= age <= 22:
                price = 120
            elif age >= 60:
                price = 75
            else:
                price = 150

            total = price * amount
            seats -= amount

            print(total, seats)
main()
