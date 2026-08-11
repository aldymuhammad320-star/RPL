from django.contrib import admin
from .models import (
    Admin,
    Produk,
    Pelanggan,
    Kasir,
    Transaksi,
    Struk
)


# ==========================
# ADMIN
# ==========================
@admin.register(Admin)
class AdminModelAdmin(admin.ModelAdmin):
    list_display = ('id', 'nama', 'email')
    search_fields = ('nama', 'email')
    ordering = ('id',)


# ==========================
# PRODUK
# ==========================
@admin.register(Produk)
class ProdukAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'nama_produk',
        'kategori',
        'stok',
        'harga'
    )

    search_fields = (
        'nama_produk',
        'kategori'
    )

    list_filter = (
        'kategori',
    )

    ordering = (
        'nama_produk',
    )


# ==========================
# PELANGGAN
# ==========================
@admin.register(Pelanggan)
class PelangganAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'nama',
        'email',
        'telepon',
        'poin'
    )

    search_fields = (
        'nama',
        'email',
        'telepon'
    )

    ordering = (
        'nama',
    )


# ==========================
# KASIR
# ==========================
@admin.register(Kasir)
class KasirAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'nama',
        'shift'
    )

    search_fields = (
        'nama',
    )

    list_filter = (
        'shift',
    )


# ==========================
# TRANSAKSI
# ==========================
@admin.register(Transaksi)
class TransaksiAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'pelanggan',
        'produk',
        'jumlah_barang',
        'total_bayar',
        'metode_pembayaran',
        'tanggal_transaksi'
    )

    search_fields = (
        'pelanggan__nama',
        'produk__nama_produk'
    )

    list_filter = (
        'metode_pembayaran',
        'tanggal_transaksi'
    )

    autocomplete_fields = (
        'pelanggan',
        'produk'
    )


# ==========================
# STRUK
# ==========================
@admin.register(Struk)
class StrukAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'transaksi',
        'kasir',
        'status_cetak',
        'waktu_cetak'
    )

    search_fields = (
        'kasir__nama',
    )

    list_filter = (
        'status_cetak',
    )

    autocomplete_fields = (
        'transaksi',
        'kasir'
    )