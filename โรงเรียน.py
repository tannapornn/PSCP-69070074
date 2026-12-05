"""สหกรณ์โรงเรียน"""
import math as m
def main():
    """สหกรณ์โรงเรียน"""
    M_person = input()
    n = int(input())
    cart = []
    for i in range(n) :
        i += 1
        price = float(input())
        cart.append(price)
    if M_person == "Y" :
        total = sum(cart) * 95/100
    elif M_person == "N" and sum(cart) >= 500 :
        total = sum(cart) * 97/100
    else :
        total = sum(cart)
    total_r = m.floor((total * 100) + 0.5) / 100
    print(f"{total_r:.2f}")
main()
