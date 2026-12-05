"""กระต่ายน้อยกินราเมน"""
def main():
    """กระต่ายน้อยกินราเมน"""
    size, test = input().split()
    topping = input().split()
    price = 0
    if size == "S" and test == "R":
        price = 60
    elif size == "S" and test == "T":
        price = 80
    elif size == "M" and test == "R":
        price = 80
    elif size == "M" and test == "T":
        price = 100
    elif size == "L" and test == "R":
        price = 100
    elif size == "L" and test == "T":
        price = 120
    if topping[0] == "P":
        price += 15 * int(topping[1])
    elif topping[0] == "E":
        price += 10 * int(topping[1])
    print(price)
main()
