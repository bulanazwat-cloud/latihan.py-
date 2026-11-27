# a. buat list (index 0 = kursi nomor 1)
penumpang = ["Wiliam", "Kate","Anderson","Jame","Mady"]
print("a.",penumpang)

# b. tambah jones di index paling akhir
penumpang.append("Jones")
print("b.",penumpang)

# c. ganti anderson dengan grace
posisi = penumpang.index("Anderson")
penumpang[posisi] = "Grace"
print("c.",penumpang)

# d. cek keanggotan "thompson" 
ada_thompson = "Thompson" in penumpang
print("d.",ada_thompson)

# e. urutkan sesuai abjad
penumpang = sorted(penumpang)
print("e.",penumpang)

# f. tampilkan 6 penumpang dengan perulangan
print("f.",end=" ")
for x in penumpang:
    print(x)

# g. kosongkan list
penumpang.clear()
print("g.",penumpang)

