from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render
from .forms import RegisterForm, BeritaForm, ProgramKerjaForm, PesanKontakForm
from .models import Berita, Kategori, ProgramKerja, Galeri

def home(request):
    return render(request, "organisasi/home.html", {
        "berita_terbaru": Berita.objects.select_related("kategori", "penulis")[:3],
        "program_terbaru": ProgramKerja.objects.all()[:3],
        "galeri_terbaru": Galeri.objects.all()[:4],
    })

def about(request):
    return render(request, "organisasi/about.html")

def berita_list(request):
    daftar = Berita.objects.select_related("kategori", "penulis").all()
    kata = request.GET.get("q", "").strip()
    kategori_id = request.GET.get("kategori", "")
    if kata:
        daftar = daftar.filter(Q(judul__icontains=kata) | Q(isi__icontains=kata) | Q(kategori__nama__icontains=kata))
    if kategori_id:
        daftar = daftar.filter(kategori_id=kategori_id)
    halaman = Paginator(daftar, 6).get_page(request.GET.get("page"))
    return render(request, "organisasi/berita_list.html", {
        "halaman": halaman, "kategori": Kategori.objects.all(),
        "kata": kata, "kategori_terpilih": kategori_id, "jumlah": daftar.count()
    })

def berita_detail(request, slug):
    berita = get_object_or_404(Berita.objects.select_related("kategori", "penulis"), slug=slug)
    return render(request, "organisasi/berita_detail.html", {"berita": berita})

@login_required
def berita_create(request):
    form = BeritaForm(request.POST or None, request.FILES or None)
    if form.is_valid():
        berita = form.save(commit=False)
        berita.penulis = request.user
        berita.save()
        messages.success(request, "Berita berhasil ditambahkan.")
        return redirect("berita_list")
    return render(request, "organisasi/form.html", {"form": form, "judul": "Tambah Berita"})

@login_required
def berita_update(request, pk):
    berita = get_object_or_404(Berita, pk=pk)
    if berita.penulis != request.user and not request.user.is_staff:
        messages.error(request, "Anda tidak memiliki izin mengubah berita ini.")
        return redirect("berita_list")
    form = BeritaForm(request.POST or None, request.FILES or None, instance=berita)
    if form.is_valid():
        form.save()
        messages.success(request, "Berita berhasil diperbarui.")
        return redirect("berita_detail", slug=berita.slug)
    return render(request, "organisasi/form.html", {"form": form, "judul": "Ubah Berita"})

@login_required
def berita_delete(request, pk):
    berita = get_object_or_404(Berita, pk=pk)
    if berita.penulis != request.user and not request.user.is_staff:
        messages.error(request, "Anda tidak memiliki izin menghapus berita ini.")
        return redirect("berita_list")
    if request.method == "POST":
        berita.delete()
        messages.success(request, "Berita berhasil dihapus.")
        return redirect("berita_list")
    return render(request, "organisasi/confirm_delete.html", {"objek": berita, "kembali": "berita_list"})

def program_list(request):
    return render(request, "organisasi/program_list.html", {"programs": ProgramKerja.objects.all()})

@login_required
def program_create(request):
    form = ProgramKerjaForm(request.POST or None)
    if form.is_valid():
        item = form.save(commit=False)
        item.penanggung_jawab = request.user
        item.save()
        messages.success(request, "Program kerja berhasil ditambahkan.")
        return redirect("program_list")
    return render(request, "organisasi/form.html", {"form": form, "judul": "Tambah Program Kerja"})

@login_required
def program_update(request, pk):
    item = get_object_or_404(ProgramKerja, pk=pk)
    if item.penanggung_jawab not in (None, request.user) and not request.user.is_staff:
        messages.error(request, "Anda tidak memiliki izin mengubah data ini.")
        return redirect("program_list")
    form = ProgramKerjaForm(request.POST or None, instance=item)
    if form.is_valid():
        form.save()
        messages.success(request, "Program kerja berhasil diperbarui.")
        return redirect("program_list")
    return render(request, "organisasi/form.html", {"form": form, "judul": "Ubah Program Kerja"})

@login_required
def program_delete(request, pk):
    item = get_object_or_404(ProgramKerja, pk=pk)
    if item.penanggung_jawab not in (None, request.user) and not request.user.is_staff:
        messages.error(request, "Anda tidak memiliki izin menghapus data ini.")
        return redirect("program_list")
    if request.method == "POST":
        item.delete()
        messages.success(request, "Program kerja berhasil dihapus.")
        return redirect("program_list")
    return render(request, "organisasi/confirm_delete.html", {"objek": item, "kembali": "program_list"})

def galeri_list(request):
    return render(request, "organisasi/galeri.html", {"galeri": Galeri.objects.all()})

def kontak(request):
    form = PesanKontakForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Pesan berhasil dikirim. Terima kasih!")
        return redirect("kontak")
    return render(request, "organisasi/kontak.html", {"form": form})

def register(request):
    form = RegisterForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        user = form.save()
        login(request, user)
        messages.success(request, "Registrasi berhasil. Selamat datang!")
        return redirect("dashboard")
    return render(request, "organisasi/register.html", {"form": form})

@login_required
def dashboard(request):
    return render(request, "organisasi/dashboard.html", {
        "jumlah_berita": Berita.objects.filter(penulis=request.user).count(),
        "jumlah_program": ProgramKerja.objects.filter(penanggung_jawab=request.user).count(),
        "berita_saya": Berita.objects.filter(penulis=request.user)[:5],
    })
