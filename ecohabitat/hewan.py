from abc import ABC, abstractmethod
from .perawatan import Perawatan

class Hewan (Perawatan,ABC):

    def __init__(self, nama, berat, riwayat_penyakit, dosis_obat,jadwal_cek_kesehatan):
        self.__nama = nama
        self.__berat = berat
        self.__riwayat_penyakit = riwayat_penyakit
        self.__dosis_obat = dosis_obat
        self.__jadwal_cek_kesehatan = jadwal_cek_kesehatan

    @property
    def nama(self):
        return self.__nama

    @nama.setter
    def nama(self, nama):
        self.__nama = nama

    @property
    def berat(self):
        return self.__berat

    @berat.setter
    def berat(self, berat):
        if berat > 0:
            self.__berat = berat
        else:
            print("Berat harus lebih dari 0")

    @property
    def riwayat_penyakit(self):
        return self.__riwayat_penyakit

    @riwayat_penyakit.setter
    def riwayat_penyakit(self, penyakit):
        self.__riwayat_penyakit = penyakit

    @property
    def dosis_obat(self):
        return self.__dosis_obat

    @property
    def jadwal_cek_kesehatan(self):
        return self.__jadwal_cek_kesehatan

    def set_dosis_obat(self, dosis):
        self.__dosis_obat = dosis

    @abstractmethod
    def jenis_makanan(self):
        pass

    @abstractmethod
    def hitung_biaya_pakan(self):
        pass

    def cek_kesehatan(self):
        if self.riwayat_penyakit:
            return f"{self.nama} sedang mengalami {self.riwayat_penyakit} dan membutuhkan dosis obat {self.dosis_obat}"
          
        else:
            return f"{self.nama} dalam kondisi sehat"

    def beri_makan(self):
        print(f"{self.nama} diberi {self.jenis_makanan()}")


class Karnivora (Hewan):

    def jenis_makanan(self):
        return "Daging"

    def hitung_biaya_pakan(self):
        return self.berat * 50000


class Herbivora (Hewan):

    def jenis_makanan(self):
        return "Tumbuhan"

    
    def hitung_biaya_pakan(self):
        return self.berat * 25000