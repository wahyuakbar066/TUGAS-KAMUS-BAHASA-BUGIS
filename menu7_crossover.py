import random
import database

def crossover():

    if len(database.populasi) < 2:
        print("Populasi belum tersedia.")
        return

    p1 = random.choice(database.populasi)
    p2 = random.choice(database.populasi)

    titik = min(len(p1),len(p2))//2

    anak = p1[:titik] + p2[titik:]

    print("Parent 1 :",p1)
    print("Parent 2 :",p2)
    print("Anak :",anak)