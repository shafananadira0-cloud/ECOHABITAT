from ecohabitat.hewan import Karnivora, Herbivora

def tambah_hewan(daftar_hewan):

    print("===== TAMBAH HEWAN =====")

    nama = input("Masukkan nama hewan: ")
    perilaku_hewan = input("Masukkan perilaku hewan: ")
    berat = float(input("Masukkan berat hewan: "))
    riwayat = input("Masukkan riwayat penyakit: ")
    dosis = input("Masukkan dosis obat: ")
    jadwal = input("Masukkan jadwal cek kesehatan: ")

    print("1. Karnivora")
    print("2. Herbivora")

    jenis = input("Pilih jenis hewan: ")

    if jenis == "1":
        hewan = Karnivora(nama, berat, riwayat, dosis, jadwal, perilaku_hewan)

    elif jenis == "2":
        hewan = Herbivora(nama, berat, riwayat, dosis, jadwal, perilaku_hewan)

    else:
        print("Jenis hewan tidak valid.")
        return

    daftar_hewan.append(hewan)

    print(f"{nama} berhasil ditambahkan!")


def main():

    daftar_hewan = []

    while True:

        print("===== ECOHABITAT MANAGER =====")
        print("1. Tambah Hewan")
        print("2. Pilih Hewan")
        print("3. Keluar")

        menu = input("Pilih menu: ")

        match menu:

            case "1":
                tambah_hewan(daftar_hewan)

            case "2":

                if len(daftar_hewan) == 0:
                    print("Belum ada data hewan.")
                    continue

                print("===== DAFTAR HEWAN =====")

                for i, hewan in enumerate(daftar_hewan, start=1):
                    print(f"{i}. {hewan.nama}")
                    
                pilih_hewan = int(input("Pilih hewan: ")) - 1

                if pilih_hewan < 0 or pilih_hewan >= len(daftar_hewan):
                        print("Hewan tidak ditemukan.")
                        continue

                    
                    

                hewan = daftar_hewan[pilih_hewan]

                print(f"Hewan dipilih: {hewan.nama}")

                print("===== MENU KEGIATAN =====")
                print("1. Cek Kesehatan")
                print("2. Jadwal Cek Kesehatan")
                print("3. Beri Makan")
                print("4. Biaya Pakan")
                print("5. Lihat Data Hewan")

                pilihan = input("Pilih kegiatan: ")

                match pilihan:

                    case "1":
                        print(hewan.cek_kesehatan())

                    case "2":
                        print(f"Jadwal cek kesehatan: {hewan.jadwal_cek_kesehatan}")

                    case "3":
                        hewan.beri_makan()

                    case "4":
                        print(f"Biaya pakan: Rp {hewan.hitung_biaya_pakan()}")

                    case "5":
                        print("===== DATA HEWAN =====")
                        print(f"Nama: {hewan.nama}")
                        print(f"Jenis: {type(hewan).__name__}")
                        print(f"Berat: {hewan.berat} kg")
                        print(f"Riwayat Penyakit: {hewan.riwayat_penyakit}")
                        print(f"Dosis Obat: {hewan.dosis_obat}")
                        print(f"Jadwal Cek Kesehatan: {hewan.jadwal_cek_kesehatan}")
                        print(f"Perilaku Hewan: {hewan.perilaku_hewan}")
                    case _:
                        print("Pilihan tidak valid.")

            case "3":
                print("Program selesai.")
                break

            case _:
                print("Menu tidak valid.")


if __name__ == "__main__":
    main()
