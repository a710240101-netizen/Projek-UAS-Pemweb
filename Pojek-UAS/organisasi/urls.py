from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("about/", views.about, name="about"),
    path("berita/", views.berita_list, name="berita_list"),
    path("berita/<slug:slug>/", views.berita_detail, name="berita_detail"),
    path("berita/tambah/", views.berita_create, name="berita_create"),
    path("berita/<int:pk>/ubah/", views.berita_update, name="berita_update"),
    path("berita/<int:pk>/hapus/", views.berita_delete, name="berita_delete"),
    path("program-kerja/", views.program_list, name="program_list"),
    path("program-kerja/tambah/", views.program_create, name="program_create"),
    path("program-kerja/<int:pk>/ubah/", views.program_update, name="program_update"),
    path("program-kerja/<int:pk>/hapus/", views.program_delete, name="program_delete"),
    path("galeri/", views.galeri_list, name="galeri_list"),
    path("kontak/", views.kontak, name="kontak"),
    path("register/", views.register, name="register"),
    path("login/", auth_views.LoginView.as_view(template_name="organisasi/login.html"), name="login"),
    path("logout/", auth_views.LogoutView.as_view(), name="logout"),
    path("dashboard/", views.dashboard, name="dashboard"),
]
