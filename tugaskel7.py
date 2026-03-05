kontak = []

while True:
    print("\n1. Tambah Kontak")
    print("2. Lihat Kontak")
    print("3. Keluar")

    pilih = input("Pilih: ")

    if pilih == "1":
        nama = input("Nama: ")
        nomor = input("Nomor: ")
        kontak.append({"nama": nama, "nomor": nomor})

    elif pilih == "2":
        for k in kontak:
            print(k["nama"], "-", k["nomor"])

    elif pilih == "3":
        break
