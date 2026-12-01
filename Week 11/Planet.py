class Planet:
    Inhabitants = 0


num_Humans = 0
num_Robots = 0


class Inhabitant:
    pass


class Human:
    pass


for Inhabitants in Planet.Inhabitants:
    if isinstance(Inhabitant, Human):
        num_Humans += 1

print(f"Found {num_Humans} Humans in {num_Robots} Robots.")