"""Bonus"""
def main():
    """Bonus"""
    person = input().split()
    position = person[0]
    year = int(person[1])
    money = int(person[2])
    total_bonus = 0
    if position == "M" and year <= 5:
        total_bonus = (money * (6/100)) + 1500
    elif position == "M" and year <= 10:
        total_bonus = (money * (8/100)) + 1500
    elif position == "M" and year > 10:
        total_bonus = (money * (10/100)) + 1500
    if position == "B" and year <= 5:
        total_bonus = (money * (5/100)) + 1000
    elif position == "B" and year <= 10:
        total_bonus = (money * (6/100)) + 1000
    elif position == "B" and year > 10:
        total_bonus = (money * (7/100)) + 1000
    if position == "G" and year <= 5:
        total_bonus = (money * (4/100)) + 500
    elif position == "G" and year <= 10:
        total_bonus = (money * (5/100)) + 500
    elif position == "G" and year > 10:
        total_bonus = (money * (6/100)) + 500
    print(int(total_bonus))
main()
