import database

def hasil_fitness():

    database.fitness.clear()

    print("\n===== FITNESS =====")

    for kata in database.populasi:

        nilai = len(kata)

        database.fitness.append(nilai)

        print(kata,"=",nilai)