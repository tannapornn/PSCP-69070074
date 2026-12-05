"""Electric_Using"""
def main():
    """Electric_Using"""
    n = int(input())
    if n <= 10:
        electric_cost = n * 5
    elif n <= 50:
        electric_cost = 50 + (n - 10) * 7
    elif n <= 100:
        electric_cost = 330 + (n - 50) * 10
    elif n <= 200:
        electric_cost = 830 + (n - 100) * 12
    else:
        electric_cost = 2030 + (n - 200) * 15
    total_cents = electric_cost * 107 + n * 50
    total_tenths = (total_cents + 5) // 10
    print(f"{total_tenths // 10}.{total_tenths % 10}")
main()
