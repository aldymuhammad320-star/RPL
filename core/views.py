from django.shortcuts import render, redirect, get_object_or_404

from .models import *
from .forms import *
from django.shortcuts import render
from .services import (
    AdminService,
    KasirService,
    TransaksiService,
    StrukService
)

def login_view(request):
    return render(request, 'login.html')

def home(request):
    return dashboard(request)

# =====================================
# DASHBOARD
# =====================================

def dashboard(request):

    context = {
        'jumlah_admin': Admin.objects.count(),
        'jumlah_produk': Produk.objects.count(),
        'jumlah_pelanggan': Pelanggan.objects.count(),
        'jumlah_kasir': Kasir.objects.count(),
        'jumlah_transaksi': Transaksi.objects.count(),
        'jumlah_struk': Struk.objects.count(),
    }

    return render(request, 'home.html', context)

# =====================================
# ADMIN
# =====================================

def admin_list(request):
    data = Admin.objects.all()
    return render(request, 'admin/list.html', {'data': data})


def admin_add(request):

    form = AdminForm(request.POST or None)

    if request.method == 'POST':
        if form.is_valid():
            try:
                AdminService.simpan_admin(form)
                return redirect('admin_list')
            except Exception as e:
                form.add_error(None, e)

    return render(request, 'admin/form.html', {
        'form': form
    })


def admin_edit(request, id):

    admin = get_object_or_404(Admin, id=id)

    form = AdminForm(request.POST or None, instance=admin)

    if request.method == 'POST':
        if form.is_valid():
            try:
                AdminService.update_admin(form)
                return redirect('admin_list')
            except Exception as e:
                form.add_error(None, e)

    return render(request, 'admin/form.html', {
        'form': form
    })


def admin_delete(request, id):

    admin = get_object_or_404(Admin, id=id)

    AdminService.hapus_admin(admin)

    return redirect('admin_list')


# =====================================
# PRODUK
# =====================================

def produk_list(request):
    keyword = request.GET.get('q')

    if keyword:
        data = Produk.objects.filter(nama_produk__icontains=keyword)

        if not data.exists():
            data = Produk.objects.filter(kategori__icontains=keyword)
    else:
        data = Produk.objects.all()

    return render(request, 'produk/list.html', {
        'data': data,
        'keyword': keyword
    })


def produk_add(request):

    form = ProdukForm(request.POST or None)

    if form.is_valid():
        form.save()
        return redirect('produk_list')

    return render(request, 'produk/form.html', {'form': form})


def produk_edit(request, id):

    produk = get_object_or_404(Produk, id=id)

    form = ProdukForm(request.POST or None, instance=produk)

    if form.is_valid():
        form.save()
        return redirect('produk_list')

    return render(request, 'produk/form.html', {'form': form})


def produk_delete(request, id):

    produk = get_object_or_404(Produk, id=id)

    produk.delete()

    return redirect('produk_list')


# =====================================
# PELANGGAN
# =====================================

def pelanggan_list(request):
    keyword = request.GET.get('q')

    if keyword:
        data = Pelanggan.objects.filter(
            nama__icontains=keyword
        )
    else:
        data = Pelanggan.objects.all()

    return render(request,
                  'pelanggan/list.html',
                  {
                      'data': data,
                      'keyword': keyword
                  })

def pelanggan_add(request):

    form = PelangganForm(request.POST or None)

    if form.is_valid():
        form.save()
        return redirect('pelanggan_list')

    return render(request, 'pelanggan/form.html', {'form': form})


def pelanggan_edit(request, id):

    pelanggan = get_object_or_404(Pelanggan, id=id)

    form = PelangganForm(request.POST or None, instance=pelanggan)

    if form.is_valid():
        form.save()
        return redirect('pelanggan_list')

    return render(request, 'pelanggan/form.html', {'form': form})


def pelanggan_delete(request, id):

    pelanggan = get_object_or_404(Pelanggan, id=id)

    pelanggan.delete()

    return redirect('pelanggan_list')


# =====================================
# KASIR
# =====================================

def kasir_list(request):

    data = Kasir.objects.all()

    return render(request, 'kasir/list.html', {'data': data})

def kasir_add(request):

    form = KasirForm(request.POST or None)

    if request.method == 'POST':
        if form.is_valid():
            try:
                KasirService.simpan_kasir(form)
                return redirect('kasir_list')
            except Exception as e:
                form.add_error(None, e)

    return render(request, 'kasir/form.html', {
        'form': form
    })


def kasir_edit(request, id):

    kasir = get_object_or_404(Kasir, id=id)

    form = KasirForm(request.POST or None, instance=kasir)

    if request.method == 'POST':
        if form.is_valid():
            try:
                KasirService.update_kasir(form)
                return redirect('kasir_list')
            except Exception as e:
                form.add_error(None, e)

    return render(request, 'kasir/form.html', {
        'form': form
    })


def kasir_delete(request, id):

    kasir = get_object_or_404(Kasir, id=id)

    KasirService.hapus_kasir(kasir)

    return redirect('kasir_list')

# =====================================
# TRANSAKSI
# =====================================

def transaksi_list(request):
    data = Transaksi.objects.all()
    return render(request, 'transaksi/list.html', {'data': data})

def transaksi_add(request):

    form = TransaksiForm(request.POST or None)

    if request.method == 'POST':
        if form.is_valid():
            try:
                TransaksiService.simpan_transaksi(form)
                return redirect('transaksi_list')
            except Exception as e:
                form.add_error(None, e)

    return render(request, 'transaksi/form.html', {
        'form': form
    })


def transaksi_edit(request, id):

    transaksi = get_object_or_404(Transaksi, id=id)

    form = TransaksiForm(request.POST or None, instance=transaksi)

    if request.method == 'POST':
        if form.is_valid():
            try:
                TransaksiService.update_transaksi(form)
                return redirect('transaksi_list')
            except Exception as e:
                form.add_error(None, e)

    return render(request, 'transaksi/form.html', {
        'form': form
    })

def transaksi_delete(request, id):

    transaksi = get_object_or_404(Transaksi, id=id)

    TransaksiService.hapus_transaksi(transaksi)

    return redirect('transaksi_list')



# =====================================
# STRUK
# =====================================

def struk_list(request):
    data = Struk.objects.all()
    return render(request, 'struk/list.html', {'data': data})


def struk_add(request):

    form = StrukForm(request.POST or None)

    if request.method == 'POST':
        if form.is_valid():
            try:
                StrukService.simpan_struk(form)
                return redirect('struk_list')
            except Exception as e:
                form.add_error(None, e)

    return render(request, 'struk/form.html', {
        'form': form
    })

def struk_edit(request, id):

    struk = get_object_or_404(Struk, id=id)

    form = StrukForm(request.POST or None, instance=struk)

    if request.method == 'POST':
        if form.is_valid():
            try:
                StrukService.update_struk(form)
                return redirect('struk_list')
            except Exception as e:
                form.add_error(None, e)

    return render(request, 'struk/form.html', {
        'form': form
    })


def struk_delete(request, id):

    struk = get_object_or_404(Struk, id=id)

    StrukService.hapus_struk(struk)

    return redirect('struk_list')