"""ThaiPlus"""
def main():
    """ThaiPlus"""
    name = str(input())
    age = int(input())
    income = int(input())
    status = str(input())
    family = int(input())
    grow = 0
    if age < 18:
        print(name, "NOT ELIGIBLE")
    if age >= 18:
        if status == "Y" or income <= 15000:
            grow = "GOLD"
        elif income <= 30000:
            grow = "SILVER"
        else:
            print(name, "NOT ELIGIBLE")
    if grow == "GOLD" and family >= 3:
        print(name,grow,3000 + 500)
    elif grow == "SILVER" and family >= 3:
        print(name,grow,1500 + 500)
    elif grow == "GOLD":
        print(name,grow,3000)
    elif grow == "SILVER":
        print(name,grow,1500)
main()
