"""ระบบคิดคะแนนเกมออนไลน์"""
def main():
    """ระบบคิดคะแนนเกมออนไลน์"""
    base_score = int(input())
    bonus_score = int(input())
    days_played = int(input())

    total_score = base_score + bonus_score

    if days_played > 3:
        total_score *= 1.5

    if total_score >= 1500:
        rank = 5
    elif total_score >= 1000:
        rank = 4
    elif total_score >= 500:
        rank = 3
    elif total_score >= 200:
        rank = 2
    else:
        rank = 1

    if rank == 5 and days_played >= 7:
        special_code = 99
    elif rank == 4 and bonus_score > 300:
        special_code = 88
    else:
        special_code = 0

    print(f"{total_score:g}")
    print(rank)
    print(special_code)

main()
