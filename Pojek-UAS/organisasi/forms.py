from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import Berita, ProgramKerja, PesanKontak

class RegisterForm(UserCreationForm):
    email = forms.EmailField(required=True)
    class Meta:
        model = User
        fields = ["username", "email", "password1", "password2"]

class BeritaForm(forms.ModelForm):
    class Meta:
        model = Berita
        fields = ["judul", "kategori", "isi", "gambar"]
        widgets = {"isi": forms.Textarea(attrs={"rows": 7})}

class ProgramKerjaForm(forms.ModelForm):
    class Meta:
        model = ProgramKerja
        fields = ["nama", "deskripsi", "tanggal", "status"]
        widgets = {"tanggal": forms.DateInput(attrs={"type": "date"})}

class PesanKontakForm(forms.ModelForm):
    class Meta:
        model = PesanKontak
        fields = ["nama", "email", "subjek", "pesan"]
        widgets = {"pesan": forms.Textarea(attrs={"rows": 5})}
