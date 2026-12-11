def pembayaran(produk_beli, uang_pembayaran):
    produk = {"permen": 500, "mie": 3000}

    bayar = 0
    for key,value in produk_beli.items():
        bayar += produk[key] * value
        print("harus dibayar : {}".format(bayar))
    kembalian = uang_pembayaran - bayar
    return kembalian

if __name__ == "__main__":
    produk_beli = {"permen": 4, "mie": 1}
    uang_pembayaran = 30000
    print("uang pembayaran : {}".format(uang_pembayaran))
    pembayaran_pertama = pembayaran(produk_beli, uang_pembayaran)
    print("kembalian : {}".format(pembayaran_pertama))