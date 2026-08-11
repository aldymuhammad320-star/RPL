from django.db import models
from django.core.validators import MinValueValidator, MinLengthValidator
from django.core.validators import RegexValidator

# ==========================
# ADMIN
# ==========================
class Admin(models.Model):
    nama = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    password = models.CharField(max_length=255)

    def __str__(self):
        return self.nama


# ==========================
# PRODUK
# ==========================
class Produk(models.Model):

    KATEGORI = [
        ('Rokok', 'Rokok'),
        ('Kue', 'Kue'),
        ('Sembako', 'Sembako'),
        ('Minuman', 'Minuman'),
    ]

    nama_produk = models.CharField(max_length=100)

    kategori = models.CharField(
        max_length=20,
        choices=KATEGORI
    )

    stok = models.PositiveIntegerField(default=0)

    harga = models.PositiveIntegerField(
        validators=[MinValueValidator(1000)]
    )

    def __str__(self):
        return self.nama_produk


# ==========================
# PELANGGAN
# ==========================
class Pelanggan(models.Model):

    nama_validator = RegexValidator(
        regex=r'^[A-Za-z ]+$',
        message='Nama hanya boleh berisi huruf dan spasi.'
    )

    telepon_validator = RegexValidator(
        regex=r'^\d{12}$',
        message='Nomor telepon harus tepat 12 digit.'
    )

    nama = models.CharField(
        max_length=100,
        validators=[nama_validator]
    )

    email = models.EmailField(unique=True)

    telepon = models.CharField(
        max_length=12,
        unique=True,
        validators=[telepon_validator]
    )

    poin = models.PositiveIntegerField(default=0)

    def __str__(self):
        return self.nama


# ==========================
# KASIR
# ==========================
class Kasir(models.Model):
    huruf_validator = RegexValidator(r'^[a-zA-Z ]*$', 'Hanya huruf yang diperbolehkan.')
    nama = models.CharField(
        max_length=100,
        validators=[huruf_validator]
    )
    shift = models.CharField(
        max_length=20,
        choices=[
            ('Pagi', 'Pagi'),
            ('Siang', 'Siang'),
            ('Malam', 'Malam')
        ]
    )
    password = models.CharField(max_length=255)

    def __str__(self):
        return self.nama


# ==========================
# TRANSAKSI
# ==========================
from django.db import models
from django.core.exceptions import ValidationError

class Transaksi(models.Model):
    pelanggan = models.ForeignKey(Pelanggan, on_delete=models.CASCADE)
    produk = models.ForeignKey(Produk, on_delete=models.CASCADE)

    tanggal_transaksi = models.DateTimeField(auto_now_add=True)

    jumlah_barang = models.PositiveIntegerField()

    total_bayar = models.PositiveIntegerField(default=0)

    metode_pembayaran = models.CharField(
        max_length=30,
        choices=[
            ('Cash', 'Cash'),
            ('QRIS', 'QRIS'),
            ('Transfer', 'Transfer'),
        ]
    )

    def clean(self):
        if self.jumlah_barang <= 0:
            raise ValidationError("Jumlah barang minimal 1.")

        if self.produk and self.jumlah_barang > self.produk.stok:
            raise ValidationError(
                f"Stok tidak mencukupi. Sisa stok hanya {self.produk.stok}"
            )

    def save(self, *args, **kwargs):

        self.clean()

        if self.pk is None:
            self.produk.stok -= self.jumlah_barang
            self.produk.save()

        self.total_bayar = self.produk.harga * self.jumlah_barang

        self.pelanggan.poin += self.jumlah_barang
        self.pelanggan.save()

        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.pelanggan.nama} - {self.produk.nama_produk}"

# ==========================
# STRUK
# ==========================
class Struk(models.Model):

    STATUS = [
        ('Sudah Dicetak', 'Sudah Dicetak'),
        ('Belum Dicetak', 'Belum Dicetak')
    ]

    transaksi = models.OneToOneField(
        Transaksi,
        on_delete=models.CASCADE
    )

    kasir = models.ForeignKey(
        Kasir,
        on_delete=models.CASCADE
    )

    waktu_cetak = models.DateTimeField(auto_now_add=True)

    status_cetak = models.CharField(
        max_length=30,
        choices=STATUS,
        default='Belum Dicetak'
    )

    def __str__(self):
        return f"Struk {self.id}"