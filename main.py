from sistem_kasir import Produk, Keranjang

p1 = Produk("Kopi kenangan", 25000, 10)
p2 = Produk("Susu UHT", 18000, 5)
p3 = Produk("Keyboard gaming", 250000, 3)

p1.penjualan_perminggu = 5000000
p2.penjualan_perminggu = 3000000
p3.penjualan_perminggu = 2000000

print("Penjualan p1:", p1.penjualan_perminggu)
print("Penjualan p2:", p2.penjualan_perminggu)
print("Penjualan p3:", p3.penjualan_perminggu)

keranjang = Keranjang()
keranjang.member = True

keranjang.tambah_produk(p1, 2)
keranjang.tambah_produk(p2, 1)
keranjang.tambah_produk(p3, 1)

keranjang.hapus_produk("Susu UHT")

keranjang.bayar(500000)