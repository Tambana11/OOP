class Parrot :

    species = "bird"
    def __init__(self,name,age) :
        self.name = name
        self.age = age

Popy = Parrot ('Popy', 10)
Blu = Parrot("Blu", 18)

print("Popy is a {}".format(Popy.species))
print("Blu is a {}".format(Blu.species))

print("{} is {} years old".format(Popy.name, Popy.age))
print("{} is {} years old".format(Blu.name, Blu.age))