from django.shortcuts import render
from .models import KategoriLayanan, ItemLayanan

def daftar_paket(request):
    semua_kategori = KategoriLayanan.objects.all()
    kategori_aktif = request.GET.get('kategori')

    if kategori_aktif:
        semua_item = ItemLayanan.objects.filter(
            produk__kategori_id=kategori_aktif
        ).select_related('produk', 'produk__kategori').order_by('produk')
    else:
        semua_item = []

    context = {
        'semua_kategori': semua_kategori,
        'semua_item': semua_item,
        'kategori_aktif': kategori_aktif,
    }
    return render(request, 'katalog/daftar_paket.html', context)
# Create your views here.
