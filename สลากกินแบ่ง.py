"""สลากกินแบ่ง"""
def main():
    """สลากกินแบ่ง"""
    winning_category, winning_number = input().split()
    my_category, my_number = input().split()
    if my_category == winning_category and my_number == winning_number:
        prize = 1_000_000
    elif my_number == winning_number:
        prize = 100_000
    elif my_category == winning_category and my_number[-3:] == winning_number[-3:]:
        prize = 2_000
    elif my_category == winning_category and my_number[-2:] == winning_number[-2:]:
        prize = 1_000
    elif my_number[-3:] == winning_number[-3:]:
        prize = 200
    elif my_number[-2:] == winning_number[-2:]:
        prize = 100
    elif my_category == winning_category:
        prize = 20
    else:
        prize = 0
    print(prize)
main()
