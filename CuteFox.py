"""CuteFox"""
import json
def main():
    """CuteFox"""
    n = int(input())

    animals = {}
    for _ in range(n):
        data = json.loads(input())
        for name, code in data.items():
            animals[code] = name

    if "Cat01" not in animals and "Garfield" not in animals.values():
        animals["Cat01"] = "Garfield"
    if "Fox01" not in animals and "Fubuki" not in animals.values():
        animals["Fox01"] = "Fubuki"

    cats = []
    foxes = []
    for code in animals:
        if code.startswith("Cat"):
            cats.append(code)
        else:
            foxes.append(code)

    cats.sort(key=lambda c: int(c[3:]))
    foxes.sort(key=lambda c: int(c[3:]))

    print(f"Cat : {len(cats)}")
    print(f"Fox : {len(foxes)}")
    for code in cats + foxes:
        print(f"{animals[code]} : {code}")
main()
