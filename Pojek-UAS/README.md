# Website HMP PTI — Django

Website informasi Himpunan Mahasiswa Program Studi Pendidikan Teknik Informatika.

## Fitur
- Beranda, profil/tentang, berita, detail berita, program kerja, galeri, dan kontak.
- Registrasi, login, logout, dan dashboard.
- Pengelolaan berita dan program kerja untuk pengguna yang login.
- Pencarian berita, filter kategori, dan pagination.
- Upload gambar melalui media dan pengelolaan data melalui Django Admin.
- Database SQLite.
- Desain minimalis hitam, maroon, dan putih dengan font Calibri/Segoe UI.

## Menjalankan di Windows
1. Ekstrak ZIP.
2. Buka folder `website_organisasi_django` di VS Code (folder yang berisi `manage.py`).
3. Buka Terminal → New Terminal.
4. Buat virtual environment jika belum ada:
   ```bash
   py -m venv venv
   ```
5. Aktifkan virtual environment:
   ```bash
   venv\Scripts\activate
   ```
6. Instal Django:
   ```bash
   python -m pip install -r requirements.txt
   ```
7. Buat tabel database:
   ```bash
   python manage.py makemigrations organisasi
   python manage.py migrate
   ```
8. Buat akun admin (cukup sekali):
   ```bash
   python manage.py createsuperuser
   ```
9. Jalankan website:
   ```bash
   python manage.py runserver
   ```
10. Buka `http://127.0.0.1:8000/`.
11. Panel admin: `http://127.0.0.1:8000/admin/`.

## Memasang foto dan logo
Masukkan dua file gambar milik HMP PTI ke folder:

`static/organisasi/images/`

Gunakan nama file persis:
- `fotbar.jpeg` — foto untuk background halaman beranda.
- `logo hmp crop.png` — logo yang tampil di header dan hero.

Jangan letakkan gambar di folder lain. Pastikan ekstensi dan ejaan nama file sama persis.

## Catatan
- Folder `media/` digunakan untuk gambar berita dan galeri yang diunggah melalui website.
- `db.sqlite3` akan dibuat setelah menjalankan migrasi.
- Jalankan `python manage.py runserver` setiap kali ingin membuka website secara lokal.
