class Keranjang:
  def __init__(self, member=False):
    self.daftar_barang = []
    self.member = member
  
  def tambah_produk(self, produk_baru, jumlah):
    if jumlah <= 0:
      print("jumlah harus lebih dari 0")
      return
    
    if produk_baru.stok >= jumlah:
      self.daftar_barang.append((produk_baru, jumlah))
      produk_baru.stok -= jumlah
      print(f"Berhasil menambah: {produk_baru.nama} x{jumlah}")
    else:
      print("stok tidak cukup")

  def hapus_produk(self, nama):
    for barang in self.daftar_barang:
      if barang[0].nama == nama:
        self.daftar_barang.remove(barang)
        print(f"{nama} dihapus")
        return
  
  def hitung_total(self):
    total = 0
    for barang, jumlah in self.daftar_barang:
      total += barang.harga * jumlah
    return total
  
  def cetak_struk(self):
    print("\n=== Struk Belanja ===")
    for barang, jumlah in self.daftar_barang:
      print(f"- {barang.nama} : Rp{barang.harga * jumlah}")

    total = self.hitung_total()

    if self.member: 
      diskon = total * 0.05
      print(f"Diskon 5% : -Rp{diskon}")
      total -= diskon

    ppn = total * 0.11
    print(f"PPN 11% : Rp{ppn}")
    total += ppn

    print(f"Total Akhir : Rp{total}")
    return total
  
  def bayar(self, uang):
    total = self.cetak_struk()
    if uang < total:
      print("Uang kurang!")
    else:
      print(f"Kembalian : Rp{uang - total}")