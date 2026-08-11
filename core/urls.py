from django.urls import path
from . import views

urlpatterns = [

    # Dashboard
    path('', views.home, name='home'),

    # Admin
    path('admin/', views.admin_list, name='admin_list'),
    path('admin/tambah/', views.admin_add, name='admin_add'),
    path('admin/edit/<int:id>/', views.admin_edit, name='admin_edit'),
    path('admin/hapus/<int:id>/', views.admin_delete, name='admin_delete'),

    # Produk
    path('produk/', views.produk_list, name='produk_list'),
    path('produk/tambah/', views.produk_add, name='produk_add'),
    path('produk/edit/<int:id>/', views.produk_edit, name='produk_edit'),
    path('produk/hapus/<int:id>/', views.produk_delete, name='produk_delete'),

    # Pelanggan
    path('pelanggan/', views.pelanggan_list, name='pelanggan_list'),
    path('pelanggan/tambah/', views.pelanggan_add, name='pelanggan_add'),
    path('pelanggan/edit/<int:id>/', views.pelanggan_edit, name='pelanggan_edit'),
    path('pelanggan/hapus/<int:id>/', views.pelanggan_delete, name='pelanggan_delete'),

    # Kasir
    path('kasir/', views.kasir_list, name='kasir_list'),
    path('kasir/tambah/', views.kasir_add, name='kasir_add'),
    path('kasir/edit/<int:id>/', views.kasir_edit, name='kasir_edit'),
    path('kasir/hapus/<int:id>/', views.kasir_delete, name='kasir_delete'),

    # Transaksi
    path('transaksi/', views.transaksi_list, name='transaksi_list'),
    path('transaksi/tambah/', views.transaksi_add, name='transaksi_add'),
    path('transaksi/edit/<int:id>/', views.transaksi_edit, name='transaksi_edit'),
    path('transaksi/hapus/<int:id>/', views.transaksi_delete, name='transaksi_delete'),

    # Struk
    path('struk/', views.struk_list, name='struk_list'),
    path('struk/tambah/', views.struk_add, name='struk_add'),
    path('struk/edit/<int:id>/', views.struk_edit, name='struk_edit'),
    path('struk/hapus/<int:id>/', views.struk_delete, name='struk_delete'),
]