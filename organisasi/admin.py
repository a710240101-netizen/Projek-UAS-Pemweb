from django.contrib import admin
from .models import Kategori, Berita, ProgramKerja, Galeri, PesanKontak

@admin.register(Kategori)
class KategoriAdmin(admin.ModelAdmin):
    search_fields = ["nama"]

@admin.register(Berita)
class BeritaAdmin(admin.ModelAdmin):
    list_display = ["judul", "kategori", "penulis", "tanggal_dibuat"]
    list_filter = ["kategori", "tanggal_dibuat"]
    search_fields = ["judul", "isi"]
    prepopulated_fields = {"slug": ("judul",)}

@admin.register(ProgramKerja)
class ProgramKerjaAdmin(admin.ModelAdmin):
    list_display = ["nama", "tanggal", "status"]
    list_filter = ["status"]

@admin.register(Galeri)
class GaleriAdmin(admin.ModelAdmin):
    list_display = ["judul", "tanggal_upload"]

@admin.register(PesanKontak)
class PesanKontakAdmin(admin.ModelAdmin):
    list_display = ["nama", "email", "subjek", "tanggal_kirim"]
    search_fields = ["nama", "email", "subjek"]
