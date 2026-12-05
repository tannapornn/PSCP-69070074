"""วิเคราะห์ยอดขายร้านกาแฟ"""
def main():
    """วิเคราะห์ยอดขายร้านกาแฟ"""
    num = int(input())
    sell = []
    for _ in range(num):
        sell.append(int(input()))
    total = sum(sell)
    max_day = max(sell)
    min_day = min(sell)
    average_day = round(total/num, 1)
    print(total)
    print(max_day)
    print(min_day)
    print(average_day)
main()
