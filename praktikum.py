class DaftarNilaiMahasiswa:
    def __init__(self):
        self.data = {}   # dictionary untuk menyimpan data mahasiswa

    def tambah(self, nama, nilai):
        self.data[nama] = nilai
        print(f"Data {nama} berhasil ditambahkan.")

    def tampilkan(self):
        if not self.data:
            print("Belum ada data yang tersimpan.")
        else:
            print("\nDaftar Nilai Mahasiswa:")
            for nama, nilai in self.data.items():
                print(f"- {nama}: {nilai}")

    def hapus(self, nama):
        if nama in self.data:
            del self.data[nama]
            print(f"Data {nama} berhasil dihapus.")
        else:
            print(f"Data dengan nama '{nama}' tidak ditemukan.")

    def ubah(self, nama, nilai_baru):
        if nama in self.data:
            self.data[nama] = nilai_baru
            print(f"Data {nama} berhasil diubah.")
        else:
            print(f"Data dengan nama '{nama}' tidak ditemukan.")



# Contoh penggunaan class
daftar = DaftarNilaiMahasiswa()

# Menambah data
daftar.tambah("Ari", 85)
daftar.tambah("Dina", 90)

# Menampilkan data
daftar.tampilkan()

# Mengubah data
daftar.ubah("Ari", 95)

# Menghapus data
daftar.hapus("Dina")

# Menampilkan lagi
daftar.tampilkan()
