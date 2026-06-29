class AntrianKlinik:
    def __init__(self):
        self.antrian = []

    def tambah_antrian(self, nama_pasien):
        self.antrian.append(nama_pasien)
        print(f"Pasien {nama_pasien} berhasil ditambahkan.")

    def panggil_pasien(self):
        if not self.is_empty():
            pasien_terpanggil = self.antrian.pop(0)
            print(f"Memanggil pasien: {pasien_terpanggil}")
        else:
            print("Antrian kosong.")

    def lihat_antrian(self):
        if not self.is_empty():
            print("Daftar Antrian Saat Ini:")
            for i, pasien in enumerate(self.antrian):
                print(f"{i + 1}. {pasien}")
        else:
            print("Antrian kosong.")

    def is_empty(self):
        return len(self.antrian) == 0

klinik = AntrianKlinik()

while True:
    print("\nMenu Antrian Klinik Sehat Sejahtera:")
    print("1) Tambah antrian pasien")
    print("2) Panggil pasien")
    print("3) Lihat antrian pasien")
    print("4) Keluar")
    
    pilihan = input("Pilih menu (1-4): ")
    
    if pilihan == '1':
        nama = input("Masukkan nama pasien: ")
        klinik.tambah_antrian(nama)
    elif pilihan == '2':
        klinik.panggil_pasien()
    elif pilihan == '3':
        klinik.lihat_antrian()
    elif pilihan == '4':
        print("Program selesai.")
        break
    else:
        print("Pilihan tidak valid.")