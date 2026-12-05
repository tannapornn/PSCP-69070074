"""impostor"""
def main():
    """impostor"""
    players = {}

    while True:
        line = input().strip()

        if line == "Start":
            break

        name, role = line.strip("{}").split(":")
        name = name.strip().strip('"')
        role = role.strip().strip('"')
        players[name] = role

    dead = set()

    while True:
        name = input().strip()

        if name == "End":
            break

        if name in players:
            dead.add(name)

    alive = {
        name: role
        for name, role in players.items()
        if name not in dead
    }

    impostor_remains = sum(
        1 for role in alive.values()
        if role == "Impostor"
    )

    print(f"{impostor_remains} Impostor Remains")
    print("***Alive***")

    for name in sorted(alive):
        print(f"{name} : {alive[name]}")

    print("***Dead***")

    for name in sorted(dead):
        print(f"{name} : {players[name]}")
main()
