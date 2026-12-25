from django.db import models

class KategoriLayanan(models.Model):
    nama = models.CharField(max_length=100)  # Contoh: Kuota All Operator, Top Up E-Wallet, Top Up Game, Jasa Keuangan

    def __str__(self):
        return self.nama

class Produk(models.Model):
    kategori = models.ForeignKey(KategoriLayanan, on_delete=models.CASCADE)
    nama = models.CharField(max_length=100)  # Contoh: Telkomsel, XL, DANA, Mobile Legends, Transfer Uang
    logo = models.ImageField(upload_to='logo_produk/', blank=True, null=True)

    def __str__(self):
        return f"{self.kategori.nama} - {self.nama}"

class ItemLayanan(models.Model):
    produk = models.ForeignKey(Produk, on_delete=models.CASCADE)
    nama_item = models.CharField(max_length=100)  # Contoh: 10 GB / 86 Diamonds / Top Up 50.000
    keterangan = models.CharField(max_length=150, blank=True, null=True)  # Contoh: Masa aktif 30 hari / Proses cepat
    harga = models.IntegerField(help_text="Isi 0 jika harga/biaya admin menyesuaikan nominal (contoh: transfer/tarik tunai)")

    def __str__(self):
        return f"{self.produk.nama} - {self.nama_item}"