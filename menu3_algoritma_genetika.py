import random
import database

def jalankan_algoritma():

    database.populasi = random.sample(list(database.kamus.values()), 6)

    print("\nPopulasi awal berhasil dibuat.")