from django import forms
from .models import *


# ==========================
# ADMIN
# ==========================
class AdminForm(forms.ModelForm):
    class Meta:
        model = Admin
        fields = '__all__'
        widgets = {
            'nama': forms.TextInput(attrs={'class': 'form-control'}),
            'email': forms.EmailInput(attrs={'class': 'form-control'}),
            'password': forms.PasswordInput(attrs={'class': 'form-control'}),
        }


# ==========================
# PRODUK
# ==========================
from django import forms
from .models import Produk

class ProdukForm(forms.ModelForm):
    class Meta:
        model = Produk
        fields = '__all__'

        widgets = {
            'nama_produk': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Masukkan nama produk'
            }),

            'kategori': forms.Select(attrs={
                'class': 'form-select'
            }),

            'stok': forms.NumberInput(attrs={
                'class': 'form-control',
                'min': '0'
            }),

            'harga': forms.NumberInput(attrs={
                'class': 'form-control',
                'min': '1000',
                'placeholder': 'Minimal harga Rp1.000'
            }),
        }

    # ==========================
    # VALIDASI NAMA PRODUK
    # ==========================
    def clean_nama_produk(self):
        nama = self.cleaned_data.get('nama_produk')

        if not nama:
            raise forms.ValidationError(
                "Nama produk wajib diisi."
            )

        # Tidak boleh ada angka
        if any(char.isdigit() for char in nama):
            raise forms.ValidationError(
                "Nama produk tidak boleh mengandung angka."
            )

        # Tidak boleh sama
        produk = Produk.objects.filter(
            nama_produk__iexact=nama
        )

        # Saat edit abaikan data sendiri
        if self.instance.pk:
            produk = produk.exclude(pk=self.instance.pk)

        if produk.exists():
            raise forms.ValidationError(
                "Nama produk sudah terdaftar."
            )

        return nama

    # ==========================
    # VALIDASI KATEGORI
    # ==========================
    def clean_kategori(self):
        kategori = self.cleaned_data.get('kategori')

        if not kategori:
            raise forms.ValidationError(
                "Kategori wajib dipilih."
            )

        return kategori

    # ==========================
    # VALIDASI STOK
    # ==========================
    def clean_stok(self):
        stok = self.cleaned_data.get('stok')

        if stok < 0:
            raise forms.ValidationError(
                "Stok tidak boleh kurang dari 0."
            )

        return stok

    # ==========================
    # VALIDASI HARGA
    # ==========================
    def clean_harga(self):
        harga = self.cleaned_data.get('harga')

        if harga < 1000:
            raise forms.ValidationError(
                "Harga minimal Rp1.000."
            )

        if harga > 100000000:
            raise forms.ValidationError(
                "Harga maksimal Rp100.000.000."
            )

        return harga


# ==========================
# PELANGGAN
# ==========================
from django import forms
from .models import Pelanggan

class PelangganForm(forms.ModelForm):
    class Meta:
        model = Pelanggan
        fields = '__all__'

        widgets = {
            'nama': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Masukkan nama pelanggan'
            }),

            'email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'contoh@gmail.com'
            }),

            'telepon': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': '08xxxxxxxxxx',
                'maxlength': '12'
            }),

            'poin': forms.NumberInput(attrs={
                'class': 'form-control',
                'min': '0'
            }),
        }

    # ==========================
    # VALIDASI NAMA
    # ==========================
    def clean_nama(self):
        nama = self.cleaned_data.get('nama')

        if not nama:
            raise forms.ValidationError(
                "Nama pelanggan wajib diisi."
            )

        if any(char.isdigit() for char in nama):
            raise forms.ValidationError(
                "Nama pelanggan tidak boleh mengandung angka."
            )

        pelanggan = Pelanggan.objects.filter(
            nama__iexact=nama
        )

        if self.instance.pk:
            pelanggan = pelanggan.exclude(pk=self.instance.pk)

        if pelanggan.exists():
            raise forms.ValidationError(
                "Nama pelanggan sudah terdaftar."
            )

        return nama

    # ==========================
    # VALIDASI EMAIL
    # ==========================
    def clean_email(self):
        email = self.cleaned_data.get('email')

        pelanggan = Pelanggan.objects.filter(
            email__iexact=email
        )

        if self.instance.pk:
            pelanggan = pelanggan.exclude(pk=self.instance.pk)

        if pelanggan.exists():
            raise forms.ValidationError(
                "Email sudah digunakan."
            )

        return email

    # ==========================
    # VALIDASI TELEPON
    # ==========================
    def clean_telepon(self):
        telepon = self.cleaned_data.get('telepon')

        if not telepon.isdigit():
            raise forms.ValidationError(
                "Nomor telepon hanya boleh berisi angka."
            )

        if len(telepon) != 12:
            raise forms.ValidationError(
                "Nomor telepon harus tepat 12 digit."
            )

        pelanggan = Pelanggan.objects.filter(
            telepon=telepon
        )

        if self.instance.pk:
            pelanggan = pelanggan.exclude(pk=self.instance.pk)

        if pelanggan.exists():
            raise forms.ValidationError(
                "Nomor telepon sudah digunakan."
            )

        return telepon
# ==========================
# KASIR
# ==========================
from django import forms
from .models import Kasir

class KasirForm(forms.ModelForm):
    class Meta:
        model = Kasir
        fields = '__all__'

        widgets = {
            'nama': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Masukkan nama kasir'
            }),

            'shift': forms.Select(attrs={
                'class': 'form-select'
            }),

            'password': forms.PasswordInput(attrs={
                'class': 'form-control',
                'placeholder': 'Masukkan password'
            }),
        }

    # ==========================
    # VALIDASI NAMA KASIR
    # ==========================
    def clean_nama(self):
        nama = self.cleaned_data.get('nama')

        if not nama:
            raise forms.ValidationError(
                "Nama kasir wajib diisi."
            )

        # Tidak boleh mengandung angka
        if any(char.isdigit() for char in nama):
            raise forms.ValidationError(
                "Nama kasir tidak boleh mengandung angka."
            )

        # Cek apakah nama sudah ada
        kasir = Kasir.objects.filter(nama__iexact=nama)

        # Saat edit, abaikan data sendiri
        if self.instance.pk:
            kasir = kasir.exclude(pk=self.instance.pk)

        if kasir.exists():
            raise forms.ValidationError(
                "Nama kasir sudah terdaftar. Gunakan nama lain."
            )

        return nama

# ==========================
# TRANSAKSI
# ==========================
class TransaksiForm(forms.ModelForm):

    class Meta:
        model = Transaksi
        fields = [
            'pelanggan',
            'produk',
            'jumlah_barang',
            'metode_pembayaran'
        ]

        widgets = {
            'pelanggan': forms.Select(attrs={'class': 'form-select'}),

            'produk': forms.Select(attrs={'class': 'form-select'}),

            'jumlah_barang': forms.NumberInput(attrs={
                'class': 'form-control',
                'min': '1'
            }),

            'metode_pembayaran': forms.Select(attrs={
                'class': 'form-select'
            }),
        }

    def clean_jumlah_barang(self):
        jumlah = self.cleaned_data.get('jumlah_barang')

        if jumlah <= 0:
            raise forms.ValidationError(
                "Jumlah barang minimal 1."
            )

        return jumlah

    def clean(self):
        cleaned_data = super().clean()

        produk = cleaned_data.get("produk")
        jumlah = cleaned_data.get("jumlah_barang")

        if produk and jumlah:
            if jumlah > produk.stok:
                self.add_error(
                    'jumlah_barang',
                    f"Stok tidak mencukupi. Stok tersedia hanya {produk.stok}."
                )

        return cleaned_data


# ==========================
# STRUK
# ==========================
class StrukForm(forms.ModelForm):
    class Meta:
        model = Struk
        fields = '__all__'
        widgets = {
            'transaksi': forms.Select(attrs={'class': 'form-select'}),
            'kasir': forms.Select(attrs={'class': 'form-select'}),
            'status_cetak': forms.Select(attrs={'class': 'form-select'}),
        }