class Produk:
    def __init__(self, nama, harga, stok):
        self.nama = nama
        self.harga = harga
        self.stok = stok
        self.__penjualan_perminggu = 0

    @property
    def penjualan_perminggu(self):
        return self.__penjualan_perminggu

    @penjualan_perminggu.setter
    def penjualan_perminggu(self, penjualan_baru):
        if penjualan_baru > 0:
            self.__penjualan_perminggu = penjualan_baru
        else:
            print("Penjualan perminggu harus lebih dari 0")