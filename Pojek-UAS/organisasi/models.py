from django.conf import settings
from django.db import models
from django.utils.text import slugify

class Kategori(models.Model):
    nama = models.CharField(max_length=100, unique=True)

    class Meta:
        verbose_name_plural = "Kategori"

    def __str__(self):
        return self.nama

class Berita(models.Model):
    judul = models.CharField(max_length=200)
    slug = models.SlugField(unique=True, blank=True)
    kategori = models.ForeignKey(Kategori, on_delete=models.PROTECT, related_name="berita")
    penulis = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="berita")
    isi = models.TextField()
    gambar = models.ImageField(upload_to="berita/", blank=True, null=True)
    tanggal_dibuat = models.DateTimeField(auto_now_add=True)
    tanggal_diubah = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-tanggal_dibuat"]
        verbose_name_plural = "Berita"

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.judul)
            if Berita.objects.filter(slug=self.slug).exclude(pk=self.pk).exists():
                self.slug = f"{self.slug}-{self.pk or 'baru'}"
        super().save(*args, **kwargs)

    def __str__(self):
        return self.judul

class ProgramKerja(models.Model):
    STATUS = [("Akan Datang", "Akan Datang"), ("Berlangsung", "Berlangsung"), ("Selesai", "Selesai")]
    nama = models.CharField(max_length=200)
    deskripsi = models.TextField()
    tanggal = models.DateField(blank=True, null=True)
    status = models.CharField(max_length=20, choices=STATUS, default="Akan Datang")
    penanggung_jawab = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True)

    class Meta:
        ordering = ["tanggal", "nama"]
        verbose_name_plural = "Program Kerja"

    def __str__(self):
        return self.nama

class Galeri(models.Model):
    judul = models.CharField(max_length=150)
    keterangan = models.TextField(blank=True)
    gambar = models.ImageField(upload_to="galeri/")
    tanggal_upload = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-tanggal_upload"]
        verbose_name_plural = "Galeri"

    def __str__(self):
        return self.judul

class PesanKontak(models.Model):
    nama = models.CharField(max_length=100)
    email = models.EmailField()
    subjek = models.CharField(max_length=150)
    pesan = models.TextField()
    tanggal_kirim = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-tanggal_kirim"]
        verbose_name_plural = "Pesan Kontak"

    def __str__(self):
        return f"{self.nama} - {self.subjek}"
