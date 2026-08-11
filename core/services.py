from django.core.exceptions import ValidationError
from django.db import transaction
from .models import Admin, Kasir, Transaksi, Struk, Produk, Pelanggan


# ==========================================
# ADMIN SERVICE
# ==========================================

class AdminService:

    @staticmethod
    def simpan_admin(form):
        admin = form.save()
        return admin

    @staticmethod
    def update_admin(form):
        admin = form.save()
        return admin

    @staticmethod
    def hapus_admin(admin):
        admin.delete()

    


# ==========================================
# KASIR SERVICE
# ==========================================

class KasirService:

    @staticmethod
    def simpan_kasir(form):
        nama = form.cleaned_data["nama"]

        if Kasir.objects.filter(nama__iexact=nama).exists():
            raise ValidationError("Nama kasir sudah digunakan.")

        kasir = form.save()
        return kasir

    @staticmethod
    def update_kasir(form):
        kasir = form.instance
        nama = form.cleaned_data["nama"]

        if Kasir.objects.exclude(id=kasir.id).filter(nama__iexact=nama).exists():
            raise ValidationError("Nama kasir sudah digunakan.")

        kasir = form.save()
        return kasir

    @staticmethod
    def hapus_kasir(kasir):
        kasir.delete()


# ==========================================
# TRANSAKSI SERVICE
# ==========================================

class TransaksiService:

    @staticmethod
    @transaction.atomic
    def simpan_transaksi(form):

        transaksi = form.save(commit=False)

        produk = Produk.objects.select_for_update().get(
            pk=transaksi.produk.pk
        )

        pelanggan = Pelanggan.objects.get(
            pk=transaksi.pelanggan.pk
        )

        jumlah = transaksi.jumlah_barang

        # ==========================
        # Validasi jumlah barang
        # ==========================
        if jumlah <= 0:
            raise ValidationError(
                "Jumlah barang minimal 1."
            )

        # ==========================
        # Cek stok
        # ==========================
        if produk.stok < jumlah:
            raise ValidationError(
                f"Stok tidak mencukupi. Sisa stok hanya {produk.stok}."
            )

        # ==========================
        # Hitung total
        # ==========================
        transaksi.total_bayar = produk.harga * jumlah

        # ==========================
        # Kurangi stok
        # ==========================
        produk.stok -= jumlah
        produk.save()

        # ==========================
        # Tambah poin pelanggan
        # ==========================
        pelanggan.poin += jumlah
        pelanggan.save()

        # ==========================
        # Simpan transaksi
        # ==========================
        transaksi.save()

        return transaksi


    @staticmethod
    def update_transaksi(form):
        transaksi = form.save()
        return transaksi


    @staticmethod
    def hapus_transaksi(transaksi):
        transaksi.delete()
# ==========================================
# STRUK SERVICE
# ==========================================

class StrukService:

    @staticmethod
    def simpan_struk(form):

        struk = form.save(commit=False)

        if not struk.transaksi:
            raise ValidationError("Transaksi harus dipilih.")

        if not struk.kasir:
            raise ValidationError("Kasir harus dipilih.")

        struk.save()

        return struk

    @staticmethod
    def update_struk(form):
        struk = form.save()
        return struk

    @staticmethod
    def hapus_struk(struk):
        struk.delete()