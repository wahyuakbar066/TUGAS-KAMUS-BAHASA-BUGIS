from menu1_tampilkan_kamus import tampilkan_kamus
from menu2_cari_kata import cari_kata
from menu3_algoritma_genetika import jalankan_algoritma
from menu4_tampilkan_populasi import tampilkan_populasi
from menu5_hasil_fitness import hasil_fitness
from menu6_seleksi_roulette import seleksi_roulette
from menu7_crossover import crossover
from menu8_mutasi import mutasi
from menu9_generasi_baru import generasi_baru

while True:

    print("""
==================================
       KAMUS BAHASA BUGIS
==================================

1. Tampilkan Kamus
2. Cari Kata
3. Jalankan Algoritma Genetika
4. Tampilkan Populasi
5. Hasil Fitness
6. Seleksi Roulette
7. Cross Over
8. Mutasi
9. Generasi Baru
10. Keluar
""")

    menu = input("Pilih menu : ")

    if menu == "1":
        tampilkan_kamus()

    elif menu == "2":
        cari_kata()

    elif menu == "3":
        jalankan_algoritma()

    elif menu == "4":
        tampilkan_populasi()

    elif menu == "5":
        hasil_fitness()

    elif menu == "6":
        seleksi_roulette()

    elif menu == "7":
        crossover()

    elif menu == "8":
        mutasi()

    elif menu == "9":
        generasi_baru()

    elif menu == "10":
        print("Terima kasih telah menggunakan Kamus Bahasa Bugis.")
        break

    else:
        print("Menu tidak tersedia.")