from django.contrib import admin
from .models import KategoriLayanan, Produk, ItemLayanan

class ItemLayananInline(admin.TabularInline):
    model = ItemLayanan
    extra = 3

@admin.register(Produk)
class ProdukAdmin(admin.ModelAdmin):
    inlines = [ItemLayananInline]

admin.site.register(KategoriLayanan)