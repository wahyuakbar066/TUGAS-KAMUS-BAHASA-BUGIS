from database import kamus

def cari_kata():

    kata = input("Masukkan kata Indonesia : ").lower()

    if kata in kamus:
        print("Bahasa Bugis :", kamus[kata])
    else:
        print("Kata tidak ditemukan.")