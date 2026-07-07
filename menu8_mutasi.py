import random
import database

def mutasi():

    if len(database.populasi)==0:
        print("Populasi kosong.")
        return

    kata = random.choice(database.populasi)

    huruf = list(kata)

    posisi = random.randint(0,len(huruf)-1)

    alfabet="abcdefghijklmnopqrstuvwxyz"

    huruf[posisi]=random.choice(alfabet)

    hasil="".join(huruf)

    print("Sebelum :",kata)
    print("Sesudah :",hasil)