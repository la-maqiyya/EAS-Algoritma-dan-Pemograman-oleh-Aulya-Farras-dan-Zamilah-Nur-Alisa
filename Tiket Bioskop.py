def tampilkan_menu():
    print("\n === PEMESANAN TIKET BIOSKOP === ")
    print("1. Lihat Daftar Film")
    print("2. Pesan Tiket")
    print("3. Keluar")

def tampilkan_film():
    print("\n --- Daftar Film --- ")
    print("1. Film A - Rp 35000")
    print("2. Film B - Rp 40000")
    print("3. Film C - Rp 30000")

def hitung_total(harga, jumlah):
    return harga * jumlah

while True:
    tampilkan_menu()
    try:
        pilih = int(input("Pilih menu: "))
    except ValueError:
        print("Input harus angka!")
        continue

    if pilih == 1:
        tampilkan_film()

    elif pilih == 2:
        tampilkan_film()
        try:
            film = int(input("Pilih film: "))
            jumlah = int(input("Jumlah tiket: "))
        except ValueError:
            print("Input harus angka!")
            continue

        if film == 1:
            harga = 35000
        elif film == 2:
            harga = 40000
        elif film == 3:
            harga = 30000
        else:
            print("Film tidak tersedia!")
            continue

        if jumlah <= 0:
            print("Jumlah tiket tidak valid!")
            continue

        total = hitung_total(harga, jumlah)
        print("Total harga:", total)

    elif pilih == 3:
        print("Terima kasih telah menggunakan program.")
        break

    else:
        print("Menu tidak tersedia!")