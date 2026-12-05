"""Elo"""
def main():
    """Elo"""
    ra =int(input())
    rb = int(input())
    player = str(input())
    if player == "A":
        ans = 1 / (1 + 10 ** ((rb - ra) / 400))
    else:
        ans = 1 / (1 + 10 ** ((ra - rb) / 400))
    print(f"{ans:.2f}")
main()
