""""ไพ่ 44 ใบ"""
def main():
    """ไพ่ 44 ใบ"""
    card = input().strip().upper()
    rank = card[:-1]
    suit = card[-1]
    rank_name = {
        "A": "ace",
        "J": "jack",
        "Q": "queen",
        "K": "king"
        }
    suit_name = {
        "D": "diamonds",
        "H": "hearts",
        "S": "spades",
        "C": "clubs"
    }
    rank_name = rank_name.get(rank, rank)
    suit_name = suit_name.get(suit, suit)
    print(f"{rank_name} of {suit_name}")
main()
