import random
import database

def generasi_baru():

    database.populasi = random.sample(list(database.kamus.values()),6)

    print("\n===== GENERASI BARU =====")

    for data in database.populasi:
        print(data)