import database

def seleksi_roulette():

    total = sum(database.fitness)

    print("\n===== ROULETTE =====")

    for kata,nilai in zip(database.populasi,database.fitness):

        peluang = nilai/total

        print(kata,"=",round(peluang,3))