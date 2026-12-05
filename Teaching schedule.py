"""Teaching schedule"""
def main():
    """Teaching schedule"""
    num_n = int(input())
    num_a = int(input())
    total_minutes = num_n * num_a
    if not total_minutes:
        print("No teaching")
    else:
        hours = total_minutes // 60
        minutes = total_minutes % 60
        if not minutes:
            print(f"{hours} hours")
        elif not hours:
            print(f"{minutes} minute")
        else:
            print(f"{hours} hours {minutes} minute")
main()
