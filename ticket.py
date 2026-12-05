"""Ticket"""
def main():
    """Ticket"""
    num = input()
    num_split = num.split()
    age = int(num_split[0])
    day = str(num_split[1])
    price = 0
    if day == "Wed":
        if 0 <= age < 5:
            price = 0
        elif 5 <= age <= 18:
            price = 50
        elif 19 <= age <= 120:
            price = 75
    else:
        if 0 <= age < 5:
            price = 0
        elif 5 <= age <= 18:
            price = 100
        elif 19 <= age <= 120:
            price = 150
    print(price)
main()
