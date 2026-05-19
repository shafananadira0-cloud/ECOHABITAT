from ecohabitat.hewan import Karnivora, Herbivora

def main():

    daftar_hewan = [
        Karnivora("Singa", 190, "Flu", "50mg", "selasa, 10.00-12.00"),
        Karnivora("Harimau", 210, "Demam", "70mg", "kamis, 14.00-16.00"),
        Herbivora("Gajah", 500, "Demam", "100mg", "jumat, 09.00-11.00"),
        Herbivora("Zebra", 150, "Pilek", "30mg", "minggu, 13.00-15.00"),
        Karnivora("Serigala", 80, "Demam", "36mg", "senin, 10.00-12.00"),
        
    ]

    while True:

        print("===== DAFTAR HEWAN =====")

        for i, animal in enumerate(daftar_hewan, start=1):
            print(f"{i}. {animal.nama}")

        pilih_hewan = int(input("Pilih hewan: ")) - 1

        if pilih_hewan < 0 or pilih_hewan >= len(daftar_hewan):
            print("Hewan tidak ditemukan.")
            continue

        animal = daftar_hewan[pilih_hewan]

        print(f"Hewan dipilih: {animal.nama}")

        print("===== MENU KEGIATAN =====")
        print("1. Cek Kesehatan")
        print("2. Jadwal Cek Kesehatan")
        print("3. Beri Makan")
        print("4. Biaya Pakan")
        print("5. Lihat Data Hewan")
       

        pilihan = int(input("Pilih kegiatan: "))

        match pilihan:

            case 1:
                print(animal.cek_kesehatan())

            case 2:
                print(f"Jadwal Cek Kesehatan: {animal.jadwal_cek_kesehatan}")
            case 3:
                print(f"beri makan  {animal.nama} dengan {animal.jenis_makanan()}")

            case 4:
                print(f"Biaya Pakan: Rp {animal.hitung_biaya_pakan()}")
            case 5:
                print("=== DATA HEWAN ===")
                print(f"Data hewan {animal.nama}")
                print(f"jenis hewan : {type(animal).__name__}")
                print(f"Berat: {animal.berat} kg")
                print(f"Riwayat Penyakit: {animal.riwayat_penyakit}")
                print(f"Dosis Obat: {animal.dosis_obat}")
                print(f"Jadwal Cek Kesehatan: {animal.jadwal_cek_kesehatan}")

            case _:
                print("Pilihan tidak valid.")

        lanjut = input("Ingin melanjutkan? (y/t): ").lower()

        if lanjut == "t":
            break

if __name__ == "__main__":
    main()