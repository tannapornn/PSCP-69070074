"""ระบบจัดการคลังสินค้า"""
def main():
    """ระบบจัดการคลังสินค้า"""
    stock = {}

    while True:
        parts = input().split()
        cmd = parts[0] if parts else ""

        if cmd == "END":
            break

        if cmd in ("ADD", "REMOVE"):
            name = parts[1]
            amount = int(parts[2])
            if cmd == "REMOVE":
                amount = -amount
            have = stock.get(name, 0)
            stock[name] = max(0, have + amount)
            if have + amount < 0:
                print(f"Not enough stock for {name}")

        if cmd == "CHECK":
            low = [n for n in sorted(stock) if stock[n] < 5]
            print("\n".join(low) if low else "All stocks are sufficient")

        if cmd == "REPORT":
            print("\n".join(f"{n}: {stock[n]}" for n in sorted(stock)))
main()
