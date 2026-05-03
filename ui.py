from models import Potato
grid = [[None for n in range(3)] for n in range(3)] #3x3 grid
inventory = {
    "seeds" : [
     Potato()
    ]
}

def show_plant(i) -> None:
    print(f'''{i.species} {i.name}
        genome:
{i.genome.get_alleles(i.known_alleles)}
        days alive {i.days_alive}

        nitrogen {i.nitrogen}\tphosphorus {i.phosphorus}\tpotassium {i.potassium}\twater {i.water_level}
        health: {i.health}%
        ''')
while True:
    #view grid
    for i in grid:
        print(i)

    #func
    print("0 - view inventory\t1 - plant\t2 - select plant\t3 - sequence seed")
    choice = int(input(">"))
    if choice == 0:
        for x,i in enumerate(inventory["seeds"]):
            print(f"id: {x}")
            show_plant(i)
    if choice == 1:
        x,y = int(input("x:")),int(input("y:"))
        plant = int(input("plant id"))
        grid[x][y] = inventory["seeds"][plant]
        inventory["seeds"].pop(plant)
    if choice == 2:
        x,y = int(input("x:")),int(input("y:"))
        i = grid[x][y]
        show_plant(i)
    if choice == 3:
        plant = int(input("plant id"))
        inventory["seeds"][plant].genome.get_alleles(inventory["seeds"][plant].known_alleles)
        seq = int(input("select genotype"))
        inventory["seeds"][plant].known_gene(seq)