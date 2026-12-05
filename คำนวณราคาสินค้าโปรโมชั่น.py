"""คำนวณราคาสินค้าโปรโมชั่น"""
def main():
    """คำนวณราคาสินค้าโปรโมชั่น"""
    abc = input().split()
    pencil = int(abc[0])
    book = int(abc[1])
    color = int(abc[2])
    bill = 0
    all_thing = pencil + book + color
    total_price = (pencil * 25) + (book * 40) + (color * 55)
    if all_thing >= 3:
        bill = total_price - (total_price * (10/100))
        print(int(bill))
    else:
        print(total_price)
main()
