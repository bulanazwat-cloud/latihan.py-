# A. membuat 2 set
hari_pertama = {"keju","tepung","garam","gula","coklat"}
hari_kedua = {"garam","gula","coklat","kecap"}

print("A.data awal")
print("hari_pertama:",hari_pertama)
print("hari_kedua:",hari_kedua)

# B. menambahkan keju pada hari ini
hari_kedua.add("keju")
print("\nB. setelah menambahkan keju:")
print("hari_kedua:",hari_kedua)

# C. mencari barang yang sama
barang_sama = hari_pertama & hari_kedua 
print("\nC. barang yang sama:",barang_sama)

# D. barang hari pertama tetapi tidak hari kedua
barang_hanya_hari_pertama = hari_pertama-hari_kedua

# E. menghapus garam dari hari pertama
hari_pertama.remove("garam")
print("\nE. setelah menghapus garam")
print("hari_pertama)")

# F. barang hari kedua tetapi tidak hari pertama
barang_hanya_hari_kedua = hari_kedua-hari_pertama
print("\nF.barang hari kedua tetapi tidak hari pertama:",barang_hanya_hari_kedua)

# G. barang yang tidak sama 
barang_tidak_sama =hari_pertama ^ hari_kedua
print("\nG. barang yang tidak sama:",barang_tidak_sama)

# H. menampilka semua pembelian hari pertama
print("\nH. semua pembelian hari pertama:",hari_pertama)

# I. menampilkan semua pembelian hari kedua
print("\nI. semua pembelian hari kedua:",hari_kedua)