from abc import ABC, abstractmethod 

class Perawatan(ABC):

    @abstractmethod
    def cek_kesehatan(self):
        pass

    @abstractmethod
    def beri_makan(self):
        pass