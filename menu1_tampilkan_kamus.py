from database import kamus

def tampilkan_kamus():
    print("\n===== KAMUS BAHASA BUGIS =====")

    for indo, bugis in kamus.items():
        print(f"{indo} -> {bugis}")