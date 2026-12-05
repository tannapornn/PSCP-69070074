"""SurprisingVote"""
def main():
    """SurprisingVote"""
    total = float(input())
    top = float(input())
    lowest = max(0, total - 2 * top)
    if top - lowest > 2:
        print("Surprising")
    else:
        print("Not surprising")
main()
