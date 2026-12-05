"""ค่าตั๋ว"""
def main():
    """Ticket"""
    age = int(input())
    status = str(input().upper())
    if age < 18 or (status == "S"):
        print(20)
    else:
        print(50)
main()
