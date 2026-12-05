"""PIZZA TIME"""
import math as m
def main():
    """Pizza"""
    member = int(input())
    member_eat = int(input())
    pizza = int(input())
    pizza_want = member*member_eat
    pizza_slide = m.ceil(pizza_want/pizza)
    pizza_price = pizza_slide*pizza
    piazza_gern = pizza_price-pizza_want
    print(pizza_want)
    print(pizza_slide)
    print(piazza_gern)
main()
