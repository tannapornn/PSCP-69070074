"""ชานมไข่มุก"""
def main():
    """ชานมไข่มุก"""
    pearl, weight = input().split()
    tea, sweet, volume = input().split()

    weight = float(weight)
    sweet = int(sweet)
    volume = float(volume)

    pearl_types = ["H", "O", "J"]
    pearl_energy = [5, 3, 2]

    tea_types = ["R", "T", "M"]
    tea_energy = [
        [12, 18, 25],
        [15, 20, 30],
        [10, 15, 20]
    ]

    pearl_index = pearl_types.index(pearl)
    tea_index = tea_types.index(tea)

    total = (weight * pearl_energy[pearl_index]
             + volume * tea_energy[tea_index][sweet - 1])

    if total == int(total):
        print(int(total))
    else:
        print(total)

main()
