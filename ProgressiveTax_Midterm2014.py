"""ProgressiveTax_Midterm2014"""
def main():
    """ProgressiveTax_Midterm2014"""
    income = int(input())

    limits = [150000, 300000, 500000, 750000, 1000000, 2000000, 4000000]
    rates = [0, 5, 10, 15, 20, 25, 30, 35]

    tax = 0
    low = 0
    for limit, rate in zip(limits + [income], rates):
        top = min(income, limit)
        if top > low:
            tax += (top - low) * rate // 100
            low = top
    print(tax)
main()
