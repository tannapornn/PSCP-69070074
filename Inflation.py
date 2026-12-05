"""Inflation"""
def main():
    """เงินเฟ้อในอัตรา 3.81 เปอร์เซนต์  หาราคาสินค้า ผ่านไป k ปี"""
    price = float(input())
    k = int(input())
    # แปลงเป็นสตางค์ เอาสตางค์แค่ 2 หลัก
    price = int(price * 100)

    for _ in range(k):
        increase = price * 381 // 10000 # ปัดเศษที่น้อยกว่า 1 สตางค์ทิ้ง
        price += increase

    baht = price // 100 # หาจำนวนบาท
    satang = price % 100 # หาจำนวนสตางค์

    print(f"{baht}.{satang:02d}") # :02d ทำให้เลขสตางค์เป็น 2 หลัก

main()
