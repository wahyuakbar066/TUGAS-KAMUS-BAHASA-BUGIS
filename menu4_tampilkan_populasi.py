import database

def tampilkan_populasi():

    print("\n===== POPULASI =====")

    for i,data in enumerate(database.populasi,start=1):
        print(i,".",data)